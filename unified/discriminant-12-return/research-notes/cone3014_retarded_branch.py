"""Numerical branch continuation of full 32-output retarded compact secant.
Gauss quadrature only; no finite-frequency global claim. Analytic angular derivative at diagonal.
"""
import numpy as np
from scipy.optimize import minimize
from numpy.polynomial.legendre import leggauss
from cone2843_frame_frequency import ds,noise,projector
from cone2916_compact_secant import frame
from cone2848_oblique_transfer import oblique
from pathlib import Path
import ast,re
Q=projector(3);I=np.eye(3)
R=np.array([np.roll(I,i,axis=0) for i in range(3)]+[np.array([[1,0,0],[0,2**-.5,-2**-.5],[0,2**-.5,2**-.5]])])
p=.5*(ds**2-1);r=.5*(ds**2+1);a=5-p;P=np.column_stack((p,ds,np.zeros(len(ds))));U=np.array([-1.,0,0])
def setup(N):
    global l,weight,X1,t1,X2,t2
    gn,gw=leggauss(N);l=(gn+1)/2;weight=gw/2
    X1=-P[:,None,:]*l[None,:,None];t1=6+r[:,None]*l[None,:]
    X2=-P[:,None,:]+a[:,None,None]*l[None,:,None]*U;t2=6+r[:,None]+a[:,None]*l[None,:]
setup(24)
def M(k,p,q,w,derivative=False):
    Es=np.array([np.outer(p,p)-np.outer(q,q),np.outer(p,q)+np.outer(q,p)])
    DE=np.array([-np.outer(k,p)-np.outer(p,k),-np.outer(k,q)-np.outer(q,k)])
    F=np.einsum('rij,cik,rkl->rcjl',R,Es,R);K=np.einsum('i,rij->rj',k,R)
    T=np.einsum('rij,cik,rkl->rcjl',R,DE,R);L=np.einsum('i,rij->rj',p,R)
    # r plane, d ray, l quadrature node, c polarization
    kz=K[:,2,None,None,None];lz=L[:,2,None,None,None]
    k1=(r[None,:]+K@P.T)[:,:,None,None];d1=(L@P.T)[:,:,None,None]
    k2=(1+K[:,0])[:,None,None,None];d2=L[:,0,None,None,None]
    def fields(F,X,V):
        xp=np.einsum('dli,rcij,dj->rdlc',X,F,V,optimize=True) if V.ndim==2 else np.einsum('dli,rcij,j->rdlc',X,F,V,optimize=True)
        ez=np.einsum('dli,rci->rdlc',X,F[:,:,:,2],optimize=True)
        ff=-np.einsum('dli,rcij,dlj->rdlc',X,F,X,optimize=True)
        return xp,ez,ff
    def seg(X,t,V,kk,dk,sign):
        xp,ez,ff=fields(F,X,V)
        u=t[None,:,:]-12-np.einsum('dli,ri->rdl',X,K);phase=np.exp(-1j*w*u)[...,None]
        value=sign*2*kk*kz*xp-kk**2*ez-.5j*w*kk**2*kz*ff
        if not derivative:return phase*value
        xp1,ez1,ff1=fields(T,X,V)
        val=sign*2*((dk*kz+kk*lz)*xp+kk*kz*xp1)-2*kk*dk*ez-kk**2*ez1-.5j*w*((2*kk*dk*kz+kk**2*lz)*ff+kk**2*kz*ff1)
        du=-np.einsum('dli,ri->rdl',X,L)
        return phase*(val-1j*w*du[...,None]*value)
    rr=np.einsum('l,rdlc->rdc',weight*(1-l),seg(X1,t1,P,k1,d1,1))-a[None,:,None]**2*np.einsum('l,rdlc->rdc',weight*l,seg(X2,t2,U,k2,d2,-1))
    return (np.einsum('qd,rdc->rqc',Q,rr/noise[None,:,None])/np.sqrt(3)).reshape(32,2)
def compact(j,z,w):
    m,d,q=frame(j,z[:3]).T
    c=(1+z[3])/2;c=np.clip(c,0.,1.);alpha=np.arccos(c);s=np.sin(alpha)
    if alpha==0:return np.column_stack((M(m,d,q,w),M(m,d,q,w,True)))
    if alpha<.001:
        C0=(M(c*m+s*d,c*d-s*m,q,w)+M(c*m-s*d,c*d+s*m,q,w))/2
        # Stable secant via derivative integral; 4-point quadrature on [-alpha,alpha].
        x,b=leggauss(4)
        D=sum(bi*M(np.cos(alpha*xi)*m+np.sin(alpha*xi)*d,np.cos(alpha*xi)*d-np.sin(alpha*xi)*m,q,w,True) for xi,bi in zip(x,b))*alpha/(2*s)
        return np.column_stack((C0,D))
    A=M(c*m+s*d,c*d-s*m,q,w);B=M(c*m-s*d,c*d+s*m,q,w)
    return np.column_stack(((A+B)/2,(A-B)/(2*s)))
def sig(j,z,w):return np.linalg.svd(compact(j,z,w),compute_uv=False)[-1]
def start():
    txt=Path('cone2988_stationary_krawczyk_results.txt').read_text()
    return np.r_[np.array(ast.literal_eval(re.search(r'center integer numerators / 2\^160 (\[.*\])',txt)[1])[:3],float)/2.**160,1.]
if __name__=='__main__':
    from cone3012_root_frequency_curvature import root
    z=start();m,d,q=frame(2,z[:3]).T
    # Independent quadrature comparison with original oblique function for arbitrary axes.
    for j in (0,2):
        xyz=np.array([.27,-.18,.61]);k,p,q=frame(j,xyz).T
        for w in (0.,.01,.2):
            EE=[np.outer(p,p)-np.outer(q,q),np.outer(p,q)+np.outer(q,p)]
            target=np.vstack([Q@(np.array([[oblique(h,w,r0.T@k,r0.T@E@r0) for E in EE] for h in ds])/noise[:,None])/np.sqrt(3) for r0 in R])*np.exp(12j*w)
            assert np.max(np.abs(target-M(k,p,q,w)))<1e-11
            h=1e-5;der=(M(np.cos(h)*k+np.sin(h)*p,np.cos(h)*p-np.sin(h)*k,q,w)-M(np.cos(h)*k-np.sin(h)*p,np.cos(h)*p+np.sin(h)*k,q,w))/(2*h)
            assert np.max(np.abs(der-M(k,p,q,w,True)))<1e-7
    S0=sig(2,z,0.);print('static sigma',S0,'singulars',np.linalg.svd(compact(2,z,0.),compute_uv=False),flush=True)
    assert abs(S0-9.160774480423576e-5)<1e-13
    # Compare numerical continuation to exact jet, first use tangent-only Powell then full bounded simplex.
    pred=np.array([151.88875732828112,441.22308635814886,-3495.304518029267]);C=0.0038477872149965484;cur=z.copy()
    for w in (1e-5,3e-5,1e-4,3e-4,1e-3,2e-3,3e-3,5e-3,1e-2,2e-2,5e-2):
        x0=z.copy();x0[:3]+=pred*w*w
        if w>=.002:x0=cur.copy()
        def fun(x):return sig(2,np.r_[x,1.],w)**2
        t=minimize(fun,x0[:3],method='Nelder-Mead',bounds=[(-1,1)]*3,options={'maxiter':700,'xatol':1e-11,'fatol':1e-22})
        face=np.r_[t.x,1.];val=fun(t.x);normal=(val-sig(2,np.r_[t.x,1-1e-5],w)**2)/1e-5
        u=minimize(lambda y:sig(2,y,w)**2,face,method='Nelder-Mead',bounds=[(-1,1)]*4,options={'maxiter':600,'xatol':1e-10,'fatol':1e-21})
        cur=u.x if u.fun<val else face
        gain=sig(2,cur,w);shift=(face[:3]-z[:3])/w**2
        print('omega',w,'face sigma',np.sqrt(val),'full local sigma',gain,'q',*cur,'face normal lambda_t',normal,'curvature quotient',(val-S0**2)/w**2,'shift coeff',*shift,'face convergence',t.success,'full',u.success,flush=True)
    # Independent quadrature order convergence at final local candidate.
    ref=sig(2,cur,.05);setup(48);err=abs(sig(2,cur,.05)-ref);assert err<1e-10
    print('24 vs 48 Gauss nodes final gain discrepancy',err,flush=True)
