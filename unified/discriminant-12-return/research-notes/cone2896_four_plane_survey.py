"""Four-plane actual-frequency diagnostic vs original three planes.
Finite sample of directions, amplitudes, and local tangent derivatives.
"""
import numpy as np
from cone2875_frequency_survey import batch,frames,amps
from cone2854_inverse_map import Rs
from cone2848_oblique_transfer import oblique
from cone2843_frame_frequency import ds,noise,projector
c=1/np.sqrt(2)
R=np.array([[1.,0.,0.],[0.,c,-c],[0.,c,c]])
Q0=projector(3)
def batch4(K,p,q,w):
    M=batch(K,p,q,w)
    U=batch(K@R,p@R,q@R,w)[:,:8,:]
    return np.concatenate([M,U],axis=1)*np.sqrt(3/4)
def survey():
    K,p,q,th,ph=frames(300);h=1e-5;ch=np.linalg.norm(K[:,None,:]-K[None,:,:],axis=2)
    ch[ch<1e-12]=np.inf
    for w in (0.,.002,.03,.1,.4,.8):
        M4=batch4(K,p,q,w)
        # Compare independent scalar quadrature for the extra plane at one direction.
        E=np.array([np.outer(p[7],p[7])-np.outer(q[7],q[7]),np.outer(p[7],q[7])+np.outer(q[7],p[7])])
        z=np.array([[oblique(d,w,R.T@K[7],R.T@e@R) for e in E] for d in ds])
        assert np.max(np.abs(M4[7,24:,:]-(Q0@(z/noise[:,None]))/2))<1e-12
        Dp=(batch4(np.cos(h)*K+np.sin(h)*p,np.cos(h)*p-np.sin(h)*K,q,w)-batch4(np.cos(h)*K-np.sin(h)*p,np.cos(h)*p+np.sin(h)*K,q,w))/(2*h)
        Dq=(batch4(np.cos(h)*K+np.sin(h)*q,p,np.cos(h)*q-np.sin(h)*K,w)-batch4(np.cos(h)*K-np.sin(h)*q,p,np.cos(h)*q+np.sin(h)*K,w))/(2*h)
        for n in (3,4):
            sl=slice(0,8*n);M=M4[:,sl,:]*np.sqrt(4/n) if n==3 else M4
            DP=Dp[:,sl,:]*np.sqrt(4/n) if n==3 else Dp;DQ=Dq[:,sl,:]*np.sqrt(4/n) if n==3 else Dq
            Q=np.linalg.qr(M)[0]
            print('w',w,'planes',n,'known-direction gain sample',np.linalg.svd(M,compute_uv=False).min(),flush=True)
            for eta in (0.,.05,.25,.5):
                loc=np.inf;glob=np.inf;pair=None
                for a in amps(eta):
                    v=M@a;vn=np.linalg.norm(v,axis=1);u=v/vn[:,None]
                    J=np.stack([DP@a,DQ@a],axis=-1)
                    J-=Q@(Q.conj().transpose(0,2,1)@J)
                    sv=np.linalg.svd(np.concatenate([J.real,J.imag],axis=1),compute_uv=False)[:,-1]
                    loc=min(loc,(sv/vn).min())
                    # Explicit residual squared; near zero subtraction cancellation flagged.
                    pr=np.abs(u@Q[:,:,0].conj().T)**2+np.abs(u@Q[:,:,1].conj().T)**2
                    rr=np.sqrt(np.maximum(0.,1-pr));rr=np.divide(rr,ch,out=np.full_like(rr,np.inf),where=np.isfinite(ch))
                    if rr.min()<glob:glob=rr.min();pair=np.unravel_index(rr.argmin(),rr.shape)
                print(' eta',eta,'min local relative',loc,'sample pair residual/chord',glob,'pair',pair,flush=True)
def axes():
    for j in range(3):
        k=np.eye(3)[:,j];p=np.eye(3)[:,(j+1)%3];q=np.eye(3)[:,(j+2)%3];E=np.outer(p,p)-np.outer(q,q)
        for w in (0.,.002,.03,.1,.4,.8):
            def raw(k,E,r):return np.array([oblique(d,w,r.T@k,r.T@E@r) for d in ds])
            rawdiff=max(np.max(abs(raw(k,E,r)-raw(-k,-E,r))) for r in Rs)
            extra=Q0@((raw(k,E,R)-raw(-k,-E,R))/noise)/2
            assert rawdiff<1e-12
            print('aligned axis',j,'w',w,'three raw defect',rawdiff,'extra projected defect',np.linalg.norm(extra),flush=True)
if __name__=='__main__':axes();survey()
