"""After-label descriptive bound for nonnegative linear weights, never validation."""
from fit import *
def main():
    X,F=SOURCES['processed_flag']
    a=X[:,0]-X[:,1];b=X[:,1]
    ip=np.flatnonzero((y==1)&~F);ineg=np.flatnonzero((y==0)&~F)
    numerator=b[ineg][None,:]-b[ip][:,None]
    denominator=a[ip][:,None]-a[ineg][None,:]
    with np.errstate(divide='ignore',invalid='ignore'):v=(numerator/denominator).ravel()
    v=np.unique(v[np.isfinite(v)&(v>0)&(v<1)])
    endpoints=np.r_[0.,v,1.]
    weights=np.unique(np.r_[endpoints,endpoints[:-1]+np.diff(endpoints)/2])
    rank=len(ineg)-(59-sum(F&(y==0)))-1
    best=None
    for start in range(0,len(weights),512):
        w=weights[start:start+512]
        z=b+w[:,None]*a
        th=np.partition(z[:,ineg],rank,axis=1)[:,rank]
        pred=(z>th[:,None])|F
        tp=sum(F&(y==1))+np.sum(pred[:,ip],axis=1)
        fp=np.sum(pred[:,y==0],axis=1)
        loc=np.lexsort((w,abs(th-.5),abs(w-.5),fp,-tp))[0]
        candidate=(-int(tp[loc]),int(fp[loc]),abs(w[loc]-.5),abs(th[loc]-.5),float(w[loc]),float(th[loc]))
        if best is None or candidate<best:best=candidate
    result=dict(source='processed_flag',critical_weights=len(v),candidates=len(weights),w18=best[4],threshold=best[5],FN=342+best[0],FP=best[1],resubstitution_only=1)
    save('linear_bound_POSTHOC.csv',[result])
    print(result)
if __name__=='__main__':main()

