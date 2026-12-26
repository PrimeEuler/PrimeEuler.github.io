"""Vectorized empirical survey of local angular gain and sampled pair
separation at finite frequency. Not a proof of global uniqueness."""
import numpy as np
from cone2854_inverse_map import Rs,basis
from cone2843_frame_frequency import ds,noise,projector
from cone2838_ppwave_axial import gn,gw
from cone2870_retarded_inverse import dynamic
Q0=projector(3)
P=np.column_stack((.5*(ds**2-1),ds,np.zeros(len(ds))))
r=.5*(ds**2+1);a=5-P[:,0];U=np.array([-1.,0.,0.]);l=(gn+1)/2
X1=-P[:,None,:]*l[None,:,None];t1=6+r[:,None]*l[None,:]
X2=-P[:,None,:]+a[:,None,None]*l[None,:,None]*U;t2=6+r[:,None]+a[:,None]*l[None,:]
def makeE(p,q):
    return np.stack([np.einsum('ni,nj->nij',p,p)-np.einsum('ni,nj->nij',q,q),np.einsum('ni,nj->nij',p,q)+np.einsum('ni,nj->nij',q,p)],axis=1)
def batch(K,p,q,w):
    E=makeE(p,q);out=[]
    for R in Rs:
        k=K@R;F=np.einsum('ia,ncij,jb->ncab',R,E,R)
        kk=r[None,:]+k@P.T;z=k[:,2,None,None,None]
        def f(X):return -np.einsum('dli,ncij,dlj->ndlc',X,F,X,optimize=True)
        def exz(X):return np.einsum('dli,nci->ndlc',X,F[:,:,:,2],optimize=True)
        def phase(X,t):return np.exp(-1j*w*(t[None,:,:]-np.einsum('dli,ni->ndl',X,k,optimize=True)))[...,None]
        v=2*kk[:,:,None,None]*z*np.einsum('dli,ncij,dj->ndlc',X1,F,P,optimize=True)-kk[:,:,None,None]**2*exz(X1)-.5j*w*kk[:,:,None,None]**2*z*f(X1)
        raw=.5*np.einsum('l,ndlc->ndc',gw*(1-l),v*phase(X1,t1))
        sig=(1+k[:,0])[:,None,None,None]
        v=-2*sig*z*np.einsum('dli,ncij,j->ndlc',X2,F,U,optimize=True)-sig**2*exz(X2)-.5j*w*sig**2*z*f(X2)
        raw-=.5*a[None,:,None]**2*np.einsum('l,ndlc->ndc',gw*l,v*phase(X2,t2))
        out.append(np.einsum('qd,ndc->nqc',Q0,raw/noise[None,:,None])/np.sqrt(3))
    return np.concatenate(out,axis=1)
def frames(n):
    z0=1-2*(np.arange(n)+.5)/n;ph=np.arange(n)*np.pi*(3-np.sqrt(5));th=np.arccos(z0)
    th=np.r_[th,0.,np.pi,np.pi/2,np.pi/2,np.pi/2,np.pi/2];ph=np.r_[ph,0.,0.,0.,np.pi/2,np.pi,3*np.pi/2]
    K=np.column_stack((np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)))
    p=np.column_stack((np.cos(th)*np.cos(ph),np.cos(th)*np.sin(ph),-np.sin(th)))
    q=np.column_stack((-np.sin(ph),np.cos(ph),np.zeros_like(ph)))
    return K,p,q,th,ph
def amps(eta):
    aa=np.sqrt((1+np.sqrt(1-4*eta*eta))/2);bb=eta/aa
    for sign in (-1,1):
        for v in (0.,np.pi/4,np.pi/2,3*np.pi/4):
            yield np.array([[np.cos(v),-np.sin(v)],[np.sin(v),np.cos(v)]])@np.array([aa,sign*1j*bb])
if __name__=='__main__':
    K,p,q,th,ph=frames(300);chord=np.linalg.norm(K[:,None,:]-K[None,:,:],axis=2)
    chord[chord<1e-12]=np.inf
    h=1e-5;c=np.cos(h);s=np.sin(h)
    for w in (0.,.002,.01,.03,.1,.2,.4,.8,1.2):
        M=batch(K,p,q,w)
        assert np.max(np.abs(M[7]-dynamic(th[7],ph[7],w)))<1e-12
        Dp=(batch(c*K+s*p,c*p-s*K,q,w)-batch(c*K-s*p,c*p+s*K,q,w))/(2*h)
        Dq=(batch(c*K+s*q,p,c*q-s*K,w)-batch(c*K-s*q,p,c*q+s*K,w))/(2*h)
        Q=np.linalg.qr(M)[0];gain=np.linalg.svd(M,compute_uv=False).min()
        print('frequency',w,'sample known-direction gain',gain,flush=True)
        for eta in (.05,.25,.5):
            loc=glob=absmin=np.inf
            for av in amps(eta):
                y=M@av;yn=np.linalg.norm(y,axis=1)
                J=np.stack([Dp@av,Dq@av],axis=-1)
                J-=Q@(Q.conj().transpose(0,2,1)@J)
                J=np.concatenate([J.real,J.imag],axis=1)
                sv=np.linalg.svd(J,compute_uv=False)[:,-1]
                absmin=min(absmin,sv.min());loc=min(loc,(sv/yn).min())
                ynorm=y/yn[:,None]
                proj=np.abs(ynorm@Q[:,:,0].conj().T)**2+np.abs(ynorm@Q[:,:,1].conj().T)**2
                rr=np.sqrt(np.maximum(0.,1-proj))
                rat=np.divide(rr,chord,out=np.full_like(rr,np.inf),where=np.isfinite(chord))
                glob=min(glob,rat.min())
            print('  phase margin',eta,'local min abs',absmin,'local min relative',loc,'sample pair min residual/chord',glob,flush=True)
