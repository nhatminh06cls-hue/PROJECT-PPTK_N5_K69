from pathlib import Path
import os,sys,csv,time
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np
D=Path(__file__).resolve().parent;O=D.parent
sys.path.insert(0,str(O/'busbra_logistic_shape_20261215'))
from run import c,raw,processed,flag,current,old
y=c.y;ids=c.ids;fold=c.f;n=len(y)
WEIGHTS=np.linspace(0,1,1001);ALPHA=59/722
SOURCES={'raw':(raw,np.zeros(n,bool)),'processed':(processed,np.zeros(n,bool)),'processed_flag':(processed,flag)}
def save(name,rs):
    with (D/name).open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rs[0]));w.writeheader();w.writerows(rs)
def fit_weight(X,Y,F,learn=True,keep=False):
    w=WEIGHTS if learn else np.array([.5])
    score=X[:,1]+w[:,None]*(X[:,0]-X[:,1])
    cap=int(np.floor(ALPHA*sum(Y==0)+1e-12))
    forced=int(sum(F&(Y==0)))
    assert forced<=cap
    neg=score[:,(Y==0)&~F]
    need=cap-forced
    rank=neg.shape[1]-need-1
    assert rank>=0
    cut=np.partition(neg,rank,axis=1)[:,rank]
    pred=(score>cut[:,None])|F
    fp=np.sum(pred&(Y==0),axis=1)
    tp=np.sum(pred&(Y==1),axis=1)
    assert np.all(fp<=cap)
    best=np.lexsort((w,abs(cut-.5),abs(w-.5),fp,-tp))[0]
    rows=None
    if keep:
        rows=[dict(weight18=a,threshold=t,TP=b,FP=d,FP_limit=cap,chosen=int(j==best)) for j,(a,t,b,d) in enumerate(zip(w,cut,tp,fp))]
    return w[best],cut[best],tp[best],fp[best],cap,rows
def split(seed):
    rng=np.random.default_rng(seed);sub=np.zeros(n,int)
    for k in range(1,6):
        for cls in (0,1):
            for j,ix in enumerate(np.array_split(rng.permutation(np.flatnonzero((fold==k)&(y==cls))),5),1):sub[ix]=j
    return sub
def metrics(p):
    fn=int(sum((y==1)&~p));fp=int(sum((y==0)&p))
    return dict(FN=fn,FP=fp,correct=n-fn-fp,accuracy=(n-fn-fp)/n,sensitivity=1-fn/342,
        specificity=1-fp/722,FPR=fp/722,target=int(fn<43 and fp<=59),target_literal817=int(fn<43 and fp/722<=.0817))
def evaluate(seed,keep=False):
    sub=split(seed);preds={};scores={};thresholds={};params={};fits=[];grid=[]
    for name,(X,F) in SOURCES.items():
        for mode in ('weighted','mean_cap'):
            key=name+'_'+mode
            pred=np.zeros(n,bool);s=np.full(n,np.nan);th=np.full(n,np.nan);ws=np.full(n,np.nan);times=np.zeros(n,int)
            for k in range(1,6):
                for j in range(1,6):
                    tr=(fold==k)&(sub!=j);te=(fold==k)&(sub==j)
                    assert not np.any(tr&te)
                    w,t,tp,fp,cap,g=fit_weight(X[tr],y[tr],F[tr],mode=='weighted',keep)
                    score=X[te,1]+w*(X[te,0]-X[te,1])
                    s[te]=score;th[te]=t;ws[te]=w
                    pred[te]=(score>t)|F[te];times[te]+=1
                    if keep:
                        fits.append(dict(method=key,fold=k,sub=j,nfit=sum(tr),ntest=sum(te),mal_fit=sum(tr&(y==1)),ben_fit=sum(tr&(y==0)),w18=w,w50=1-w,threshold=t,train_TP=tp,train_FP=fp,FP_limit=cap))
                        if mode=='weighted':
                            for r in g:grid.append(dict(method=key,fold=k,sub=j,**r))
            assert (times==1).all() and np.isfinite(s).all()
            preds[key]=pred;scores[key]=s;thresholds[key]=th;params[key]=ws
        preds[name+'_fixed']=(X.mean(1)>.5)|F
    return preds,scores,thresholds,params,sub,fits,grid
def main():
    start=time.monotonic()
    preds,s,t,w,sub,fits,grid=evaluate(20261215,True)
    assert np.array_equal(preds['processed_flag_fixed'],current)
    save('fits.csv',fits);save('training_grid.csv',grid)
    sm=[dict(method=key,**metrics(p)) for key,p in [('current',current),*preds.items()]]
    save('summary.csv',sm)
    for r in sm:print(r['method'],r['FN'],r['FP'],r['target'],flush=True)
    save('people.csv',[dict(case=ids[i],fold=fold[i],sub=sub[i],truth=y[i],R18=raw[i,0],R50=raw[i,1],
        R18_processed=processed[i,0],R50_processed=processed[i,1],flag=int(flag[i]),current=int(current[i]),
        **{k:int(v[i]) for k,v in preds.items()},**{'score_'+k:v[i] for k,v in s.items()},
        **{'threshold_'+k:v[i] for k,v in t.items()},**{'w18_'+k:v[i] for k,v in w.items()}) for i in range(n)])
    changes=[];pairs=[];folds=[]
    rng=np.random.default_rng(20261215);boot=np.zeros((5000,n),np.int32)
    for k in range(1,6):
        for cls in (0,1):
            ix=np.flatnonzero((fold==k)&(y==cls))
            boot[:,ix]=rng.multinomial(len(ix),np.ones(len(ix))/len(ix),5000)
    for key,p in preds.items():
        for ref,pre in [('current',current),*(([(key.replace('_weighted','_mean_cap'),preds[key.replace('_weighted','_mean_cap')])] if key.endswith('_weighted') else []))]:
            good=(pre!=y)&(p==y);bad=(pre==y)&(p!=y)
            r=dict(method=key,ref=ref,saved=sum(good&(y==1)),lost=sum(bad&(y==1)),fixedFP=sum(good&(y==0)),newFP=sum(bad&(y==0)),p_total=old.exact(sum(good),sum(bad)))
            for cls,tag in ((1,'FN'),(0,'FP')):
                diff=(bad*1-good*1)*(y==cls)
                r['delta_'+tag]=sum(diff);r[tag+'_low'],r[tag+'_high']=np.quantile(boot@diff,[.025,.975])
            pairs.append(r)
        for i in np.flatnonzero(p!=current):changes.append(dict(method=key,case=ids[i],fold=fold[i],truth=y[i],before=int(current[i]),after=int(p[i]),fixed=int(p[i]==y[i])))
        for k in range(1,6):
            g=fold==k
            folds.append(dict(method=key,fold=k,FN=sum(g&(y==1)&~p),FP=sum(g&(y==0)&p)))
    save('changes.csv',changes);save('paired.csv',pairs);save('folds.csv',folds)
    repeat=[]
    for seed in range(20261216,20261236):
        for key,p in evaluate(seed)[0].items():repeat.append(dict(seed=seed,method=key,**metrics(p)))
        save('repeat20.csv',repeat)
        print('seed',seed,'elapsed',round(time.monotonic()-start,1),flush=True)
    print('Complete',round(time.monotonic()-start,1),flush=True)
if __name__=='__main__':main()

