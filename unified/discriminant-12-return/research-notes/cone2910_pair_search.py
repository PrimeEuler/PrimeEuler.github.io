"""Numerical adversarial search over real-polarized pairs, deliberately non-certifying."""
import numpy as np
from scipy.optimize import least_squares
from cone2899_static_quartic import static_reduced,u,v,s
M=static_reduced()
Mfun=s.lambdify((u,v),M,'numpy',cse=True)
def kE(w,ab):
    u,v=w;D=1+u*u+v*v
    k=np.array([1-u*u-v*v,2*u,2*v])/D
    p=np.array([-2*u,1-u*u+v*v,-2*u*v])/D
    q=np.array([-2*v,-2*u*v,1+u*u-v*v])/D
    E=(ab[0]*(np.outer(p,p)-np.outer(q,q))+ab[1]*(np.outer(p,q)+np.outer(q,p)))*D**2/4
    return k,E
def f(params):
    m=params[:2];angle,logr,pol=params[2:]
    h=np.exp(logr)*np.array([np.cos(angle),np.sin(angle)])
    w,z=m+h,m-h;ab=np.array([np.cos(pol),np.sin(pol)])
    k,E=kE(w,ab);l,F=kE(z,ab)
    den=max(np.linalg.norm(E),np.linalg.norm(F))*np.linalg.norm(k-l)+np.linalg.norm(E-F)
    return (Mfun(*w)-Mfun(*z))[[0,2,3,4,5,6]]@ab/den
rng=np.random.default_rng(2910)
for R,N in [(2,60),(8,100),(32,100)]:
    bounds=([-R,-R,-np.inf,-5,-np.inf],[R,R,np.inf,np.log(R),np.inf])
    best=(np.inf,None,None); successes=0
    for i in range(N):
        x=np.r_[rng.uniform(-R,R,2),rng.uniform(-np.pi,np.pi),rng.uniform(-4,np.log(R)),rng.uniform(-np.pi,np.pi)]
        # Direct candidate residual norm; all local solves capped, no proof from convergence.
        fit=least_squares(f,x,bounds=bounds,max_nfev=220,ftol=1e-9,xtol=1e-9,gtol=1e-9)
        r=np.linalg.norm(f(fit.x))
        if fit.success:successes+=1
        if r<best[0]:best=(r,fit.x,fit.status)
    r,par,status=best; m=par[:2];h=np.exp(par[3])*np.array([np.cos(par[2]),np.sin(par[2])])
    print('R',R,'starts',N,'converged',successes,'best dimensionless unweighted ratio',r,'status',status)
    print('  directions in chart',m+h,m-h,'scaled polarization',np.cos(par[4]),np.sin(par[4]))
    if r<1e-8:print('  CANDIDATE COLLISION: not certified')
print('finite search only; near-pole and small-separation conditioning need independent exact argument')
