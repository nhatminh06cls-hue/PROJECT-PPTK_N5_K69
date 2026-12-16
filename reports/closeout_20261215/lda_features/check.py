"""Independent identity, aggregation, covariance equation and held-out checks."""
from pathlib import Path
import os,csv
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
D=Path(__file__).resolve().parent;O=D.parent
def rows(path):
    with path.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
p=rows(D/'people.csv');fits=rows(D/'fits.csv');inn=rows(D/'inner.csv')
ids=np.array([int(t['case']) for t in p]);f=np.array([int(t['fold']) for t in p]);s=np.array([int(t['sub']) for t in p]);y=np.array([int(t['truth']) for t in p])
assert len(p)==len(set(ids))==1064 and y.sum()==342 and len(fits)==150
features=np.load(D/'person_features.npy')
assert features.shape==(1064,2,3584) and np.isfinite(features).all()
raw=rows(O/'pptk_mask_average/dilate2_all/selective/audit/measurements.csv')
records={r['image']:r for r in raw}
lookup={int(a):i for i,a in enumerate(ids)}
sums=np.zeros_like(features);counts=np.zeros(len(ids),int)
for fold in range(1,6):
    z=np.load(D/f'features{fold}.npz')
    assert z['features'].shape==(len(z['keys']),2,3584) and max(z['errors'])<1e-4
    for key,x in zip(z['keys'],z['features']):
        r=records[key];i=lookup[int(r['case'])]
        assert int(r['label'])==y[i] and int(r['fold'])==f[i]==fold
        sums[i]+=x;counts[i]+=1
np.testing.assert_allclose(features,sums/counts[:,None,None],atol=1e-12,rtol=0)
assert counts.sum()==1875 and set(counts)=={1,2}
old={int(r['case']):r for r in rows(O/'busbra_logistic_shape_20261215/people.csv')}
for i,r in enumerate(p):
    assert r['truth']==old[int(ids[i])]['truth'] and r['current']==old[int(ids[i])]['current'] and r['flag']==old[int(ids[i])]['flag']
coef=np.load(D/'coefficients.npz')
slmap={'R18':slice(0,1536),'R50':slice(1536,3584),'both':slice(0,3584)}
max_cov=0
for r in fits:
    fold,j=int(r['fold']),int(r['sub']);tr=(f==fold)&(s!=j);te=(f==fold)&(s==j)
    src=int(r['source']=='processed');X=features[:,src,slmap[r['branch']]]
    b=coef[r['key']]
    mu=X[tr].mean(0);sd=X[tr].std(0);sd=np.where(sd>1e-8,sd,1)
    Z=(X[tr]-mu)/sd
    means=np.array([Z[y[tr]==a].mean(0) for a in (0,1)])
    R=Z-means[y[tr]]
    tau=np.sum(R**2)/len(R)/X.shape[1]
    a=float(r['alpha']);w=b[1:]*sd
    # Direct matrix-free covariance multiplication, independent of the dual solver.
    rhs=(1-a)*(R.T@(R@w))/len(R)+a*tau*w
    err=max(abs(rhs-(means[1]-means[0])));max_cov=max(max_cov,err)
    assert err<1e-6
    intercept=-.5*(means[1]+means[0])@w+np.log(sum(y[tr]==1)/sum(y[tr]==0))-mu@b[1:]
    assert abs(intercept-b[0])<1e-8
    eta=b[0]+X[te]@b[1:]
    pro=np.exp(-np.logaddexp(0.,-eta))
    key=r['source']+'_'+r['branch']
    np.testing.assert_allclose(eta,[float(p[i]['eta_'+key]) for i in np.flatnonzero(te)],atol=1e-10,rtol=0)
    np.testing.assert_allclose(pro,[float(p[i]['p_'+key]) for i in np.flatnonzero(te)],atol=1e-12,rtol=0)
    th=float(r['threshold'])
    assert int(r['inner_FP'])<=int(r['FP_limit'])
    candidates=[a for a in inn if a['key']==r['key']]
    best=min(candidates,key=lambda x:float(x['loss']))
    assert float(best['alpha'])==float(r['alpha']) and float(best['loss'])==float(r['loss'])
    for tag,threshold in [('half',0.),('cap',th)]:
        pred=eta>threshold
        assert np.array_equal(pred,[int(p[i][key+'_'+tag]) for i in np.flatnonzero(te)])
        if src:
            pred=pred|np.array([int(p[i]['flag']) for i in np.flatnonzero(te)],bool)
            assert np.array_equal(pred,[int(p[i][key+'_'+tag+'_flag']) for i in np.flatnonzero(te)])
for r in rows(D/'summary.csv'):
    if r['method']=='bright':
        yp=np.array([int(old[int(a)]['bright']) for a in ids])
    else:yp=np.array([int(t[r['method']]) for t in p])
    assert (sum((y==1)&(yp==0)),sum((y==0)&(yp==1)))==(int(r['FN']),int(r['FP']))
print('Verified all identities, 1,875-to-1,064 feature means, 150 covariance equations, priors, coefficients, nested selection and held-out calls.')
print('Maximum covariance equation error',max_cov)

