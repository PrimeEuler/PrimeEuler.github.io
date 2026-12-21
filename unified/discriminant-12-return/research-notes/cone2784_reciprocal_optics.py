"""Past/future vertex beams on same comoving ray; common conformal beta kernel.
Numerical checks of the analytic Green normalization on time-dependent forces.
"""
import numpy as np
from scipy.integrate import solve_ivp,quad
from math import sqrt,log,exp
import sympy as S
from fractions import Fraction as F
u,h=S.symbols('u h',positive=True)
w=6*u*(h-u)/h**3
for j,expected in [(0,1),(1,h/2),(2,3*h*h/10)]:
    assert S.simplify(S.integrate(w*u**j,(u,0,h))-expected)==0
def controls():
    rng=np.random.default_rng(2784);maxerr=0;maxbg=0
    for t0 in (1.06,1.085):
        for H in (.003,.03,.08):
            for sign in (-1,1):
                L=t0*sign*np.expm1(2*sign*H)/2
                T=lambda v:sqrt(t0*t0+2*sign*t0*v)
                U=lambda v:sign*log(T(v)/t0)
                a,b,c=rng.normal(size=3)
                # Weyl-even + propagation-signed mixed, physical curvature; all independent.
                f=lambda u:(a+b*sign*u+c*u*u+sign*(.3*u+.2*sign*u*u))
                def ode(v,Y):
                    t=T(v);k=t0*t0/t**4
                    return Y[1],-k*Y[0],Y[3],-k*Y[2]-Y[0]*(t0/t)**2*f(U(v))
                sol=solve_ivp(ode,(0,L),[0,1,0,0],rtol=3e-14,atol=1e-17).y[:,-1]
                got=-sol[2]/(T(L)*t0*t0*H**3/6)
                want=quad(lambda u:6*u*(H-u)/H**3*exp(2*sign*u)*f(u),0,H,epsabs=1e-13)[0]
                maxerr=max(maxerr,abs(got-want))
                maxbg=max(maxbg,abs(sol[0]-T(L)*H))
    print('12 reciprocal beam manufactured controls: max bg error',maxbg,'max normalized error',maxerr)
    assert maxerr<1e-9 and maxbg<1e-12
    # A time-independent conformally rescaled mixed block cancels identically;
    # a linear-in-time perturbation leaves the expected u^2 moment.
    a,b,c=S.symbols('a b c')
    q=lambda sign:a+sign*b*u+sign*c*u*u
    assert S.simplify(S.integrate(w*((q(1)+q(-1))/2),(u,0,h))-a)==0
    assert S.simplify(S.integrate(w*((a+b*u)-(a-b*u))/2,(u,0,h))-b*h/2)==0
    print('exact common conformal kernel mass 1, time moment H/2, second moment 3H^2/10; static mixed cancellation PASS')
if __name__=='__main__':controls()
