from pathlib import Path
import sys,csv,math,time
import numpy as np
D=Path(__file__).resolve().parent
O=D.parent
sys.path.insert(0,str(O/'stacking_1064_20261214'))
import stack as old
c=old.c;y=c.y;ids=c.ids;fold=c.f;n=len(y)
L=O/'busbra_light_20261214';K=O/'busbra_local_20261215'
def rows(p):
    with p.open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
def save(name,rs):
    with (D/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def sigmoid(x):return np.exp(-np.logaddexp(0.,-x))
def fit(X,Y,lam):
    mu=X.mean(0);sd=X.std(0);assert np.all(sd>1e-10)
    Z=np.column_stack([np.ones(len(Y)),(X-mu)/sd])
    reg=np.r_[0,np.ones(X.shape[1])*len(Y)*lam]
    b=np.zeros(Z.shape[1])
    def loss(t):
        eta=Z@t
        return np.sum(np.logaddexp(0.,eta)-Y*eta)+.5*np.dot(reg*t,t)
    for it in range(100):
        p=sigmoid(Z@b);g=Z.T@(p-Y)+reg*b
        if max(abs(g))<1e-7:break
        H=Z.T@((p*(1-p))[:,None]*Z)+np.diag(reg)
        delta=np.linalg.solve(H,g)
        for step in 2.**(-np.arange(30)):
            if loss(b-step*delta)<=loss(b)+1e-11:
                b-=step*delta;break
        else:raise ArithmeticError('fit failed')
    assert max(abs(g))<1e-6
    co=np.r_[b[0]-sum(b[1:]*mu/sd),b[1:]/sd]
    return co
def forecast(co,X):return sigmoid(co[0]+X@co[1:])
def split(ix,k,rng):
    a=np.zeros(n,int)
    for v in (0,1):
        for j,z in enumerate(np.array_split(rng.permutation(ix[y[ix]==v]),k),1):a[z]=j
    return a
raw=np.column_stack([c.avg(c.members.mean(0)),c.avg(c.clean50)])
post=np.full((1875,4),np.nan)
lookup={int(r['case']):r for r in rows(K/'cases.csv')}
choose=np.array([int(lookup[i]['low']) and c.sel[j] for j,i in enumerate(ids)])
for k in range(1,6):
    with np.load(K/f'local{k}.npz') as z:
        ix=z['ix']
        assert np.array_equal(z['keys'],[c.measurements[i]['image'] for i in ix])
        ix_level=np.where(choose[c.ix[ix]],6,0)
        post[ix]=z['out'][np.arange(len(ix)),ix_level]
assert np.isfinite(post).all()
processed=np.column_stack([c.avg(post[:,:3].mean(1)),c.avg(post[:,3])])
flag=(abs(raw[:,0]-raw[:,1])>=.8)&(c.hw>=c.H)
current=(processed.mean(1)>.5)|flag
bright=np.array([int(lookup[i]['control']) for i in ids],bool)
assert sum(~current&(y==1))==43 and sum(current&(y==0))==59
assert np.array_equal(current,np.array([int(lookup[i]['dec10'] if choose[j] else lookup[i]['control']) for j,i in enumerate(ids)],bool))
Xmap={'raw':raw,'processed':processed}
LAM=np.array([.001,.01,.1,1.])
def metric(v):
    fn=int(sum((y==1)&~v));fp=int(sum((y==0)&v))
    return dict(FN=fn,FP=fp,correct=n-fn-fp,accuracy=(n-fn-fp)/n,
        sensitivity=1-fn/342,specificity=1-fp/722,target=int(fn<43 and fp<=59),beats_bright=int(fn<44 and fp<=59))
def evaluate(seed):
    rng=np.random.default_rng(seed)
    sub=np.zeros(n,int)
    for k in range(1,6):
        ix=np.flatnonzero(fold==k);sub[ix]=split(ix,5,rng)[ix]
    p={};cut={};fits=[];levels=[]
    for source,X in Xmap.items():
        for m in (0,1):
            key=f'{source}_M{m}'
            p[key]=np.full(n,np.nan);cut[key]=np.full(n,np.nan)
    for k in range(1,6):
        for j in range(1,6):
            tr=np.flatnonzero((fold==k)&(sub!=j));te=np.flatnonzero((fold==k)&(sub==j))
            inner=split(tr,4,rng)
            assert not np.intersect1d(tr,te).size
            cap=sum((y[tr]==0)&current[tr])
            for source,X in Xmap.items():
                for m in (0,1):
                    key=f'{source}_M{m}'
                    A=np.column_stack([X,c.hw]) if m else X
                    pi=np.full((len(LAM),len(tr)),np.nan)
                    for h in range(1,5):
                        a=tr[inner[tr]!=h];b=tr[inner[tr]==h]
                        for li,lam in enumerate(LAM):
                            co=fit(A[a],y[a],lam)
                            pi[li,inner[tr]==h]=forecast(co,A[b])
                    loss=np.mean(np.logaddexp(0.,-np.log(np.clip(pi,1e-14,1-1e-14)/(1-np.clip(pi,1e-14,1-1e-14))))*y[tr]+
                        np.logaddexp(0.,np.log(np.clip(pi,1e-14,1-1e-14)/(1-np.clip(pi,1e-14,1-1e-14))))*(1-y[tr]),axis=1)
                    # probabilities, all strictly inside (0,1)
                    np.testing.assert_allclose(loss,-np.mean(y[tr]*np.log(pi)+(1-y[tr])*np.log1p(-pi),axis=1),atol=1e-12)
                    best=int(np.argmin(loss));lam=LAM[best]
                    co=fit(A[tr],y[tr],lam);threshold=old.pick(pi[best],y[tr],cap)
                    p[key][te]=forecast(co,A[te]);cut[key][te]=threshold
                    fits.append(dict(source=source,model=m,fold=k,sub=j,nfit=len(tr),ntest=len(te),lambda_=lam,
                        inner_loss=loss[best],threshold=threshold,FP_limit=cap,inner_FP=sum((pi[best]>threshold)&(y[tr]==0)),
                        intercept=co[0],b18=co[1],b50=co[2],bHW=co[3] if m else 0))
                    for li,l in enumerate(LAM):levels.append(dict(source=source,model=m,fold=k,sub=j,lambda_=l,loss=loss[li],selected=int(li==best)))
    predictions={}
    for key,q in p.items():
        assert np.isfinite(q).all() and np.isfinite(cut[key]).all()
        predictions[key+'_half']=q>.5;predictions[key+'_cap']=q>cut[key]
        if key.startswith('processed'):
            predictions[key+'_half_flag']=(q>.5)|flag
            predictions[key+'_cap_flag']=(q>cut[key])|flag
    return predictions,p,cut,sub,fits,levels
def main():
    start=time.monotonic()
    res=evaluate(20261215)
    preds,p,t,sub,fits,levels=res
    save('fits.csv',fits);save('inner.csv',levels)
    summary=[dict(method=key,**metric(v)) for key,v in [('mean_original',raw.mean(1)>.5),('bright',bright),('current',current),*preds.items()]]
    save('summary.csv',summary)
    for r in summary:print(r['method'],r['FN'],r['FP'],r['target'],flush=True)
    save('people.csv',[dict(case=ids[i],fold=fold[i],subfold=sub[i],truth=y[i],hw=c.hw[i],R18=raw[i,0],R50=raw[i,1],
        R18_processed=processed[i,0],R50_processed=processed[i,1],flag=int(flag[i]),current=int(current[i]),bright=int(bright[i]),
        **{key:int(v[i]) for key,v in preds.items()},**{'p_'+k:v[i] for k,v in p.items()},**{'t_'+k:v[i] for k,v in t.items()}) for i in range(n)])
    changes=[]
    for key,v in preds.items():
        for i in np.flatnonzero(current!=v):changes.append(dict(method=key,case=ids[i],fold=fold[i],truth=y[i],before=int(current[i]),after=int(v[i]),fixed=int(v[i]==y[i])))
    save('changes.csv',changes)
    allpred={**preds,'current':current,'bright':bright};pair=[]
    rng=np.random.default_rng(20261215)
    w=np.zeros((5000,n),np.int32)
    for k in range(1,6):
        for g in (0,1):
            ix=np.flatnonzero((fold==k)&(y==g))
            w[:,ix]=rng.multinomial(len(ix),np.ones(len(ix))/len(ix),5000)
    for key,v in preds.items():
        refs=['current',key.replace('_M1','_M0')] if '_M1' in key else ['current']
        for r in refs:
            before=allpred[r]
            good=(before!=y)&(v==y);bad=(before==y)&(v!=y)
            row=dict(method=key,ref=r,saved=sum(good&(y==1)),lost=sum(bad&(y==1)),fixedFP=sum(good&(y==0)),newFP=sum(bad&(y==0)),p_total=old.exact(good.sum(),bad.sum()))
            for cls,tag in [(1,'FN'),(0,'FP')]:
                diff=((bad*1-good*1)*(y==cls)).astype(np.int32)
                lo,hi=np.quantile(w@diff,[.025,.975])
                row['delta_'+tag]=sum(diff);row[tag+'_low']=lo;row[tag+'_high']=hi
            pair.append(row)
    save('paired.csv',pair)
    reps=[]
    for s in range(20261216,20261236):
        repeat=evaluate(s)[0]
        for key,v in repeat.items():reps.append(dict(seed=s,method=key,**metric(v)))
        print('seed',s,'elapsed',round(time.monotonic()-start,1),flush=True)
    save('repeat20.csv',reps)
    for key in preds:
        rr=[r for r in reps if r['method']==key]
        print('REPEAT',key, 'fn',np.quantile([r['FN'] for r in rr],[0,.5,1]),'fp',np.quantile([r['FP'] for r in rr],[0,.5,1]),'success',sum(r['target'] for r in rr),flush=True)
if __name__=='__main__':main()

