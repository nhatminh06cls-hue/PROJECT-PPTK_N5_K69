"""Within-CNN-fold LDA of frozen embeddings. Patient-level, nested shrinkage and thresholds."""
import os
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import sys,csv,time,math
import numpy as np
D=Path(__file__).resolve().parent;O=D.parent
sys.path.insert(0,str(O/'busbra_logistic_shape_20261215'))
from run import c,current,bright,flag,old
y=c.y;f=c.f;n=len(y);ids=c.ids
ALPHA=[.1,.5,.9,.99,1.]
BRANCH={'R18':slice(0,1536),'R50':slice(1536,3584),'both':slice(0,3584)}
def save(file,rs):
    with (D/file).open('w',encoding='utf-8-sig',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def sigmoid(x):return np.exp(-np.logaddexp(0.,-x))
def pick_margin(score,Y,cap):
    u=np.unique(score)
    cuts=np.unique(np.r_[u[0]-1.,0.,u[:-1]+np.diff(u)/2,u[-1]])
    fn=np.searchsorted(np.sort(score[Y==1]),cuts,side='right')
    fp=sum(Y==0)-np.searchsorted(np.sort(score[Y==0]),cuts,side='right')
    ix=np.flatnonzero(fp<=cap)
    j=ix[np.lexsort((-cuts[ix],abs(cuts[ix]),fp[ix],fn[ix]))[0]]
    return cuts[j]
def features():
    x=np.full((1875,2,3584),np.nan)
    for k in range(1,6):
        with np.load(D/f'features{k}.npz') as z:
            ix=z['ix']
            assert np.array_equal(ix,np.flatnonzero(f[c.ix]==k))
            assert z['keys'].tolist()==[c.measurements[i]['image'] for i in ix]
            assert max(z['errors'])<1e-4
            x[ix]=z['features']
    assert np.isfinite(x).all()
    return np.stack([np.stack([c.avg(v) for v in x[:,s].T],1) for s in range(2)],1)
def prepare(A,Y):
    mu=A.mean(0);sd=A.std(0);sd=np.where(sd>1e-8,sd,1.)
    Z=(A-mu)/sd
    M=np.array([Z[Y==j].mean(0) for j in (0,1)])
    R=Z-M[Y]
    v,U=np.linalg.eigh((R@R.T)/len(Y))
    assert v.min()>-1e-8
    v=np.maximum(v,0)
    tau=np.sum(R*R)/len(Y)/A.shape[1]
    diff=M[1]-M[0]
    proj=U.T@(R@diff)
    prior=np.log(sum(Y==1)/sum(Y==0))
    assert tau>0 and np.isfinite(R).all()
    return mu,sd,M,R,v,U,tau,diff,proj,prior
def coefficient(state,a):
    mu,sd,M,R,v,U,tau,diff,proj,prior=state
    delta=a*tau
    w=diff/delta-((1-a)/len(R)/delta)*(R.T@(U@(proj/(delta+(1-a)*v))))
    bias=-.5*(M[1]+M[0])@w+prior
    beta=w/sd
    return np.r_[bias-mu@beta,beta]
def score(co,X):return co[0]+X@co[1:]
def split(ix,num,rng):
    s=np.zeros(n,int)
    for cls in (0,1):
        for j,q in enumerate(np.array_split(rng.permutation(ix[y[ix]==cls]),num),1):s[q]=j
    return s
def metrics(pred):
    fn=int(sum(~pred&(y==1)));fp=int(sum(pred&(y==0)))
    return dict(FN=fn,FP=fp,correct=n-fn-fp,accuracy=(n-fn-fp)/n,sens=1-fn/342,spec=1-fp/722,
        target=int(fn<43 and fp<=59))
def evaluate(x,seed,keep=False):
    rng=np.random.default_rng(seed)
    branches=BRANCH if keep else {'both':BRANCH['both']}
    sub=np.zeros(n,int)
    for k in range(1,6):
        who=np.flatnonzero(f==k);sub[who]=split(who,5,rng)[who]
    probability={};threshold={};fits=[];coefs={};inner=[]
    for src in ('raw','processed'):
        for branch in branches:
            name=src+'_'+branch;probability[name]=np.full(n,np.nan);threshold[name]=np.full(n,np.nan)
    for k in range(1,6):
        for j in range(1,6):
            tr=np.flatnonzero((f==k)&(sub!=j));te=np.flatnonzero((f==k)&(sub==j))
            ins=split(tr,4,rng)
            assert not np.intersect1d(tr,te).size
            cap=sum(current[tr]&(y[tr]==0))
            for s,src in enumerate(('raw','processed')):
                for branch,sl in branches.items():
                    name=src+'_'+branch;A=x[:,s,sl]
                    eta=np.full((len(ALPHA),len(tr)),np.nan)
                    for h in range(1,5):
                        train=tr[ins[tr]!=h];val=tr[ins[tr]==h]
                        state=prepare(A[train],y[train])
                        for a,alpha in enumerate(ALPHA):
                            co=coefficient(state,alpha);eta[a,ins[tr]==h]=score(co,A[val])
                    loss=np.mean(np.logaddexp(0.,eta)-y[tr]*eta,axis=1)
                    a=int(np.argmin(loss));alpha=ALPHA[a]
                    p=eta[a]
                    cutoff=pick_margin(p,y[tr],cap)
                    co=coefficient(prepare(A[tr],y[tr]),alpha)
                    pred=score(co,A[te])
                    probability[name][te]=pred;threshold[name][te]=cutoff
                    if keep:
                        key=f'{name}_f{k}_s{j}'
                        coefs[key]=co
                        fits.append(dict(source=src,branch=branch,fold=k,sub=j,key=key,alpha=alpha,loss=loss[a],threshold=cutoff,n_train=len(tr),n_test=len(te),FP_limit=cap,inner_FP=sum((p>cutoff)&(y[tr]==0))))
                        for a,alpha in enumerate(ALPHA):inner.append(dict(key=key,alpha=alpha,loss=loss[a],selected=int(alpha==ALPHA[np.argmin(loss)])))
    decisions={}
    for key,p in probability.items():
        assert np.isfinite(p).all() and np.isfinite(threshold[key]).all()
        decisions[key+'_half']=p>0;decisions[key+'_cap']=p>threshold[key]
        if key.startswith('processed'):
            decisions[key+'_half_flag']=(p>0)|flag
            decisions[key+'_cap_flag']=(p>threshold[key])|flag
    return decisions,probability,threshold,sub,fits,coefs,inner
def main():
    start=time.monotonic();x=features()
    np.save(D/'person_features.npy',x)
    decisions,p,t,s,fits,coefs,inn=evaluate(x,20261215,True)
    save('fits.csv',fits);save('inner.csv',inn);np.savez(D/'coefficients.npz',**coefs)
    summary=[dict(method=k,**metrics(v)) for k,v in [('current',current),('bright',bright),*decisions.items()]]
    save('summary.csv',summary)
    for r in summary:print(r['method'],r['FN'],r['FP'],r['target'],flush=True)
    save('people.csv',[dict(case=ids[i],fold=f[i],sub=s[i],truth=y[i],flag=int(flag[i]),current=int(current[i]),
        **{k:int(v[i]) for k,v in decisions.items()},**{'p_'+k:float(sigmoid(v[i])) for k,v in p.items()},
        **{'eta_'+k:v[i] for k,v in p.items()},**{'t_'+k:v[i] for k,v in t.items()}) for i in range(n)])
    changes=[]
    for key,v in decisions.items():
        for i in np.flatnonzero(v!=current):changes.append(dict(method=key,case=ids[i],fold=f[i],truth=y[i],before=int(current[i]),after=int(v[i]),fixed=int(v[i]==y[i])))
    save('changes.csv',changes)
    probability_stats=[]
    for name,z in p.items():
        diff=z[y==1,None]-z[y==0]
        zz=sigmoid(z)
        probability_stats.append(dict(method=name,AUC=np.mean((diff>0)+.5*(diff==0)),Brier=np.mean((zz-y)**2),
            logloss=np.mean(np.logaddexp(0.,z)-y*z)))
    save('probability.csv',probability_stats)
    rng=np.random.default_rng(20261215);w=np.zeros((5000,n),np.int32)
    for k in range(1,6):
        for cls in (0,1):
            ix=np.flatnonzero((f==k)&(y==cls))
            w[:,ix]=rng.multinomial(len(ix),np.ones(len(ix))/len(ix),5000)
    pairs=[];folds=[]
    for key,v in decisions.items():
        good=(current!=y)&(v==y);bad=(current==y)&(v!=y)
        r=dict(method=key,saved=sum(good&(y==1)),lost=sum(bad&(y==1)),fixedFP=sum(good&(y==0)),newFP=sum(bad&(y==0)),
            p_total=old.exact(sum(good),sum(bad)))
        for cls,tag in [(1,'FN'),(0,'FP')]:
            diff=(bad*1-good*1)*(y==cls)
            r['delta_'+tag]=sum(diff);r[tag+'_low'],r[tag+'_high']=np.quantile(w@diff,[.025,.975])
        pairs.append(r)
        for k in range(1,6):
            g=f==k
            folds.append(dict(method=key,fold=k,FN=sum(g&(y==1)&~v),FP=sum(g&(y==0)&v),saved=sum(g&good&(y==1)),lost=sum(g&bad&(y==1)),fixedFP=sum(g&good&(y==0)),newFP=sum(g&bad&(y==0))))
    save('paired.csv',pairs);save('folds.csv',folds)
    print('main seconds',round(time.monotonic()-start,1),flush=True)
    repeats=[]
    for seed in range(20261216,20261236):
        res=evaluate(x,seed)[0]
        for name,v in res.items():repeats.append(dict(seed=seed,method=name,**metrics(v)))
        save('repeat20.csv',repeats)
        print('seed',seed,'seconds',round(time.monotonic()-start,1),flush=True)
    print('Complete',flush=True)
if __name__=='__main__':main()

