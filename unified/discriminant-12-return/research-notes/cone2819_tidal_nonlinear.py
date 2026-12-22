"""Independent nonlinear ray integration in static scalar metric.
Finite metric completion used solely as a derivative control, not claimed
vacuum beyond first order. Selected root near nominal impact.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from itertools import product
from cone2816_tidal_relay import tidal,f,g,D,L
from cone2818_focal_tidal import G
import sympy as S
from math import atan2,cos,sin,pi
rng=np.random.default_rng(2819)
# y=(x,y,theta,coordinate_time) with flat Euclidean arclength parameter
def propagate(o,theta,t,H,linear,ell):
    def rhs(s,z):
        p=z[:2];th=z[2];phi=.5*p@H@p+linear@p
        if abs(phi)>.05:raise ValueError('outside weak field')
        grad=H@p+linear
        rate=-2*np.dot(np.array([-sin(th),cos(th)]),grad)/(1-4*phi*phi)
        return [cos(th),sin(th),rate,np.sqrt((1-2*phi)/(1+2*phi))]
    margin=min(.15,ell/4)
    sol=solve_ivp(rhs,(0,ell+margin),[o[0],o[1],theta,t],dense_output=True,rtol=2e-12,atol=1e-13)
    assert sol.success
    return sol.sol,margin
def root_at(sol,margin,ell,fun):
    return sol(brentq(lambda s:fun(sol(s)[:2]),ell-margin,ell+margin,xtol=4e-15))
def mirror(o,theta,t,H,linear,h,sgn,ell):
    sol,margin=propagate(o,theta,t,H,linear,ell)
    z=root_at(sol,margin,ell,lambda p:p[0]-sgn*(p[1]**2/(4*h)-h))
    p=z[:2];normal=np.array([1.,-sgn*p[1]/(2*h)])
    u=np.array([cos(z[2]),sin(z[2])]);vv=u-2*(u@normal)*normal/(normal@normal)
    return p,atan2(vv[1],vv[0]),z[3]
def trace(ff,gg,d,ll,coeff):
    H=np.array([[coeff[0],coeff[1]],[coeff[1],coeff[2]]]);linear=np.array(coeff[3:])
    P=np.array([ff*(d*d-1),2*ff*d]);Q=-gg/ff*P
    r=np.linalg.norm(P);R=np.linalg.norm(Q);v=-P/r;jv=np.array([-v[1],v[0]])
    start=np.array([ll,P[1]])
    p,th,t=mirror(start,pi,0.,H,linear,ff,1,ll-P[0])
    sol,margin=propagate(p,th,t,H,linear,r+R)
    foc=root_at(sol,min(.15,r/4,R/4),r,lambda pos:pos@v)
    miss=foc[:2]@jv
    q,th2,t2=mirror(p,th,t,H,linear,gg,-1,r+R)
    sol,margin=propagate(q,th2,t2,H,linear,Q[0]+ll)
    out=root_at(sol,margin,Q[0]+ll,lambda pos:pos[0]+ll)
    angle=atan2(-sin(out[2]),-cos(out[2]))
    I=out[1]+ll*np.tan(angle)+2*gg*d
    delay=out[3]-(2*ll+2*(ff+gg))
    return np.array([miss,angle,I,delay])
if __name__=='__main__':
    # rational discrete exact matrices, not reused ODE calculations
    Kfun=S.lambdify((f,g,D,L),tidal(f,g).row_join(G(f,g,D,L)),'numpy')
    maxbase=0.;maxerr=0.;maxhalf=0.;count=0
    for ff,gg,d in product((.25,.5),(.25,.5),(1.2,-1.2,1.8,-1.8,2.5,-2.5)):
        base=trace(ff,gg,d,5.,np.zeros(5))
        maxbase=max(maxbase,np.max(abs(base)))
        K=Kfun(ff,gg,d,5.)
        for j in range(4):
            p=rng.normal(size=5);p/=np.linalg.norm(p)
            want=K@p
            def diff(eps):return (trace(ff,gg,d,5.,eps*p)-trace(ff,gg,d,5.,-eps*p))/(2*eps)
            a=diff(2e-6);b=diff(1e-6)
            maxerr=max(maxerr,np.max(abs(a-want)));maxhalf=max(maxhalf,np.max(abs(b-want)));count+=1
    print('controls',count,'max baseline',maxbase,'max derivative errors eps=2e-6,1e-6',maxerr,maxhalf,flush=True)
    assert maxbase<1e-10 and maxerr<2e-5 and maxhalf<2e-5
