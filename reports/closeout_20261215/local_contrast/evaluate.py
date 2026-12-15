from local_contrast import *
def run():
    x=np.full((len(keys),len(names),4),np.nan);meta=np.full((len(keys),3+len(names)),np.nan)
    prior=np.empty((len(keys),5));errors=[]
    for k in range(1,6):
        with np.load(D/f'local{k}.npz') as z, np.load(L/f'batch{k}.npz') as earlier:
            ix=z['ix']
            assert z['names'].tolist()==names and z['levels'].tolist()==levels
            assert np.array_equal(ix,np.flatnonzero(c.f[c.ix]==k)) and np.array_equal(z['keys'],keys[ix])
            assert np.array_equal(z['keys'],earlier['keys'])
            x[ix]=z['out'];meta[ix]=z['measures'];prior[ix]=earlier['out'][:,3]
            errors.append(float(z['err']))
    assert np.isfinite(x).all() and np.isfinite(meta).all()
    assert np.array_equal(meta[:,0]-meta[:,1],meta[:,3])
    abs_gap=abs(meta[:,3:])
    ctrl=decide(prior,True)
    base=ctrl['pred'];s0=ctrl['score'];flag=ctrl['flag']
    score=np.stack([c.avg((v[:,:3].mean(1)+v[:,3])/2) for v in x.transpose(1,0,2)])
    assert np.array_equal((score[0]>.5)|flag,base)
    assert stats(base)['fn']==44 and stats(base)['fp']==59 and sum(base==y)==961
    print('ref',stats(base),'err',max(errors),'min_ring',meta[:,2].min())
    score[0]=s0
    gap=c.avg(abs_gap[:,0])
    cuts=np.array([np.median(gap[c.f!=k]) for k in range(1,6)])
    cut=cuts[c.f-1];low=gap<=cut
    print('cuts',cuts,'low',low.sum())
    choices={name:np.full(c.N,j,int) for j,name in enumerate(names)}
    for j in range(1,4):
        choices['low_'+names[j]]=np.where(low,j,0)
        choices['toward_'+names[j]]=np.where(low,j,j+3)
    image_summary=[]
    for j,n in enumerate(names):
        delta=abs_gap[:,j]-abs_gap[:,0]
        image_summary.append(dict(arm=n,median_abs_gap=np.median(abs_gap[:,j]),q1=np.quantile(abs_gap[:,j],.25),
            q3=np.quantile(abs_gap[:,j],.75),median_change=np.median(delta),increase=sum(delta>0),equal=sum(delta==0),decrease=sum(delta<0)))
    save('image_contrast.csv',image_summary)
    print(image_summary[2])
    cases=[dict(case=f'{i:04d}',fold=f,truth=int(t),contrast=g,reference=h,low=int(l),dilated=int(d),gap_flag=int(b))
        for i,f,t,g,h,l,d,b in zip(c.ids,c.f,y,gap,cut,low,c.sel,flag)]
    summary=[];changes=[];folds=[];results={}
    for arm,ch in choices.items():
        q=score[ch,np.arange(c.N)];post=(q>.5)|flag
        results[arm]=post
        r=dict(arm=arm,n_adjust=sum(ch!=0),**stats(post),**paired(base,post,c.ALL))
        r['target']=int(r['fn']<44 and r['fp']<=59)
        summary.append(r)
        print(arm,*[int(r[k]) for k in ('fn','fp','correct','saved','lost','fixedFP','newFP','target')])
        for k in range(1,6):
            g=c.f==k
            folds.append(dict(arm=arm,fold=k,n=sum(g),fn=sum(g&y&~post),fp=sum(g&~y&post),**paired(base,post,g)))
        for i,r in enumerate(cases):
            r[arm+'_score']=q[i];r[arm]=int(post[i])
            if post[i]!=base[i]:
                changes.append(dict(arm=arm,case=r['case'],fold=r['fold'],truth=r['truth'],before=s0[i],after=q[i],
                    fixed=int(y[i]==post[i]),distance=abs(q[i]-.5),contrast=gap[i],low=int(low[i]),dilated=int(c.sel[i])))
    save('summary.csv',summary);save('cases.csv',cases);save('changes.csv',changes);save('folds.csv',folds)
    for group in (names[1:4],names[4:],names[1:]):
        chg=np.any([results[k]!=base for k in group],axis=0)
        for cls in [1,0]:
            print(group[0],group[-1],'truth',cls,'fix',c.ids[chg&(y==cls)&(base!=y)],'harm',c.ids[chg&(y==cls)&(base==y)])
if __name__=='__main__':run()
