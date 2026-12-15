from pathlib import Path
import sys,time
D=Path(__file__).resolve().parent
C=D.parent/'pptk_mask_average/dilate2_all/selective/contours'
P=C/'score_variation/disagreement'
sys.path.insert(0,str(P))
from audit import c,np
names=['original','minus6','minus3','plus3','plus6','gamma09','gamma11']
keys=np.array([r['image'] for r in c.measurements])
feat=['mean','median','sd','iqr','skew','entropy','outer_median','contrast','contrast_abs','full_median']
def features(x):
    g=x[:,:,0];m=x[:,:,2]>0
    inside=g[m].astype(float);outside=g[~m]
    mu=inside.mean();sd=inside.std()
    q,r,s=np.quantile(inside,[.25,.5,.75])
    p=np.bincount(inside.astype(int))/len(inside);p=p[p>0]
    outer=np.median(outside)
    return [mu,r,sd,s-q,np.mean(((inside-mu)/max(sd,1e-9))**3),-sum(p*np.log2(p)),outer,r-outer,abs(r-outer),np.median(g)]
ref=np.column_stack([c.members.T,c.clean50,c.changed50])
def run():
    sys.path.insert(0,str(C))
    from infer import torch,setup,base,forward,R18,R50
    dev=setup()
    print('device',dev,torch.__version__,flush=True)
    start=time.monotonic()
    with np.load(C.parent.parent/'mask_inputs.npz') as prior:
        bits=dict(zip(prior['images'].tolist(),prior['bits']))
    assert set(bits)==set(keys) and len(keys)==1875
    with torch.inference_mode():
        for k in range(1,6):
            path=D/f'batch{k}.npz'
            idx=np.flatnonzero(c.f[c.ix]==k)
            if path.exists():
                with np.load(path) as z:assert np.array_equal(z['keys'],keys[idx]) and z['names'].tolist()==names
                continue
            nets=[R18(k,j,dev) for j in range(3)]
            net=R50(fold=k,device=dev)
            out=np.zeros((len(idx),len(names),5));fs=[]
            for j in range(0,len(idx),8):
                take=idx[j:j+8];src=np.stack([base(key) for key in keys[take]])
                fs.extend(features(x) for x in src)
                dil=np.unpackbits(np.stack([bits[key] for key in keys[take]]),axis=-1).reshape(-1,224,224)
                img=torch.as_tensor(src,device=dev);v=img[...,0].float()
                m=img[...,2]//255
                md=torch.as_tensor(dil,device=dev)
                assert torch.equal(m*v,img[...,1]) and torch.all(md>=m)
                g=torch.stack([v+i for i in (0,-6,-3,3,6)]+[255*(v/255).pow(w) for w in (.9,1.1)],1).round().clamp(0,255).byte()
                def enc(u):
                    u=u[:,None].expand_as(g)
                    return torch.stack([g,g*u,u*255],-1).flatten(0,1)
                a=enc(m);b=enc(md)
                assert torch.equal(a[::7],img)
                pred=torch.stack([forward(t,a) for t in nets]+[forward(net,a),forward(net,b)],1)
                out[j:j+len(take)]=pred.cpu().numpy().reshape(len(take),len(names),5)
                if j==0:assert np.max(abs(out[:len(take),0]-ref[take]))<1e-4
            err=np.max(abs(out[:,0]-ref[idx]))
            assert err<1e-4 and np.isfinite(out).all() and out.min()>=0 and out.max()<=1
            np.savez(path,ix=idx,keys=keys[idx],names=names,out=out,features=fs,columns=feat)
            print(k,len(idx),'max err',err,'elapsed',round(time.monotonic()-start,1),flush=True)
            del nets,net
if __name__=='__main__':run()
