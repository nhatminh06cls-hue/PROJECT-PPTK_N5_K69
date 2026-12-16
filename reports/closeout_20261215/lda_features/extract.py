from pathlib import Path
import os,sys,time
os.environ['OPENBLAS_NUM_THREADS']='1'
D=Path(__file__).resolve().parent;O=D.parent
sys.path.insert(0,str(O/'busbra_logistic_shape_20261215'))
from run import c,np,choose,post
keys=np.array([r['image'] for r in c.measurements])
C=O/'pptk_mask_average/dilate2_all/selective/contours'
sys.path.insert(0,str(O/'busbra_local_20261215'))
from local_contrast import valid,rows
sys.path.insert(0,str(C))
from infer import torch,setup,base,R18,R50,F

@torch.inference_mode()
def embedding(net,img):
    x=img.float().permute(0,3,1,2)-net.mean
    if net.check18:x=x/net.sd
    x=F.max_pool2d(F.relu(net.block(x,'conv1')),3,2,1)
    for stage,count in enumerate([2,2,2,2] if net.check18 else [3,4,6,3],2):
        for j in range(count):
            lab=f'res{stage}{chr(97+j)}_branch'
            skip=net.block(x,lab+'1') if lab+'1' in net.conv else x
            z=net.block(F.relu(net.block(x,lab+'2a')),lab+'2b')
            if not net.check18:z=net.block(F.relu(z),lab+'2c')
            x=F.relu(z+skip)
    v=x.mean((2,3))
    return v,F.linear(v,*net.fc).softmax(1)[:,1]

def run():
    device=setup();print('device',device,flush=True);start=time.monotonic()
    with np.load(C.parent.parent/'mask_inputs.npz') as z:bits=dict(zip(z['images'].tolist(),z['bits']))
    dims={r['image']:(int(r['h']),int(r['w'])) for r in rows(C.parent.parent/'input_checks.csv')}
    ref=np.column_stack([c.members.T,c.clean50])
    with torch.inference_mode():
        for k in range(1,6):
            ix=np.flatnonzero(c.f[c.ix]==k)
            path=D/f'features{k}.npz'
            if path.exists():
                with np.load(path) as z:assert np.array_equal(z['keys'],keys[ix]) and z['features'].shape==(len(ix),2,3584)
                continue
            nets=[R18(k,j,device) for j in range(3)]+[R50(fold=k,device=device)]
            features=np.zeros((len(ix),2,3584),np.float32)
            probabilities=np.zeros((len(ix),2,4))
            for a in range(0,len(ix),8):
                ib=ix[a:a+8];src=np.stack([base(key) for key in keys[ib]])
                m=src[...,2]>0
                dil=np.unpackbits(np.stack([bits[key] for key in keys[ib]]),axis=-1).reshape(-1,224,224)
                m50=np.where(c.sel[c.ix[ib],None,None],dil,m)
                v=np.minimum(src[...,0].astype(float)+3,255)
                M=torch.as_tensor(m,device=device).float()[:,None]
                def dilate(x,r):return F.max_pool2d(x,2*r+1,1,r)
                ring=(dilate(M,8)>dilate(M,2))[:,0].cpu().numpy()
                wt=((M+sum(1-dilate(1-M,r) for r in [1,2,3]))*.25)[:,0].cpu().numpy()
                for i,idx in enumerate(ib):
                    if choose[c.ix[idx]]:
                        mask=ring[i]&valid(*dims[keys[idx]])
                        gap=np.median(v[i,m[i]])-np.median(v[i,mask])
                        v[i]=np.rint(v[i]-.1*gap*wt[i]).clip(0,255)
                g=np.stack([src[...,0],v.astype(np.uint8)],1)
                def encode(other):
                    u=np.stack([m,other],1).astype(np.uint8)
                    return torch.as_tensor(np.stack([g,g*u,u*255],-1),device=device).flatten(0,1)
                x18=encode(m);x50=encode(m50)
                fs=[];pr=[]
                for j,net in enumerate(nets):
                    h,p=embedding(net,x18 if j<3 else x50)
                    assert h.shape[1]==(512 if j<3 else 2048)
                    fs.append(h.cpu().numpy().reshape(len(ib),2,-1))
                    pr.append(p.cpu().numpy().reshape(len(ib),2))
                features[a:a+len(ib)]=np.concatenate(fs,2)
                probabilities[a:a+len(ib)]=np.stack(pr,2)
            err0=float(np.max(abs(probabilities[:,0]-ref[ix])))
            err1=float(np.max(abs(probabilities[:,1]-post[ix])))
            assert max(err0,err1)<1e-4 and np.isfinite(features).all() and np.isfinite(probabilities).all()
            np.savez(path,ix=ix,keys=keys[ix],features=features,probabilities=probabilities,errors=[err0,err1])
            print('fold',k,'shape',features.shape,'max diff',err0,err1,'seconds',round(time.monotonic()-start,1),flush=True)
            del nets
if __name__=='__main__':run()

