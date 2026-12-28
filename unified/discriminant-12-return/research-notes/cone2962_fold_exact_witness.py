"""Exact algebraic strong-fold witness and original-x cancellation factor."""
from cone2961_fold_branch import *
from math import isqrt
from fractions import Fraction as F
# exact weight squares
wa=S.Rational(14648519,6953463036);wb=S.Rational(2357973,285047695)
wq=[wa,wb,wa/2,wb]
# Fold isolation: discriminant of numerator (extraneous factors from denominators do not matter in collar)
disc=S.factor(b*b-4*a*c);discnum=S.Poly(disc,r)
assert discnum.count_roots(0,S.Rational(1,4))==1
print('unique positive fold root in (0,1/4) verified by exact root count',flush=True)
print('fold discriminant signs at 0.08,0.09',S.sign(disc.subs(r,S.Rational(2,25))),S.sign(disc.subs(r,S.Rational(9,100))),flush=True)
# exact numerator rank drop cubic? cofactor residuals:
res=[S.factor((C[i,:]*v)[0]) for i in (0,1,6,7)]
for i,z in zip((0,1,6,7),res):print('residual row',i,S.factor(z),flush=True)
Q=(1+r*r)*(1+t*t)-12*r
assert S.cancel(res[1]/Q+16*r**3*(r-1)**6*(r+1)**3/(1+r*r)**7)==0
print('x-odd vanishing factor Q=(1+r²)(1+t²)-12r = (1+r²)(1+t²+6 k_y)',flush=True)
# exact rational point r, t algebraic positive branch; evaluate every residual and norm in Q[t]/det_r.
r0=S.Rational(394623,4194304)
p=S.Poly(poly.as_expr().subs(r,r0),t,domain=S.QQ).monic()
its=p.intervals(eps=S.Rational(1,10**16));assert len(its)==2
lo,hi=[x[0] for x in its if x[0][0]>0][0]
print('exact r',r0,'positive t isolate',lo,hi,'float',float(lo),float(hi),flush=True)
def mod(z):
    num,den=S.fraction(S.cancel(z.subs(r,r0)))
    P=S.Poly(num,t,domain=S.QQ);D=S.Poly(den,t,domain=S.QQ)
    return (P*S.invert(D,p)).rem(p)
def bounds_linear(z):
    z=z.rem(p);assert z.degree()<=1
    aa=z.nth(0);bb=z.nth(1)
    return min(aa+bb*lo,aa+bb*hi),max(aa+bb*lo,aa+bb*hi)
V=[mod(z) for z in v]
# strong row null exact modulo minimal polynomial
for j in range(2,6):assert mod((C[j,:]*v)[0]).is_zero
R=[mod(z) for z in res]
norm=(V[0]**2+V[1]**2+S.Poly(1+t*t,t,domain=S.QQ)*(V[2]**2+V[3]**2)).rem(p)
nlo,nhi=bounds_linear(norm);assert nlo>0
N=sum((w*z*z for w,z in zip(wq,R)),S.Poly(0,t,domain=S.QQ)).rem(p)
assert bounds_linear(N)[0]>0
# direct exact inequality on algebraic root, rational Rayleigh bracket
L=S.Rational(9168,10**8);U=S.Rational(9169,10**8)
assert bounds_linear(N-L*L*norm)[0]>0
assert bounds_linear(U*U*norm-N)[0]>0
print('exact algebraic strong-fold Rayleigh interval',float(L),float(U),'strong four rows identically zero',flush=True)
# normalized residual ratio of original and roll odd from exact algebraic squared values
for i,w,z in zip((0,1,6,7),wq,R):
    a0,b0=bounds_linear((w*z*z).rem(p));aa,bb=bounds_linear(N)
    print('weighted residual energy fraction row',i,float(a0/bb),float(b0/aa),flush=True)
print('witness is an upper bound only on full compact sigma inf; no global locality asserted.')
