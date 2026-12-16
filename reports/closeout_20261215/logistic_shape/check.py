"""Independent check of identity, held-out predictions and penalized likelihood optimum."""
from pathlib import Path
import csv,math
import numpy as np
D=Path(__file__).resolve().parent;O=D.parent
def read(p):
    with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def save(name,r):
    with (D/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(r[0]));w.writeheader();w.writerows(r)
r=read(D/'people.csv');n=len(r)
col=lambda k:np.array([float(u[k]) for u in r])
y=col('truth').astype(int);ids=col('case').astype(int)
f=col('fold').astype(int);s=col('subfold').astype(int)
assert n==len(set(ids))==1064 and sum(y)==342
raw=np.column_stack([col('R18'),col('R50')]);processed=np.column_stack([col('R18_processed'),col('R50_processed')]);hw=col('hw')
original=read(O/'stacking_1064_20261214/people_within.csv')
assert np.array_equal(ids,[int(t['case']) for t in original])
np.testing.assert_allclose(raw,np.array([[float(t[k]) for k in ('R18','R50')] for t in original]),rtol=0,atol=1e-12)
im=read(O/'pptk_mask_average/dilate2_all/selective/audit/measurements.csv')
for i,who in enumerate(ids):
    ims=[t for t in im if int(t['case'])==who]
    assert all(int(a['label'])==y[i] and int(a['fold'])==f[i] for a in ims)
    assert abs(hw[i]-np.mean([float(a['height_width']) for a in ims]))<1e-12
ref={int(t['case']):t for t in read(O/'busbra_local_20261215/cases.csv')}
for i,who in enumerate(ids):
    j=ref[who]
    use=j['low']=='1' and j['dilated']=='1'
    assert bool(col('current')[i])==bool(int(j['dec10' if use else 'control']))
    assert ((processed[i].mean()>.5) or bool(col('flag')[i]))==bool(col('current')[i])
fits=read(D/'fits.csv');grid=read(D/'inner.csv')
max_grad=0
for z in fits:
    k,j=int(z['fold']),int(z['sub'])
    tr=(f==k)&(s!=j);te=(f==k)&(s==j)
    X=raw if z['source']=='raw' else processed
    A=np.column_stack([X,hw]) if z['model']=='1' else X
    B=np.array([float(z[v]) for v in ['intercept','b18','b50']+(['bHW'] if z['model']=='1' else [])])
    p=1/(1+np.exp(-(B[0]+A@B[1:])))
    key=z['source']+'_M'+z['model']
    np.testing.assert_allclose(p[te],col('p_'+key)[te],rtol=0,atol=1e-12)
    assert np.all(col('t_'+key)[te]==float(z['threshold']))
    mu,sd=A[tr].mean(0),A[tr].std(0)
    Z=np.column_stack([np.ones(sum(tr)),(A[tr]-mu)/sd])
    bs=np.r_[B[0]+B[1:]@mu,B[1:]*sd]
    lam=float(z['lambda_'])
    penalty=np.r_[0,np.ones(A.shape[1])*sum(tr)*lam]
    gradient=Z.T@(p[tr]-y[tr])+penalty*bs
    assert max(abs(gradient))<1e-6
    max_grad=max(max_grad,max(abs(gradient)))
    H=Z.T@((p[tr]*(1-p[tr]))[:,None]*Z)+np.diag(penalty)
    assert np.linalg.eigvalsh(H).min()>0
    candidates=[u for u in grid if u['source']==z['source'] and u['model']==z['model'] and u['fold']==z['fold'] and u['sub']==z['sub']]
    assert float(z['inner_loss'])==min(float(u['loss']) for u in candidates)
    for tag in ['half','cap']:
        pred=p>.5 if tag=='half' else p>float(z['threshold'])
        assert np.array_equal(pred[te],col(key+'_'+tag)[te])
        if z['source']=='processed':assert np.array_equal((pred|col('flag').astype(bool))[te],col(key+'_'+tag+'_flag')[te])
assert max_grad<1e-6
print('Verified identities, raw scores, H/W, current processed comparator, all fits and out-of-sample predictions.',max_grad)
for a in read(D/'summary.csv'):
    name=a['method']
    pred=(raw.mean(1)>.5) if name=='mean_original' else col(name).astype(bool)
    assert (sum(~pred&(y==1)),sum(pred&(y==0)))==(int(a['FN']),int(a['FP']))
# probability metrics never use a learned threshold
prob=[]
for source,X in [('raw',raw),('processed',processed)]:
    for model in (0,1):
        p=col('p_'+source+'_M'+str(model))
        diff=p[y==1,None]-p[y==0]
        auc=np.mean((diff>0)+.5*(diff==0))
        ll=-np.mean(y*np.log(p)+(1-y)*np.log1p(-p))
        brier=np.mean((p-y)**2)
        cf=[q for q in fits if q['source']==source and q['model']==str(model)]
        h=np.array([float(t['bHW']) for t in cf])
        prob.append(dict(source=source,model=model,AUC=auc,Brier=brier,logloss=ll,
            positive_hw=sum(h>0),hw_low=min(h),hw_median=np.median(h),hw_high=max(h)))
print('probability',prob)
save('probability.csv',prob)
# cases made newly false-negative specifically by adding height/width to a probability combiner
changes=[]
for src in ['raw','processed']:
    for tag in ['half','cap']:
        a=col(src+'_M0_'+tag).astype(bool);b=col(src+'_M1_'+tag).astype(bool)
        for i in np.flatnonzero(a!=b):
            changes.append(dict(source=src,threshold=tag,case=ids[i],fold=f[i],truth=y[i],hw=hw[i],
                p18=raw[i,0],p50=raw[i,1],p0=col('p_'+src+'_M0')[i],p1=col('p_'+src+'_M1')[i],
                t0=.5 if tag=='half' else col('t_'+src+'_M0')[i],t1=.5 if tag=='half' else col('t_'+src+'_M1')[i],
                fixed=int(b[i]==y[i])))
save('effect_hw.csv',changes)

