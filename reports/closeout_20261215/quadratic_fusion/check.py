"""Independent reconstruction and penalized score equations."""
from pathlib import Path
import csv
from collections import Counter
import numpy as np
D=Path(__file__).resolve().parent;O=D.parent
def rows(name):
    with (D/name).open(encoding='utf-8-sig') as h:return list(csv.DictReader(h))
p=rows('people.csv');fits=rows('fits.csv');inn=rows('inner.csv');coef=np.load(D/'coefficients.npz')
y=np.array([int(r['truth']) for r in p]);f=np.array([int(r['fold']) for r in p]);s=np.array([int(r['sub']) for r in p]);ids=[int(r['case']) for r in p]
F=np.array([int(r['flag']) for r in p],bool)
assert len(p)==len(set(ids))==1064 and sum(y)==342 and len(fits)==450
with (O/'busbra_logistic_shape_20261215/people.csv').open(encoding='utf-8-sig') as h:old={int(r['case']):r for r in csv.DictReader(h)}
for r in p:
    prev=old[int(r['case'])]
    for k in ('truth','fold','flag','current','R18','R50','R18_processed','R50_processed'):assert r[k]==prev[k]
Xmap={'raw':np.array([[float(r[k]) for k in ('R18','R50')] for r in p]),
      'processed':np.array([[float(r[k]) for k in ('R18_processed','R50_processed')] for r in p])}
group={}
for r in inn:group.setdefault(r['key'],[]).append(r)
maxerr=0
for r in fits:
    k,j=int(r['fold']),int(r['sub']);tr=(f==k)&(s!=j);te=(f==k)&(s==j)
    assert sum(tr)==int(r['ntrain']) and sum(te)==int(r['ntest']) and not np.any(tr&te)
    X=Xmap[r['source']];a,b=X.T
    if r['model']=='L0':A=X
    elif r['model']=='L1':A=np.column_stack([a,b,a*b])
    else:A=np.column_stack([a,b,a*a,b*b,a*b])
    co=coef[r['key']]
    assert len(co)==A.shape[1]+1
    eta=co[0]+A@co[1:]
    key=r['name']
    np.testing.assert_allclose(eta[te],[float(p[i]['eta_'+key]) for i in np.flatnonzero(te)],atol=1e-10,rtol=0)
    mu=A[tr].mean(0);sd=A[tr].std(0)
    Z=np.column_stack([np.ones(sum(tr)),(A[tr]-mu)/sd])
    bs=np.r_[co[0]+mu@co[1:],co[1:]*sd]
    pro=np.exp(-np.logaddexp(0.,-eta[tr]))
    reg=np.r_[0,np.ones(A.shape[1])*sum(tr)*float(r['lambda_'])]
    g=Z.T@(pro-y[tr])+reg*bs
    assert max(abs(g))<1e-6
    maxerr=max(maxerr,max(abs(g)))
    H=Z.T@((pro*(1-pro))[:,None]*Z)+np.diag(reg)
    assert np.linalg.eigvalsh(H).min()>0
    candidates=group[r['key']]
    if r['policy']=='loss':best=min(candidates,key=lambda z:float(z['loss']))
    else:best=min(candidates,key=lambda z:(-int(z['TP']),int(z['FP']),float(z['loss']),-float(z['lambda_'])))
    assert float(r['lambda_'])==float(best['lambda_']) and float(r['threshold'])==float(best['threshold'])
    assert int(r['inner_FP'])<=int(r['FP_limit'])==int(np.floor(59/722*sum(tr&(y==0))+1e-12))
    add=F if r['flag']=='1' else np.zeros(len(y),bool)
    for tag,threshold in [('half',0.),('cap',float(r['threshold']))]:
        pred=(eta[te]>threshold)|add[te]
        assert np.array_equal(pred,[int(p[i][key+'_'+tag]) for i in np.flatnonzero(te)])
for r in rows('summary.csv'):
    pred=np.array([int(t[r['method']]) for t in p],bool)
    assert (sum(~pred&(y==1)),sum(pred&(y==0)))==(int(r['FN']),int(r['FP']))
rep=rows('repeat20.csv')
assert len(rep)==80 and len({r['seed'] for r in rep})==20
print('Verified all 1,064 identities, 450 fitted objectives, nested model choices and held-out calls. Max gradient',maxerr)
result=[]
for method in dict.fromkeys(r['method'] for r in rep):
    pp=[r for r in rep if r['method']==method]
    fn=np.array([int(r['FN']) for r in pp]);fp=np.array([int(r['FP']) for r in pp])
    rec=dict(method=method,FN_min=min(fn),FN_median=np.median(fn),FN_max=max(fn),FP_min=min(fp),FP_median=np.median(fp),FP_max=max(fp),success=sum(int(r['target']) for r in pp))
    result.append(rec);print(rec)
with (D/'repeat_summary.csv').open('w',encoding='utf-8-sig',newline='') as h:
    w=csv.DictWriter(h,fieldnames=list(result[0]));w.writeheader();w.writerows(result)

