import os,sys,csv,time
os.environ['OPENBLAS_NUM_THREADS']='1'
from pathlib import Path
import numpy as np
D=Path(__file__).resolve().parent;O=D.parent
sys.path.insert(0,str(O/'busbra_logistic_shape_20261215'))
from run import c,fit,raw,processed,current,flag,old,split as split_groups
sys.path.insert(0,str(O/'busbra_constrained_fusion_20261215'))
from fit import fit_weight
y=c.y;ids=c.ids;fold=c.f;n=len(y)
ALPHA=59/722
LAM=np.array([.0001,.001,.01,.1,1.])
def save(file,rows):
    with (D/file).open('w',encoding='utf-8-sig',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def sigmoid(z):return np.exp(-np.logaddexp(0.,-z))
def design(X,m):
    a,b=X.T
    if m=='L0':return X
    if m=='L1':return np.column_stack([X,a*b])
    return np.column_stack([X,a*a,b*b,a*b])
def pick(z,Y,F):
    cap=int(np.floor(ALPHA*sum(Y==0)+1e-12))
    forced=sum(F&(Y==0))
    assert forced<=cap
    neg=np.sort(z[(Y==0)&~F])
    threshold=neg[len(neg)-(cap-forced)-1]
    pred=(z>threshold)|F
    tp=sum(pred&(Y==1));fp=sum(pred&(Y==0))
    assert fp<=cap
    return float(threshold),int(tp),int(fp),cap
def metrics(pred):
    fn=int(sum(~pred&(y==1)));fp=int(sum(pred&(y==0)))
    return dict(FN=fn,FP=fp,correct=n-fn-fp,accuracy=(n-fn-fp)/n,sensitivity=1-fn/342,specificity=1-fp/722,target=int(fn<43 and fp<=59))
def evaluate(seed,keep=False):
    rng=np.random.default_rng(seed);sub=np.zeros(n,int)
    for k in range(1,6):
        ix=np.flatnonzero(fold==k);sub[ix]=split_groups(ix,5,rng)[ix]
    scores={};thresholds={};fits=[];coef={};inner=[]
    sources=[('raw',raw),('processed',processed)] if keep else [('processed',processed)]
    models=['L0','L1','L2'] if keep else ['L0','L2']
    policies=['loss','sensitivity'] if keep else ['sensitivity']
    for source,X in sources:
        for model in models:
            for policy in policies:
                for addflag in ([0,1] if source=='processed' else [0]):
                    name=f'{source}_{model}_{policy}'+('_flag' if addflag else '')
                    scores[name]=np.full(n,np.nan);thresholds[name]=np.full(n,np.nan)
    for k in range(1,6):
        for j in range(1,6):
            tr=np.flatnonzero((fold==k)&(sub!=j));te=np.flatnonzero((fold==k)&(sub==j))
            inn=split_groups(tr,4,rng)
            for source,X in sources:
                for model in models:
                    A=design(X,model);z=np.full((len(LAM),len(tr)),np.nan)
                    for h in range(1,5):
                        a=tr[inn[tr]!=h];b=tr[inn[tr]==h]
                        for l,lam in enumerate(LAM):
                            beta=fit(A[a],y[a],lam)
                            z[l,inn[tr]==h]=beta[0]+A[b]@beta[1:]
                    loss=np.mean(np.logaddexp(0.,z)-y[tr]*z,axis=1)
                    states={l:fit(A[tr],y[tr],lam) for l,lam in enumerate(LAM)}
                    for addflag in ([0,1] if source=='processed' else [0]):
                        F=flag if addflag else np.zeros(n,bool)
                        candidates=[pick(zz,y[tr],F[tr]) for zz in z]
                        for policy in policies:
                            if policy=='loss':chosen=int(np.argmin(loss))
                            else:chosen=min(range(len(LAM)),key=lambda l:(-candidates[l][1],candidates[l][2],loss[l],-LAM[l]))
                            cut,tp,fp,cap=candidates[chosen]
                            name=f'{source}_{model}_{policy}'+('_flag' if addflag else '')
                            beta=states[chosen]
                            scores[name][te]=beta[0]+A[te]@beta[1:];thresholds[name][te]=cut
                            if keep:
                                key=f'{name}_f{k}_s{j}';coef[key]=beta
                                fits.append(dict(name=name,source=source,model=model,policy=policy,flag=addflag,fold=k,sub=j,
                                    ntrain=len(tr),ntest=len(te),key=key,lambda_=LAM[chosen],inner_loss=loss[chosen],threshold=cut,
                                    inner_TP=tp,inner_FP=fp,FP_limit=cap))
                                for l,lam in enumerate(LAM):
                                    inner.append(dict(key=key,lambda_=lam,loss=loss[l],threshold=candidates[l][0],TP=candidates[l][1],FP=candidates[l][2],selected=int(l==chosen)))
    pred={}
    for key,z in scores.items():
        F=flag if key.endswith('_flag') else np.zeros(n,bool)
        assert np.isfinite(z).all() and np.isfinite(thresholds[key]).all()
        pred[key+'_cap']=(z>thresholds[key])|F
        if keep:pred[key+'_half']=(z>0)|F
    return pred,scores,thresholds,sub,fits,coef,inner
def main():
    start=time.monotonic()
    pred,z,t,sub,fits,coef,inn=evaluate(20261215,True)
    save('fits.csv',fits);save('inner.csv',inn);np.savez(D/'coefficients.npz',**coef)
    summary=[dict(method=key,**metrics(p)) for key,p in [('current',current),*pred.items()]]
    save('summary.csv',summary)
    for r in summary:
        if r['method']=='current' or 'sensitivity' in r['method']:print(r['method'],r['FN'],r['FP'],r['target'],flush=True)
    save('people.csv',[dict(case=ids[i],fold=fold[i],sub=sub[i],truth=y[i],R18=raw[i,0],R50=raw[i,1],R18_processed=processed[i,0],R50_processed=processed[i,1],flag=int(flag[i]),current=int(current[i]),
        **{k:int(v[i]) for k,v in pred.items()},**{'eta_'+k:v[i] for k,v in z.items()},**{'t_'+k:v[i] for k,v in t.items()}) for i in range(n)])
    prob=[]
    for key,zz in z.items():
        p=sigmoid(zz);diff=zz[y==1,None]-zz[y==0]
        prob.append(dict(method=key,AUC=np.mean((diff>0)+.5*(diff==0)),Brier=np.mean((p-y)**2),logloss=np.mean(np.logaddexp(0.,zz)-y*zz)))
    save('probability.csv',prob)
    rng=np.random.default_rng(20261215);w=np.zeros((5000,n),np.int32)
    for k in range(1,6):
        for cls in (0,1):
            ix=np.flatnonzero((fold==k)&(y==cls));w[:,ix]=rng.multinomial(len(ix),np.ones(len(ix))/len(ix),5000)
    changes=[];paired=[];folds=[]
    for key,post in pred.items():
        refs=['current']+([key.replace('_L2_','_L0_')] if '_L2_' in key else [])
        for ref in refs:
            pre=current if ref=='current' else pred[ref]
            good=(pre!=y)&(post==y);bad=(pre==y)&(post!=y)
            r=dict(method=key,ref=ref,saved=sum(good&(y==1)),lost=sum(bad&(y==1)),fixedFP=sum(good&(y==0)),newFP=sum(bad&(y==0)),p_total=old.exact(sum(good),sum(bad)))
            for cls,tag in [(1,'FN'),(0,'FP')]:
                d=(bad*1-good*1)*(y==cls);r['delta_'+tag]=sum(d);r[tag+'_low'],r[tag+'_high']=np.quantile(w@d,[.025,.975])
            paired.append(r)
        for i in np.flatnonzero(post!=current):changes.append(dict(method=key,case=ids[i],fold=fold[i],truth=y[i],fixed=int(post[i]==y[i])))
        for k in range(1,6):
            g=fold==k;folds.append(dict(method=key,fold=k,FN=sum(g&(y==1)&~post),FP=sum(g&(y==0)&post)))
    save('paired.csv',paired);save('changes.csv',changes);save('folds.csv',folds)
    repeat=[]
    for seed in range(20261216,20261236):
        p=evaluate(seed)[0]
        for key,v in p.items():repeat.append(dict(seed=seed,method=key,**metrics(v)))
        save('repeat20.csv',repeat)
        print('seed',seed,'seconds',round(time.monotonic()-start,1),flush=True)
    print('Complete',flush=True)
if __name__=='__main__':main()

