"""Exact isolators of 10-point Gauss rule; exact signed-ray nuisance residualizer.
Generate decimal endpoints of 160-bit dyadic intervals (no rounded data).
"""
from cone2988_stationary_krawczyk import I,S
from fractions import Fraction as F
from decimal import Decimal,getcontext
from math import isqrt
import sympy as sp
getcontext().prec=200
x=sp.symbols('x');P=sp.Poly(sp.legendre(10,x),x);D=P.diff()
def rat(a):a=F(a);return I.rat(a.numerator,a.denominator)
def ev(p,t):
    out=I()
    for c in p.all_coeffs():out=out*t+rat(c)
    return out
def dump(i):return str(Decimal(i.a)/Decimal(S))+' '+str(Decimal(i.b)/Decimal(S))
def rootbox(a,b):
    # Rational isolators certified by exact polynomial root count. Refine dyadically.
    assert P.count_roots(a,b)==1
    lo,hi=F(a),F(b)
    def f(v):return sum(F(c)*v**k[0] for k,c in P.terms())
    assert f(lo)*f(hi)<0
    for _ in range(190):
        mid=(lo+hi)/2
        if f(lo)*f(mid)<0:hi=mid
        else:lo=mid
    return I.raw(lo.numerator*S//lo.denominator,-((-hi.numerator*S)//hi.denominator))
roots=P.intervals(eps=sp.Rational(1,10**10));assert len(roots)==10 and all(m==1 for _,m in roots)
with open('cone3021_retarded_constants.txt','w') as f:
    for (a,b),m in roots:
        t=rootbox(a,b);w=I(1)/((I(1)-t*t)*ev(D,t)*ev(D,t));assert w.a>0
        print(dump((t+1)*I.rat(1,2)),dump(w),file=f)
    for n in range(2,8):
        q=isqrt(n*S*S);print(dump(I.raw(q,q+1)),file=f)
    q=isqrt(S*S//2);print(dump(I.raw(q,q+1)),file=f)
    for j in range(2):
        W=sp.diag(*[sp.Rational(2*n**j,2+(11-n)**2+(n+1)**2) for n in range(2,8)])
        A=sp.Matrix([[1,n] for n in range(2,8)]);R=sp.eye(6)-A*(A.T*W*A).inv()*A.T*W
        assert R*A==sp.zeros(6,2) and R.T*W==W*R and R*R==R
        for v in W.diagonal():print(dump(rat(v)),file=f)
        for v in R:print(dump(rat(v)),file=f)
print('10 disjoint simple Gauss roots, positive weights, exact projector identities; constants generated')
