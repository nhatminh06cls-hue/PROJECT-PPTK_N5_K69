from pathlib import Path
from statistics import mean
import csv,math
import numpy as np
D=Path(__file__).resolve().parent;O=D.parent
def read(name):
    with (D/name).open(encoding='utf-8-sig') as f:return list(csv.DictReader(f))
p=read('people.csv');fit=read('fits.csv');grid=read('training_grid.csv')
ids=np.array([int(r['case']) for r in p]);y=np.array([int(r['truth']) for r in p]);f=np.array([int(r['fold']) for r in p]);s=np.array([int(r['sub']) for r in p])
current=np.array([int(r['current']) for r in p],bool);flag=np.array([int(r['flag']) for r in p],bool)
assert len(ids)==len(set(ids))==1064 and sum(y)==342 and sum(~current&(y==1))==43 and sum(current&(y==0))==59
with (O/'busbra_logistic_shape_20261215/people.csv').open(encoding='utf-8-sig') as h:previous={int(r['case']):r for r in csv.DictReader(h)}
for r in p:
    old=previous[int(r['case'])]
    assert r['truth']==old['truth'] and r['fold']==old['fold'] and r['current']==old['current'] and r['flag']==old['flag']
    for k in ('R18','R50','R18_processed','R50_processed'):assert r[k]==old[k]
Xmap={'raw':np.array([[float(r[k]) for k in ('R18','R50')] for r in p]),
'processed':np.array([[float(r[k]) for k in ('R18_processed','R50_processed')] for r in p]),
'processed_flag':np.array([[float(r[k]) for k in ('R18_processed','R50_processed')] for r in p])}
records=[]
grouped={}
for r in grid:grouped.setdefault((r['method'],r['fold'],r['sub']),[]).append(r)
for r in fit:
    k,j=int(r['fold']),int(r['sub']);tr=(f==k)&(s!=j);te=(f==k)&(s==j)
    key=r['method'];source=key.rsplit('_',1)[0] if key.endswith('_weighted') else key[:-9]
    X=Xmap[source];F=flag if source=='processed_flag' else np.zeros(len(ids),bool)
    assert int(r['nfit'])==sum(tr) and int(r['ntest'])==sum(te)
    a=float(r['w18']);t=float(r['threshold'])
    score=X[:,1]+a*(X[:,0]-X[:,1]);pred=(score>t)|F
    assert sum(pred[tr]&(y[tr]==0))==int(r['train_FP'])
    assert sum(pred[tr]&(y[tr]==1))==int(r['train_TP'])
    cap=math.floor((59/722)*sum(tr&(y==0))+1e-12)
    assert cap==int(r['FP_limit']) and int(r['train_FP'])<=cap
    for i in np.flatnonzero(te):
        assert bool(pred[i])==bool(int(p[i][key]))
        assert abs(score[i]-float(p[i]['score_'+key]))<1e-12
        assert t==float(p[i]['threshold_'+key])
    if key.endswith('_weighted'):
        gg=grouped[(key,r['fold'],r['sub'])]
        assert len(gg)==1001 and sum(int(g['chosen']) for g in gg)==1
        optimum=min(gg,key=lambda z:(-int(z['TP']),int(z['FP']),abs(float(z['weight18'])-.5),abs(float(z['threshold'])-.5),float(z['weight18'])))
        assert float(optimum['weight18'])==a and float(optimum['threshold'])==t
        # brute count every training candidate and verify no lower feasible threshold
        trainX=X[tr];trainF=F[tr];Y=y[tr]
        for g in gg:
            w=float(g['weight18']);cut=float(g['threshold']);z=trainX[:,1]+w*(trainX[:,0]-trainX[:,1])
            v=(z>cut)|trainF
            assert sum(v&(Y==1))==int(g['TP']) and sum(v&(Y==0))==int(g['FP'])
            lower=np.nextafter(cut,-np.inf);v=(z>lower)|trainF
            assert sum(v&(Y==0))>cap
    baseline=(X.mean(1)>.5)|F
    records.append(dict(method=key,fold=k,sub=j,cap=cap,
        current_fit_FP=sum(tr&current&(y==0)),baseline_fit_FP=sum(tr&baseline&(y==0)),
        current_feasible=int(sum(tr&current&(y==0))<=cap),
        weight=a,threshold=t,test_FN=sum(te&~pred&(y==1)),test_FP=sum(te&pred&(y==0))))
for r in read('summary.csv'):
    v=np.array([int(t[r['method']]) for t in p],bool)
    assert (sum(~v&(y==1)),sum(v&(y==0)))==(int(r['FN']),int(r['FP']))
print('Verified IDs, source scores, training/test separation, every candidate in 75 grids, optimal choices, thresholds and final decisions.')
with (D/'constraint_check.csv').open('w',encoding='utf-8-sig',newline='') as h:
    w=csv.DictWriter(h,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
for source in ('raw','processed','processed_flag'):
    rr=[r for r in records if r['method']==source+'_weighted']
    print(source,'current feasible',sum(r['current_feasible'] for r in rr),'/25','weight range',min(r['weight'] for r in rr),max(r['weight'] for r in rr),'median',np.median([r['weight'] for r in rr]))

