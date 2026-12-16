"""Post hoc check around 10%, limited to previously identified 193 people."""
import local_contrast as lc
from local_contrast import *
def main():
    group=np.array([int(r['low']) and int(r['dilated']) for r in rows(D/'cases.csv')],bool)
    assert sum(group)==193
    lc.levels=[0,-.08,-.09,-.10,-.11,-.12]
    lc.names=['control','dec08','dec09','dec10','dec11','dec12']
    run_dose(group)
    people=rows(D/'cases.csv')
    baseline=np.array([int(r['control']) for r in people],bool)
    flag=np.array([int(r['gap_flag']) for r in people],bool)
    image=np.zeros((len(keys),6))
    count=0
    for k in range(1,6):
        with np.load(D/f'dose{k}.npz') as z,np.load(D/f'local{k}.npz') as first:
            ix=z['ix'];assert np.array_equal(keys[ix],z['keys']) and z['names'].tolist()==lc.names
            assert np.array_equal(ix,first['ix'][group[c.ix[first['ix']]]])
            q=z['out']
            assert np.max(abs(q[:,3]-first['out'][group[c.ix[first['ix']]],6]))<1e-4
            image[ix]=(q[:,:,:3].mean(2)+q[:,:,3])/2
            count+=len(ix)
    assert count==sum(c.n[group])
    print('images',count)
    results=[];ch=[]
    for j,n in enumerate(lc.names):
        p=c.avg(image[:,j]);pred=np.where(group,(p>.5)|flag,baseline)
        if j==0: assert np.array_equal(pred,baseline)
        if j==3: assert np.array_equal(c.ids[pred!=baseline],[201])
        results.append(dict(arm=n,**stats(pred),**paired(baseline,pred,c.ALL),case0201=p[c.ids==201][0]))
        print(n,results[-1]['fn'],results[-1]['fp'],c.ids[pred!=baseline],results[-1]['case0201'])
        for i in np.flatnonzero(pred!=baseline):
            ch.append(dict(arm=n,case=c.ids[i],truth=int(y[i]),score=p[i],fixed=int(y[i]==pred[i])))
    save('dose.csv',results);save('dose_changes.csv',ch)

def run_dose(group):
    sys.path.insert(0,str(C))
    from infer import torch,setup,base,forward,R18,R50,F
    levels,names=lc.levels,lc.names
    dev=setup();start=time.monotonic()
    print('device',dev,flush=True)
    with np.load(C.parent.parent/'mask_inputs.npz') as z:bits=dict(zip(z['images'].tolist(),z['bits']))
    dims={r['image']:(int(r['h']),int(r['w'])) for r in rows(C.parent.parent/'input_checks.csv')}
    with torch.inference_mode():
        for k in range(1,6):
            dest=D/f'dose{k}.npz'
            full=np.flatnonzero(c.f[c.ix]==k);ix=full[group[c.ix[full]]]
            with np.load(L/f'batch{k}.npz') as z:
                assert np.array_equal(keys[full],z['keys']) and z['names'][3]=='plus3'
                old=z['out'][group[c.ix[full]],3,:]
            used=np.where(c.sel[c.ix[ix]],old[:,4],old[:,3])
            prior=np.column_stack((old[:,:3],used))
            if dest.exists():
                with np.load(dest) as z:
                    assert z['names'].tolist()==names and np.array_equal(z['keys'],keys[ix])
                continue
            nets=[R18(k,j,dev) for j in range(3)];net=R50(fold=k,device=dev)
            out=np.zeros((len(ix),len(levels),4));measures=[]
            for j in range(0,len(ix),8):
                ib=ix[j:j+8];src=np.stack([base(key) for key in keys[ib]])
                g=np.minimum(src[...,0].astype(float)+3,255)
                m=src[...,2]>0
                md=np.unpackbits(np.stack([bits[key] for key in keys[ib]]),axis=-1).reshape(-1,224,224)
                mask50=np.where(c.sel[c.ix[ib],None,None],md,m)
                M=torch.as_tensor(m,device=dev).float()[:,None]
                def expand(u,r): return F.max_pool2d(u,2*r+1,1,r)
                ring=(expand(M,8)>expand(M,2))[:,0].cpu().numpy()
                # Linear taper across the first three interior layers. No change outside the mask.
                weight=((M+sum(1-expand(1-M,r) for r in [1,2,3]))*.25)[:,0].cpu().numpy()
                assert (weight[~m]==0).all() and not (ring&m).any()
                all_inputs=[]
                for kk,idx in enumerate(ib):
                    good=ring[kk]&valid(*dims[keys[idx]])
                    assert good.sum()>0
                    inside=m[kk];v=g[kk]
                    center=np.median(v[inside]);outside=np.median(v[good])
                    gap=center-outside
                    delta=(np.asarray(levels)*gap)[:,None,None]*weight[kk]
                    vv=np.rint(v[None]+delta).clip(0,255).astype(np.uint8)
                    assert (vv[:,~inside]==v[~inside]).all() and (vv[0]==v).all()
                    actual=np.median(vv[:,inside],axis=1)-outside
                    measures.append([center,outside,good.sum(),*actual])
                    all_inputs.append(vv)
                gray=torch.as_tensor(np.stack(all_inputs),device=dev)
                def enc(mask):
                    u=torch.as_tensor(mask,device=dev).byte()[:,None].expand_as(gray)
                    return torch.stack([gray,gray*u,u*255],-1).flatten(0,1)
                a=enc(m);b=enc(mask50)
                pred=torch.stack([forward(t,a) for t in nets]+[forward(net,b)],1)
                out[j:j+len(ib)]=pred.cpu().numpy().reshape(len(ib),len(levels),4)
                if j==0:assert np.max(abs(out[:len(ib),0]-prior[:len(ib)]))<1e-4
            err=np.max(abs(out[:,0]-prior))
            assert err<1e-4 and np.isfinite(out).all() and out.min()>=0 and out.max()<=1
            np.savez(dest,keys=keys[ix],ix=ix,names=names,out=out,measures=measures,err=err,levels=levels)
            print('fold',k,len(ix),'err',err,'elapsed',round(time.monotonic()-start,1),flush=True)
            del nets,net

if __name__=='__main__':main()
