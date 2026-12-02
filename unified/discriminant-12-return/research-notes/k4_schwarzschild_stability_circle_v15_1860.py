import sympy as s
from fractions import Fraction as F
r,g,l=s.symbols('r g l',positive=True)
b=s.symbols('beta',positive=True)
f=1-2*g/r
V=f*(1+l**2/r**2)
ell2=g*r*r/(r-3*g)
V2=s.factor(s.diff(V,r,2).subs(l**2,ell2))
assert s.simplify(V2-2*g*(r-6*g)/(r**3*(r-3*g)))==0
R=g*(2+1/b**2)
assert s.simplify(f.subs(r,R)-1/(1+2*b*b))==0
assert s.simplify((1-6*g/r).subs(r,R)-(1-4*b*b)/(1+2*b*b))==0
# proper time radial/azimuthal frequency ratio
assert s.simplify(V2/2/(ell2/r**4)-(1-6*g/r))==0
# normalized complementary velocity factors
A=1+2*b; B=1-2*b
assert s.expand(A*B)==1-4*b*b
assert s.simplify((A+B)/2)==1
assert s.simplify((A-B)/2)==2*b
# energy and specific angular momentum circular orbit
E2=s.factor(V.subs(l**2,ell2))
assert s.simplify(E2.subs(r,R)-1/((1+2*b*b)*(1-b*b)))==0
J2=s.factor(ell2.subs(r,R)/g**2)
assert s.simplify(J2-(1+2*b*b)**2/(b*b*(1-b*b)))==0
assert s.simplify(s.diff(J2,b).subs(b,s.Rational(1,2)))==0
assert s.diff(J2,b,2).subs(b,s.Rational(1,2))>0
# frequency ratio equals product of complementary factors times lapse squared
assert s.simplify((1-6*g/r).subs(r,R)-A*B/(1+2*b*b))==0
for i in range(1,1000):
 q=F(i,1000); u=q*q/(1+2*q*q)
 assert 1-6*u==(1-2*q)*(1+2*q)/(1+2*q*q)
 assert (1-6*u>0)==(q<F(1,2))
print('PASS exact potential Hessian, frequency ratio, redshift, energy, angular momentum minimum')
print('PASS 999 exact rational stability/factor tests')
print('ISCO: beta=1/2, lapse squared=2/3, E squared=8/9, ell squared/g squared=12')
print('AM-GM complementary factors 1+2 beta, 1-2 beta: product zero at stability boundary; rescaling not independently selected')
