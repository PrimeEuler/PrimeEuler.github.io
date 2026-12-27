"""Adversarial continuous numerical probe of four-plane STATIC column intersections.
Not a proof of injectivity. All real/complex amplitude pairs allowed by subspace test.
"""
import numpy as np
from scipy.optimize import minimize
from cone2854_inverse_map import high,weights
from cone2875_frequency_survey import frames
from cone2896_four_plane_survey import R
def design(th,ph):
    k=np.array([np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)])
    p=np.array([np.cos(th)*np.cos(ph),np.cos(th)*np.sin(ph),-np.sin(th)])
    q=np.array([-np.sin(ph),np.cos(ph),0.])
    E=np.array([np.outer(p,p)-np.outer(q,q),np.outer(p,q)+np.outer(q,p)])
    M=[]
    for F in (np.eye(3),np.roll(np.eye(3),1,axis=0),np.roll(np.eye(3),2,axis=0),R):
        M.append(np.array([high(F.T@k,F.T@e@F) for e in E]).T)
    D=np.concatenate(M,axis=0)*np.tile(weights[:2],4)[:,None]*np.sqrt(3/4)
    return k,D
def ratio(v,details=False):
    k,M=design(*v[:2]);l,N=design(*v[2:]);d=np.linalg.norm(k-l)
    if d<1e-7:return 1e3 if not details else (1e3,d,None,None)
    Q,A=np.linalg.qr(M);P,B=np.linalg.qr(N)
    U,s,V=np.linalg.svd(Q-P@(P.T@Q),full_matrices=False)
    val=s[-1]/d
    if details:
        a=np.linalg.solve(A,V[-1]);b=np.linalg.lstsq(N,M@a,rcond=None)[0]
        return val,d,a,b
    return val
if __name__=='__main__':
    K,p,q,th,ph=frames(300);X=np.column_stack([th,ph])
    Q=np.array([np.linalg.qr(design(*x)[1])[0] for x in X])
    ch=np.linalg.norm(K[:,None,:]-K[None,:,:],axis=2);ch[ch<1e-12]=np.inf
    # residual Gram=I-Qk^T Ql Ql^T Qk, minimum eigenvalue=sine^2 smallest principal angle.
    cross=np.einsum('nia,mib->nmab',Q,Q);v=np.linalg.svd(cross,compute_uv=False)[...,0]
    r=np.divide(np.sqrt(np.maximum(0.,1-v*v)),ch,out=np.full_like(ch,np.inf),where=np.isfinite(ch))
    print('306-direction arbitrary polarization min pair ratio',r.min(),flush=True)
    starts=[]
    for i,j in zip(*np.unravel_index(np.argsort(r,axis=None)[:40],r.shape)):
        if i<j:starts.append(np.r_[X[i],X[j]])
    rng=np.random.default_rng(2898)
    starts+=list(np.column_stack([np.arccos(rng.uniform(-1,1,60)),rng.uniform(-np.pi,np.pi,60),
                                    np.arccos(rng.uniform(-1,1,60)),rng.uniform(-np.pi,np.pi,60)]))
    out=[]
    for seed in starts:
        fit=minimize(ratio,seed,method='Nelder-Mead',options={'maxiter':500,'xatol':1e-10,'fatol':1e-10})
        out.append((fit.fun,fit.x,fit.success,fit.nit))
    out.sort(key=lambda q:q[0])
    for v,x,ok,nit in out[:10]:
        rr,d,a,b=ratio(x,True)
        print('refined ratio',rr,'chord',d,'directions',x,'amplitudes',a,b,'success',ok,'iterations',nit,flush=True)
    print('attempted',len(out),'optimizations; not a continuum certificate')
