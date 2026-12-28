"""One-dimensional strong-plane rank-three fold branch and full weak-mode residual.
Numerical optimization is diagnostic; exact quadratic-field witness follows."""
from cone2959_planar_weak_mode import *
import numpy as np
from scipy.optimize import minimize_scalar
from fractions import Fraction as F
C=planar();J=C[2:6,:]
det=S.factor(J.det(method='domain-ge'))
poly=S.Poly(S.fraction(det)[0],t);a,b,c=poly.all_coeffs()
af,bf,cf=[S.lambdify(r,z,'numpy') for z in (a,b,c)]
J3=C[[2,3,5],:]
v=S.Matrix([(-1)**i*S.factor(J3[:,[j for j in range(4) if j!=i]].det(method='domain-ge')) for i in range(4)])
fn=S.lambdify((r,t),C,'numpy',cse=True);vf=S.lambdify((r,t),v,'numpy',cse=True)
w2=np.array([14648519/6953463036,2357973/285047695]*3+[14648519/(2*6953463036),2357973/285047695])
w=np.sqrt(w2)
def root(r0,sign):
    aa,bb,cc=af(r0),bf(r0),cf(r0);disc=bb*bb-4*aa*cc
    if disc<0:return np.nan
    # sign labels t positive/negative branch away from fold
    return (-bb+sign*np.sqrt(disc))/(2*aa)
def evalbranch(r0,sign,details=False):
    t0=root(r0,sign)
    if not np.isfinite(t0):return np.inf
    V=vf(r0,t0).ravel();norm=np.linalg.norm(V*np.r_[1,1,np.sqrt(1+t0*t0),np.sqrt(1+t0*t0)])
    if norm==0:return np.inf
    res=w*(fn(r0,t0)@V)/norm;gain=np.linalg.norm(res)
    if details:
        return t0,gain,res, V*np.r_[1,1,np.sqrt(1+t0*t0),np.sqrt(1+t0*t0)]/norm
    return gain
rlo=10589/125793;rhi=699364/8308159
if __name__=='__main__':
    print('fold r bracket',rlo,rhi)
    for sign in (-1,1):
        grid=np.linspace(rhi+1e-10,.2,1000)
        vals=np.array([evalbranch(x,sign) for x in grid]);i=np.argmin(vals)
        rr=minimize_scalar(lambda x:evalbranch(x,sign),bounds=(grid[max(i-2,0)],grid[min(i+2,len(grid)-1)]),method='bounded',options={'xatol':1e-14})
        t0,gain,res,y=evalbranch(rr.x,sign,True)
        print('branch sign',sign,'r',rr.x,'t',t0,'normalized gain',gain,'ratio to full witness',gain/9.160774480422722e-5)
        print('residual',res,'direction block norm',np.linalg.norm(y[2:]),'amplitude block norm',np.linalg.norm(y[:2]),'strong residual max',max(abs(res[2:6])))
        print('rational r proposal',F(round(rr.x*2**22),2**22))
    # Holding exact planar direction, optimizing full 8x4 singular value near positive fold.
    from scipy.optimize import minimize
    def direct(u):
        r0,t0=u;M=fn(r0,t0)*np.r_[1,1,1/np.sqrt(1+t0*t0),1/np.sqrt(1+t0*t0)]
        return np.linalg.svd(w[:,None]*M,compute_uv=False)[-1]
    o=minimize(direct,[.09427,.3448],method='Nelder-Mead',options={'xatol':1e-13,'fatol':1e-15})
    print('planar full SVD minimum candidate',o.fun,'r,t',o.x,'ratio',o.fun/9.160774480422722e-5)
    print('diagnostic only; exact branch formula and rank-fold certificate are separate')
