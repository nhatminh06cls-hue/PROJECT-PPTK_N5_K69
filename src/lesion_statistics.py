"""Measurements and paired inference from the original PPTK analysis."""
import numpy as np

B = 5000


def thresholds(v):
    h=np.bincount(v.ravel(),minlength=256)
    cdf=np.cumsum(h/h.sum())
    return int(np.searchsorted(cdf,.05))+1,int(np.searchsorted(cdf,.95))+1


def stretch(v,d,c):
    if c==d: raise ValueError('degenerate_contrast_range')
    x=(v.astype(np.float64)-c)*(255/(c-d))+255
    # Clipping before rounding yields identical uint8 for negatives/out-of-range.
    return np.floor(np.clip(x,0,255)+.5).astype(np.uint8)


def crop_bounds(mask,m):
    yy,xx=np.where(mask)
    if len(xx)==0: raise ValueError('empty_mask')
    h,w=mask.shape;x0,x1=int(xx.min()),int(xx.max());y0,y1=int(yy.min()),int(yy.max())
    box=[max(0,x0-m),max(0,y0-m),min(w-1,x1+m),min(h-1,y1+m)]
    margins=[x0-box[0],y0-box[1],box[2]-x1,box[3]-y1]
    return box,margins,max(x1-x0+1,y1-y0+1)


def measures(v):
    q=np.quantile(v,[.25,.5,.75],method='linear')
    return dict(mean=float(v.mean()/255),median=float(q[1]/255),iqr=float((q[2]-q[0])/255),
        black=float(np.mean(v==0)),white=float(np.mean(v==255)))


def auc(ben, mal):
    ben = np.sort(np.asarray(ben))
    mal = np.asarray(mal)
    assert len(ben) and len(mal)
    return float((np.searchsorted(ben, mal, side='left') +
                  np.searchsorted(ben, mal, side='right')).sum() / (2 * len(ben) * len(mal)))


def hull_twice_area(points):
    def cross(a,b,c):
        return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])

    def chain(values):
        line = []
        for pt in values:
            while len(line)>1 and cross(line[-2],line[-1],pt)<=0:
                line.pop()
            line.append(pt)
        return line[:-1]

    points = sorted(set(points))
    hull = chain(points)+chain(reversed(points))
    return abs(sum(x*v-y*u for (x,y),(u,v) in zip(hull,hull[1:]+hull[:1])))


def shape(mask, audit=False):
    area = int(np.count_nonzero(mask))
    assert area>0
    points = []
    for y,row in enumerate(mask):
        occupied = np.flatnonzero(row)
        if occupied.size:
            lo,hi = int(occupied[0]),int(occupied[-1])+1
            points.extend([(lo,y),(hi,y),(lo,y+1),(hi,y+1)])
    hull = hull_twice_area(points)
    if audit:
        ys,xs = np.nonzero(mask)
        corners = [(int(x)+dx,int(y)+dy) for x,y in zip(xs,ys) for dx,dy in ((0,0),(0,1),(1,0),(1,1))]
        assert hull==hull_twice_area(corners)
    assert 0<2*area<=hull
    return dict(mask_area=area,hull_twice_area=hull,hull_deficit=(hull-2*area)/hull)


def matrix(rows):
    controls = np.array([r['x'] for r in rows])
    feature = [r['hull_deficit'] for r in rows]
    return np.column_stack([controls,feature]),np.array([r['y'] for r in rows])


def roc_threshold(positive):
    # Select the smallest score among the top ceil(0.9*n) positive scores.
    k = positive.shape[-1] - (9*positive.shape[-1]+9)//10
    return np.partition(positive,k,axis=-1)[...,k]


def confusion(benign,malignant,cut):
    fp = int(sum(benign>=cut))
    tp = int(sum(malignant>=cut))
    return dict(threshold=float(cut),specificity=1-fp/len(benign),sensitivity=tp/len(malignant),
                false_positive=fp,false_negative=len(malignant)-tp)


def assess(rows, models, seed):
    x,y = matrix(rows)
    b,m = np.flatnonzero(y==0),np.flatnonzero(y==1)
    rng = np.random.default_rng(seed)
    bs,ms = rng.choice(b,(B,len(b)),replace=True),rng.choice(m,(B,len(m)),replace=True)
    report = dict(n=len(rows),benign=len(b),malignant=len(m),
                  hull_deficit_auc=auc(x[b,3],x[m,3]),arms={})
    boot = {}
    for name,model in models.items():
        s = score(x[:,:len(model['center'])],model)
        ns,ps = s[b],s[m]
        old = model['threshold_for_90pct_train_sensitivity']
        now = roc_threshold(ps)
        report['arms'][name] = dict(auc=auc(ns,ps), matched_sensitivity=confusion(ns,ps,now),
                                   busbra_locked_cutoff=confusion(ns,ps,old))
        boot[name] = dict(auc=np.array([auc(s[bb],s[mm]) for bb,mm in zip(bs,ms)]),
                          match_spec=(s[bs]<roc_threshold(s[ms])[:,None]).mean(axis=1),
                          locked_spec=(s[bs]<old).mean(axis=1), locked_sens=(s[ms]>=old).mean(axis=1))
    refs = [('auc',('auc',)),('match_spec',('matched_sensitivity','specificity')),
            ('locked_spec',('busbra_locked_cutoff','specificity')),('locked_sens',('busbra_locked_cutoff','sensitivity'))]
    for field,path in refs:
        a,c = report['arms']['baseline'],report['arms']['shape']
        for p in path:
            a,c = a[p],c[p]
        report[field+'_difference'] = interval(c-a,boot['shape'][field]-boot['baseline'][field])
    return report


def score(x,fit):
    z = (x-np.asarray(fit['center']))/fit['scale']
    return fit['intercept'] + z @ np.asarray(fit['coefficients'])


def fit_logistic(x,y):
    center = x.mean(axis=0)
    scale = x.std(axis=0)
    assert np.all(scale>0)
    z = np.column_stack([np.ones(len(x)),(x-center)/scale])
    reg = np.r_[0.0,np.ones(x.shape[1])]
    coef = np.zeros(z.shape[1])
    for step in range(100):
        p = 1/(1+np.exp(-np.clip(z@coef,-40,40)))
        g = z.T@(p-y)+reg*coef
        if max(abs(g))<1e-8:
            break
        h = z.T@(z*(p*(1-p))[:,None])+np.diag(reg)
        coef -= np.linalg.solve(h,g)
    else:
        raise RuntimeError('Logistic estimation failed to converge.')
    result = dict(center=center.tolist(),scale=scale.tolist(),intercept=float(coef[0]),
                  coefficients=coef[1:].tolist(),gradient_max=float(max(abs(g))),steps=step)
    positive = np.sort(score(x,result)[y==1])[::-1]
    result['threshold_for_90pct_train_sensitivity'] = float(positive[int(np.ceil(.90*len(positive)))-1])
    return result


def interval(point, draws):
    return dict(value=float(point), ci95=np.quantile(draws, [.025, .975]).tolist())
