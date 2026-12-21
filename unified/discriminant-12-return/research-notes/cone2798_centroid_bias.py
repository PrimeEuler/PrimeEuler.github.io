"""Center-only manufactured timing-bias controls (NOT full frozen mixed field).
Show why frequency normalization and measurement time-tag can matter.
"""
import numpy as np
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss
from math import exp
import sympy as S
u,H=S.symbols('u H',positive=True)
beta=6*u*(H-u)/H**3
assert S.simplify(S.integrate(beta,(u,0,H))-1)==0
assert S.simplify(S.integrate(u*beta,(u,0,H))-H/2)==0
v=S.symbols('v',positive=True)
sf=S.Rational(3,2)*v**2
assert S.integrate(sf*(v+2-v),(v,0,1))==1
assert S.integrate(sf*2,(v,0,1))==1
# free kernel = 1/4 fixed plus 3/4 triangular extra kernel.
assert S.Rational(1,4)+S.Rational(3,4)*S.integrate(2*(1-v)*v,(v,0,1))==S.Rational(1,2)
x,w=leggauss(24);x=(x+1)/2;w=w/2
star=.07
def W(s):
    z=np.asarray(s)-star
    return np.stack((1+.1*z,0*z),axis=-1)
def B(s):
    z=np.asarray(s)-star
    return W(s)-np.expand_dims(1+.4*z,-1)*np.array([.6,.8])
def wa(s,h,normalize):
    wt=w*6*x*(1-x)*np.exp(2*h*x)
    if normalize:wt=wt/wt.sum()
    return np.sum(wt[:,None]*W(s+h*x),axis=0)
def ba(s,h,free):
    # central-only, T=t0+elapsed, L=t0 H; replaces background t=sqrt(T^2-z^2), O(H^2).
    f=np.sum((w*1.5*x*x)[:,None]*(B(s+np.log1p(h*x))+B(s+np.log1p(h*(2-x)))),axis=0)
    if not free:return f
    tri=np.sum((2*w*(1-x))[:,None]*B(s+np.log1p(h*x)),axis=0)
    return f/4+3*tri/4
def root(h,kind):
    def val(s):
        normalize=kind!='raw_free'
        free=kind not in ('freq_fixed','stagger_fixed')
        b=ba(s-h/2 if kind=='stagger_fixed' else s,h,free)
        a=wa(s,h,normalize)
        return 2*a@b-b@b
    return brentq(val,star-.01,star+.01,xtol=1e-14)
if __name__=='__main__':
    expected={'raw_free':5/6,'freq_free':-.5,'freq_fixed':-16/15,'stagger_fixed':-.5}
    for h in (1e-3,1e-4,1e-5):
        for name,ref in expected.items():
            rt=root(h,name);ratio=(rt-star)/h
            print('H',h,name,'shift/H',ratio,'expected',ref,'tagged shift',rt+h/2-star,flush=True)
            if h==1e-5:assert abs(ratio-ref)<2e-5
    print('all manufactured center-only timing controls PASS; no full-field signed displacement inferred')
