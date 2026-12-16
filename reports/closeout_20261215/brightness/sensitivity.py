"""Secondary brightness checks, keeping the same two-stage decision rule."""
from analysis import c,D,ref,np,decide,stats,save,paired,keys,y,origdis
from collections import defaultdict
def run(near=True):
    X={'original':ref}
    for src in (['batch','near'] if near else ['batch']):
        for k in range(1,6):
            z=np.load(D/f'{src}{k}.npz')
            ix=z['ix'];assert np.array_equal(keys[ix],z['keys'])
            np.testing.assert_allclose(z['out'][:,0],ref[ix],atol=.0001,rtol=0)
            for j,n in enumerate(z['names'].tolist()[1:],1):
                if n not in X:X[n]=np.full_like(ref,np.nan)
                X[n][ix]=z['out'][:,j]
    base=decide(ref);v=base['pred']
    changes=[];arms=[];folds=[];individual=[];nearby=[]
    for name,x in X.items():
        assert np.isfinite(x).all()
        active=decide(x);locked=decide(x,True)
        score=locked['score']
        # recompute from per-image probabilities and original choices
        by=defaultdict(list)
        for r,s,orig in zip(c.measurements,x,ref):
            by[int(r['case'])].append((s,orig))
        for i,case in enumerate(c.ids):
            li=by[case]
            a0=np.mean([np.mean(r[:3]) for _,r in li]);b0=np.mean([r[3] for _,r in li])
            check=np.mean([(np.mean(row[:3])+row[3+int(c.sel[i])])/2 for row,_ in li])
            assert abs(score[i]-check)<1e-10
            assert locked['pred'][i]==(check>.5 or (abs(a0-b0)>=.8 and c.hw[i]>=c.H[i]))
        for mode,pred in [('fixed_both',locked['pred']),('fixed_dilate',(score>.5)|active['flag']),
                          ('fixed_gap',(active['score']>.5)|base['flag']),('dynamic',active['pred'])]:
            arms.append(dict(arm=name,mode=mode,**stats(pred),**paired(v,pred,c.ALL)))
            if mode=='fixed_both':
                for k in range(1,6):
                    g=c.f==k
                    folds.append(dict(arm=name,fold=k,fn=sum(g&y&~pred),fp=sum(g&~y&pred),**paired(v,pred,g)))
                for i in np.flatnonzero(pred!=v):
                    changes.append(dict(arm=name,case=c.ids[i],fold=c.f[i],truth=c.y[i],prior=base['score'][i],after=score[i],
                        fixed=int(pred[i]==y[i]),dilate=int(c.sel[i]),disagree=int(origdis[i]),margin=abs(score[i]-.5)))
            if mode=='fixed_both' or name in ('plus3','plus6'):
                print(name,mode,*[int(arms[-1][key]) for key in ('fn','fp','saved','lost','fixedFP','newFP')])
        if name in ('plus3','plus6'):
            for i in np.flatnonzero((active['pred']!=v)|(locked['pred']!=v)):
                individual.append(dict(arm=name,case=c.ids[i],fold=c.f[i],truth=c.y[i],prior=base['score'][i],after_fixed=score[i],
                    after_dynamic=active['score'][i],original_g=abs(base['r18'][i]-base['r50'][i]),new_g=abs(active['r18'][i]-active['r50'][i]),
                    original_sel=int(c.sel[i]),new_sel=int(active['sel'][i]),original_pred=int(v[i]),fixed_pred=int(locked['pred'][i]),dynamic_pred=int(active['pred'][i])))
    save('order.csv',arms);save('fixed_changes.csv',changes);save('fixed_folds.csv',folds);save('examples.csv',individual)
    initial=[a for a in changes if a['arm'] in ('plus3','plus6','minus3','minus6','gamma09','gamma11')]
    for truth in (1,0):
        for state in (1,0):
            print('truth, fixed, ids',truth,state,sorted(set(int(a['case']) for a in initial if a['truth']==truth and a['fixed']==state)))
    if near:
        for i in np.flatnonzero((v!=y)|np.any([decide(X[f'plus{j}'],True)['pred']!=v for j in range(1,9)],axis=0)):
            row=dict(case=c.ids[i],fold=c.f[i],truth=c.y[i],orig=int(v[i]),gap_flag=int(base['flag'][i]))
            for j in range(9):
                sel=X[f'plus{j}' if j else 'original'][c.ix==i]
                row['score'+str(j)]=np.mean((sel[:,:3].mean(1)+sel[:,3+int(c.sel[i])])/2)
            nearby.append(row)
        save('trajectories.csv',nearby)
if __name__=='__main__':
    import sys
    run('--first-only' not in sys.argv)
