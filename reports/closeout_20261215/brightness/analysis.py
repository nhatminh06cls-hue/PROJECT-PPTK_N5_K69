from brightness import c,np,D,keys,ref,names,feat,P
from math import comb
import csv
def save(name,rows):
    with (D/name).open('w',encoding='utf-8-sig',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def exact(g,b):
    n=int(g+b)
    return min(1.,2*sum(comb(n,j) for j in range(int(min(g,b))+1))/2**n)
y=c.y.astype(bool)
origdis=(c.avg(c.members.mean(0))>.5)!=(c.avg(c.clean50)>.5)
def load():
    data=np.full((1875,7,5),np.nan);F=np.full((1875,len(feat)),np.nan)
    for k in range(1,6):
        ix=np.flatnonzero(c.f[c.ix]==k)
        with np.load(D/f'batch{k}.npz') as z:
            assert np.array_equal(z['ix'],ix) and np.array_equal(z['keys'],keys[ix])
            assert z['columns'].tolist()==feat and z['names'].tolist()==names
            data[ix]=z['out'];F[ix]=z['features']
    assert np.isfinite(data).all() and np.isfinite(F).all()
    print('original max error',np.max(abs(data[:,0]-ref)))
    assert np.max(abs(data[:,0]-ref))<1e-4
    return data,{k:c.avg(col) for k,col in zip(feat,F.T)}
def decide(x,lock=False):
    left=x[:,:3].mean(1);a,b=c.avg(left),c.avg(x[:,3])
    p=(left+x[:,3])/2
    votes=np.bincount(c.ix,weights=p>.5)
    agree=(votes==0)|(votes==c.n)
    sel=c.im&agree
    gap=(abs(a-b)>=.8)&(c.hw>=c.H)
    if lock:
        sel=c.sel
        gap=(abs(c.avg(c.members.mean(0))-c.avg(c.clean50))>=.8)&(c.hw>=c.H)
    q=np.where(sel,c.avg((left+x[:,4])/2),c.avg(p))
    return dict(score=q,pred=(q>.5)|gap,sel=sel,flag=gap,dis=(a>.5)!=(b>.5),r18=a,r50=b)
def stats(v):
    fn=sum(y&~v);fp=sum(~y&v)
    return dict(fn=fn,fp=fp,correct=sum(y==v),accuracy=np.mean(y==v),sens=1-fn/342,spec=1-fp/722)
def paired(v0,v,g):
    fixed=(v0!=y)&(v==y)&g;bad=(v0==y)&(v!=y)&g
    return dict(saved=sum(fixed&y),lost=sum(bad&y),fixedFP=sum(fixed&~y),newFP=sum(bad&~y),
        p_total=exact(sum(fixed),sum(bad)),p_fn=exact(sum(fixed&y),sum(bad&y)),p_fp=exact(sum(fixed&~y),sum(bad&~y)))
def run():
    X,F=load()
    old=decide(ref);v0=old['pred']
    assert stats(v0)['fn']==45 and stats(v0)['fp']==61
    for k in ('pred','sel','flag','dis'):assert np.array_equal(old[k],decide(X[:,0])[k])
    assert (old['sel']==c.sel).all() and old['dis'].sum()==87
    X[:,0]=ref
    m=F['median']
    cut=np.array([np.median(m[c.f!=k]) for k in range(1,6)])[c.f-1]
    print('cuts',cut[c.f.argsort()][::215],np.unique(cut))
    choices={n:np.full(c.N,j,int) for j,n in enumerate(names)}
    choices.update(dis_plus3=origdis*3,median_shift=np.where(m<cut,3,np.where(m>cut,2,0)),dark_plus3=(m<cut)*3)
    out=[];byfold=[];preds={};details=[];changes=[]
    for lock in [False,True]:
        for name,choice in choices.items():
            z=decide(X[np.arange(len(X)),choice[c.ix]],lock)
            v=z['pred']
            out.append(dict(mode='locked' if lock else 'dynamic',arm=name,changed_input=sum(choice>0),**stats(v),
                    **paired(v0,v,c.ALL),n_dilated=sum(z['sel']),changed_selection=sum(z['sel']!=c.sel),
                    rescued_gap=sum((z['score']<=.5)&z['flag'])))
            print(lock,name,*[int(out[-1][k]) for k in ('fn','fp','saved','lost','fixedFP','newFP','changed_selection')])
            if lock:continue
            preds[name]=z
            for k in range(1,6):
                sub=c.f==k
                byfold.append(dict(arm=name,fold=k,fn=sum(sub&y&~v),fp=sum(sub&~y&v),**paired(v0,v,sub)))
            for i in np.flatnonzero(v0!=v):
                changes.append(dict(arm=name,case=c.ids[i],fold=c.f[i],truth=c.y[i],before=int(v0[i]),after=int(v[i]),
                    old_score=old['score'][i],score=z['score'][i],old_flag=int(old['flag'][i]),flag=int(z['flag'][i]),
                    old_sel=int(c.sel[i]),sel=int(z['sel'][i]),median=m[i],cut=cut[i],old_dis=int(origdis[i])))
    save('summary.csv',out);save('folds.csv',byfold);save('changes.csv',changes)
    flip=np.stack([preds[n]['pred']!=v0 for n in names[1:]])
    anyflip=flip.any(0)
    print('any change: mal | benign, original wrong | right')
    for lab in (1,0):
        for err in (1,0):
            g=(y==lab)&((v0!=y)==err)
            print(lab,err,sum(g&anyflip),sum(g),c.ids[g&anyflip])
    F.update(edge=c.edge,hw=c.hw,dist=abs(old['score']-.5),gap=abs(old['r18']-old['r50']))
    for i,id in enumerate(c.ids):
        row=dict(case=id,fold=c.f[i],truth=c.y[i],median_cut=cut[i],orig_dis=int(origdis[i]),orig_dilated=int(c.sel[i]),
            orig_error=int(v0[i]!=y[i]),flips=int(flip[:,i].sum()),**{k:val[i] for k,val in F.items()})
        for n,z in preds.items():
            row[n]=int(z['pred'][i]);row[n+'_score']=z['score'][i];row[n+'_flag']=int(z['flag'][i])
        details.append(row)
    save('people.csv',details)
    save('errors.csv',[r for r in details if r['orig_error']])
    desc=[]
    for lab in (1,0):
        for k,x in F.items():
            for group in ['correct','wrong']:
                keep=(y==lab)&((v0==y)==(group=='correct'))
                for change in [0,1]:
                    g=keep&(anyflip==change)
                    if not sum(g):continue
                    q1,mid,q3=np.quantile(x[g],[.25,.5,.75])
                    desc.append(dict(label=lab,baseline=group,change=change,variable=k,n=sum(g),q1=q1,median=mid,q3=q3))
                    if group=='wrong' and k in ['median','sd','dist','contrast_abs','edge','gap']:
                        print(lab,k,change,round(mid,4))
    save('descriptive.csv',desc)
if __name__=='__main__':run()
