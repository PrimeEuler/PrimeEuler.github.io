"""Frequency-corrected center-crossing optical chord and staggered proper clock.
Exact moments plus independent affine Jacobi manufactured controls.
"""
import sympy as S
import numpy as np
from scipy.integrate import solve_ivp,quad
from math import exp,sqrt,log
v,H=S.symbols('v H',positive=True)
beta=6*(H*H/4-v*v)/H**3
assert S.simplify(2*S.integrate(beta,(v,0,H/2))-1)==0
for j,w in [(1,3*H/16),(2,H**2/20),(3,H**3/64)]:
    assert S.simplify(2*S.integrate(beta*v**j,(v,0,H/2))-w)==0
# Exact clock normalized time moments about k, for both protocols.
v=S.symbols('v',positive=True)
f=lambda expr:S.integrate(S.Rational(3,2)*v*v*expr(v),(v,0,1))+S.integrate(S.Rational(3,2)*(2-v)**2*expr(v),(v,1,2))
tri=lambda expr:S.integrate(2*(1-v)*expr(v),(v,0,1))
for k in (S.Rational(1),S.Rational(1,2)):
    def mean(expr):return f(expr) if k==1 else f(expr)/4+3*tri(expr)/4
    assert mean(lambda x:1)==1 and mean(lambda x:x)==k
    # integrate |v-k| using positive/negative polynomial pieces; sympy Abs exact
    mad=S.simplify(mean(lambda x:S.Abs(x-k)));var=S.simplify(mean(lambda x:(x-k)**2))
    print('clock k',k,'MAD',mad,'variance',var)
print('chord normalized beta: mass 1, mean v=0, E|v|=3H/16, E v^2=H^2/20, E|v|^3=H^3/64')
# Independent ray equation controls through x=0 at target event; test source including odd, time-varying mixed.
rng=np.random.default_rng(2799);err=0
for tc in (1.064,1.08):
    for h in (.002,.02,.05):
        te=tc*exp(-h/2);L=te*np.expm1(2*h)/2
        for sign in (-1,1):
            a,b,c,d,e=rng.normal(size=5)
            def source(u):
                v=u-h/2;x=sign*sqrt(3)*v
                return a+b*v+c*x*x+sign*(d*x+e*v*x)
            def ode(l,Y):
                t=sqrt(te*te+2*te*l);u=log(t/te);nu=te/t
                return Y[1],-te*te/t**4*Y[0],Y[3],-te*te/t**4*Y[2]-Y[0]*nu*nu*source(u)
            sol=solve_ivp(ode,(0,L),[0,1,0,0],rtol=3e-14,atol=1e-18).y[:,-1]
            weight=lambda u:6*u*(h-u)/h**3*exp(2*u)
            Z=quad(weight,0,h,epsabs=1e-13)[0]
            got=-sol[2]/(te*te*sqrt(te*te+2*te*L)*h**3/6*Z)
            want=quad(lambda u:weight(u)*source(u),0,h,epsabs=1e-13)[0]/Z
            err=max(err,abs(got-want))
assert err<1e-9
print('12 centered chord direct affine Jacobi controls, max absolute discrepancy',err)
