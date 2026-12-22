"""Nonlinear roundtrip control in original isotropic metric with mapped support.
Finite linear metric and truncated coordinate map are numerical derivative
controls, not exact finite-curvature vacuum or exact normal coordinates.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from itertools import product
import sympy as S
from cone2821_proper_radial_support import proper,f,D,L,A,B,C,U,V
rng=np.random.default_rng(2823)
I2=np.eye(2)
def field(c):
    return np.array([[c[0],c[1]],[c[1],c[2]]]),np.array(c[3:5])
def disp(x,H,F):
    q=x@H@x;r=x@x
    return x*(F@x)-r*F/2+(2*x*q-r*(H@x))/6
def jac(x,H,F):
    hx=H@x; q=x@hx;r=x@x
    return I2+I2*(F@x)+np.outer(x,F)-np.outer(F,x)+(2*I2*q+4*np.outer(x,hx)-2*np.outer(hx,x)-r*H)/6
def forward(x,H,F):return x+disp(x,H,F)
def inverse(y,H,F):
    x=y.copy()
    for _ in range(6):x=y-disp(x,H,F)
    assert np.linalg.norm(forward(x,H,F)-y)<2e-11
    return x
def phi(x,H,F):return .5*x@H@x+F@x
def step(o,ang,H,F,ell,fun):
    def rhs(s,z):
        x=z[:2];th=z[2];p=phi(x,H,F)
        return [np.cos(th),np.sin(th),-2*np.dot([-np.sin(th),np.cos(th)],H@x+F)/(1-4*p*p),np.sqrt((1-2*p)/(1+2*p))]
    margin=min(.15,ell/4)
    sol=solve_ivp(rhs,[0,ell+margin],[*o,ang,0.],rtol=2e-12,atol=2e-13,dense_output=True)
    assert sol.success
    l=brentq(lambda s:fun(inverse(sol.sol(s)[:2],H,F)),ell-margin,ell+margin,xtol=6e-15)
    return sol.sol(l),l
def mirror(o,ang,H,F,h,sgn,ell):
    z,l=step(o,ang,H,F,ell,lambda x:x[0]-sgn*(x[1]**2/(4*h)-h))
    x=inverse(z[:2],H,F)
    n=np.linalg.solve(jac(x,H,F).T,[1.,-sgn*x[1]/(2*h)])
    k=np.array([np.cos(z[2]),np.sin(z[2])])
    kp=k-2*(k@n)*n/(n@n)
    return z[:2],np.arctan2(kp[1],kp[0]),z[3],l
def trace(h,d,L,c,reverse=False):
    H,F=field(c)
    s=np.array([L,2*h*d]);o=forward(s,H,F)
    k=jac(s,H,F)@[-1.,0.];ang=np.arctan2(k[1],k[0])
    p=h*(d*d-1);r=h*(d*d+1)
    P,th,t1,l1=mirror(o,ang,H,F,h,1,L-p)
    Q,th2,t2,l2=mirror(P,th,H,F,h,-1,2*r)
    out,l3=step(Q,th2,H,F,L-p,lambda x:x[0]+L)
    T=t1+t2+out[3];lapse=np.sqrt(1+2*phi(o,H,F));base=2*L+4*h
    if not reverse:return lapse*T-base
    Q2,tq,tr1,_=mirror(out[:2],out[2]+np.pi,H,F,h,-1,l3)
    P2,tp,tr2,_=mirror(Q2,tq,H,F,h,1,l2)
    back,_=step(P2,tp,H,F,l1,lambda x:x[0]-L)
    Tr=tr1+tr2+back[3]
    return lapse*(T+Tr)/2-base,np.linalg.norm(back[:2]-o),abs(Tr-T)
if __name__=='__main__':
    K=S.lambdify((f,D,L),S.Matrix([proper]).jacobian([A,B,C,U,V]),'numpy')
    worst=[0.,0.];baseerr=0.;rec=[0.,0.];count=0
    for h,d in product((.25,.5),(1.2,-1.2,1.8,-1.8,2.5,-2.5)):
        baseerr=max(baseerr,abs(trace(h,d,5.,np.zeros(5))))
        k=K(h,d,5.).reshape(-1)
        for j in range(4):
            c=rng.normal(size=5);c/=np.linalg.norm(c);want=k@c
            for i,e in enumerate((1e-6,5e-7)):
                a=trace(h,d,5.,e*c);b=trace(h,d,5.,-e*c)
                worst[i]=max(worst[i],abs((a-b)/(2*e)-want))
            rr,dist,tim=trace(h,d,5.,1e-6*c,True)
            assert abs(rr-trace(h,d,5.,1e-6*c))<1e-9
            rec[0]=max(rec[0],dist);rec[1]=max(rec[1],tim);count+=1
    print('proper roundtrip derivative controls',count,'baseline',baseerr,'errors',worst,'reverse endpoint/time errors',rec,flush=True)
    assert baseerr<1e-10 and max(worst)<2e-5 and max(rec)<1e-8
