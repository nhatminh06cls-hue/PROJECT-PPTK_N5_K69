from pathlib import Path
import sys,time,csv
D=Path(__file__).resolve().parent
L=D.parent/'busbra_light_20261214'
sys.path.insert(0,str(L))
from brightness import c,np,keys,C,ref
from analysis import decide,stats,paired,y
levels=[0,.025,.05,.1,-.025,-.05,-.1]
names=['control','inc025','inc05','inc10','dec025','dec05','dec10']
def rows(p):
    with p.open(encoding='utf-8-sig') as h:return list(csv.DictReader(h))
def save(n,table):
    with (D/n).open('w',encoding='utf-8-sig',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(table[0]))
        w.writeheader();w.writerows(table)
def valid(h,w):
    t=(abs(h-w)+1)//2
    def inset(n,p):
        u=(np.arange(224)+.5)*(n+2*p)/224
        return (u>=p)&(u<n+p)
    return inset(h,t if h<w else 0)[:,None]&inset(w,t if h>=w else 0)[None,:]
def run():
    sys.path.insert(0,str(C))
    from infer import torch,setup,base,forward,R18,R50,F
    dev=setup();start=time.monotonic()
    print('device',dev,flush=True)
    with np.load(C.parent.parent/'mask_inputs.npz') as z:bits=dict(zip(z['images'].tolist(),z['bits']))
    dims={r['image']:(int(r['h']),int(r['w'])) for r in rows(C.parent.parent/'input_checks.csv')}
    with torch.inference_mode():
        for k in range(1,6):
            dest=D/f'local{k}.npz'
            ix=np.flatnonzero(c.f[c.ix]==k)
            with np.load(L/f'batch{k}.npz') as z:
                assert np.array_equal(keys[ix],z['keys']) and z['names'][3]=='plus3'
                old=z['out'][:,3,:]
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
if __name__=='__main__':run()
