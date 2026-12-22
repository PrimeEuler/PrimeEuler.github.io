"""Frequency-adapted quotient with shared detector polynomial first jets.
Symbolic Taylor degree and low-frequency rank loss; weighted SVD controls.
"""
import numpy as np
import sympy as s
from math import factorial
from cone2840_axial_tilt_null import integral
from cone2838_ppwave_axial import geom,Eplus,Ecross,gn,gw
D,h,L,l=s.symbols('D h L l',real=True)
p=h*(D*D-1);r=h*(D*D+1);a=L-p;P=s.Matrix([p,2*h*D]);U=s.Matrix([-1,0]);T=L+2*h
def tcoef(k,E):
    # coefficient of (-i omega)^k / k! ; no division by r after weighting
    X=-l*P;f=-(X.T*E*X)[0];g=-2*(P.T*E*P)[0]*l # r*grad
    t=T+l*r
    first=r*(1-l)*g*t**k
    if k:first+=r*r*(1-l)*k*f*t**(k-1)/2
    X=-P+a*l*U;f=-(X.T*E*X)[0];g=-2*(X.T*E*U)[0];t=T+r+a*l
    second=-a*a*l*g*t**k
    if k:second-=a*a*l*k*f*t**(k-1)/2
    return s.Poly(s.integrate(s.expand(first+second),(l,0,1)),D)
def coeffnum(d,k,E):
    S,P,U,V,a,r=geom(d);out=0.
    for O,n,ll,off,weight in ((np.zeros(2),V,r,a+r,lambda x:r-x),(-P,U,a,a+2*r,lambda x:-x)):
        ss=ll*(gn+1)/2;t=off+ss;X=O+ss[:,None]*n
        f=-np.einsum('ij,jk,ik->i',X,E,X);g=-2*X@E@n
        v=g*t**k
        if k:v+=k/2*f*t**(k-1)
        out+=ll/2*(gw@(weight(ss)*v))
    return out
ds=np.r_[np.sqrt(np.arange(2.,8.)),-np.sqrt(np.arange(2.,8.))]
Es=(Eplus,Ecross)
noise=np.array([np.sqrt(2+(geom(d)[4]/.5)**2+(geom(d)[5]/.5)**2) for d in ds])
def projector(deg):
    # W = diag(1/noise); retain orthogonal complement to whitened nuisance.
    if deg<0:return np.eye(len(ds))
    N=np.column_stack([ds**p/noise for p in range(deg+1)])
    Q=np.linalg.qr(N,mode='complete')[0]
    return Q[:,deg+1:].T
def mat(om):
    return np.array([[integral(d,om,E) for E in Es] for d in ds])
def stable_proj(om,deg,polys,Pj):
    if om>=.02:return Pj@(mat(om)/noise[:,None])
    ans=np.zeros((Pj.shape[0],2),complex)
    for k in range(14):
        for j,E in enumerate(Es):
            if k<len(polys) and polys[k][j].degree()<=deg:continue
            val=np.array([coeffnum(d,k,E) for d in ds])
            ans[:,j]+=(-1j*om)**k/factorial(k)*(Pj@(val/noise))
    return ans
if __name__=='__main__':
    poly=[]
    for k in range(4):
        pp=[tcoef(k,s.Matrix(E.astype(int))) for E in Es];poly.append(pp)
        print('Taylor k',k,'degrees',*[z.degree() for z in pp],'top coefficients',*[s.factor(z.LC()) for z in pp],flush=True)
        for d in (np.sqrt(2),-2.,np.sqrt(7)):
            for j,E in enumerate(Es):
                val=float(pp[j].as_expr().subs({D:d,L:5,h:.5}))
                ref=coeffnum(d,k,E)
                assert abs(val-ref)<1e-8*max(1.,abs(ref))
    for deg in (-1,3,4,5,6,7):
        Pj=projector(deg)
        lead=[next(k for k,z in enumerate(poly) if z[j].degree()>deg) for j in (0,1)]
        print('nuisance max degree',deg,'symbolic leading omega orders A/B',lead)
        for om in (0.,1e-5,1e-4,.001,.002,.02,.1,.4):
            C=stable_proj(om,deg,poly,Pj);norm=np.linalg.norm(C,axis=0)
            if om==0.:
                for j,k in enumerate(lead):
                    if k:assert norm[j]<1e-13
            if om>=.02:
                assert np.linalg.norm(C.conj().T@C-np.diag(norm**2))<1e-9
            print('omega',om,'whitened A/B gains',norm,'noise inverse',np.divide(1,norm,out=np.full(2,np.inf),where=norm>0),flush=True)
        # stable vs direct midband
        a0=stable_proj(.01,deg,poly,Pj);b0=Pj@(mat(.01)/noise[:,None])
        assert np.max(abs(a0-b0))<1e-10
    # independent shared nuisance injections; solve frequency-adapted A,B
    rng=np.random.default_rng(2843)
    for om in (0.,.002,.02,.1,.4):
        Pj=projector(3);C=Pj@(mat(om)/noise[:,None])
        amp=np.array([.37+.5j,-.22+1j]);N=np.column_stack([ds**p for p in range(4)])
        err=N@(rng.normal(size=4)+1j*rng.normal(size=4))*10
        y=Pj@((mat(om)@amp+err)/noise)
        est=np.linalg.lstsq(C,y,rcond=None)[0]
        print('frequency-adaptive recovery omega',om,'error',np.max(abs(est-amp)))
        assert np.max(abs(est-amp))<1e-10
