import sympy as S
from fractions import Fraction as F
q,h,s,t=S.symbols('q h s t', positive=True)
E=lambda q:q*q-2*q
assert S.expand((E(q+h)+E(q-h))/2-E(q))==h*h
assert S.expand(E(q+h)-E(q-h)-4*h*(q-1))==0
assert S.simplify((E(1+h)-E(1-h)))==0
Es=E(1/s)
assert S.simplify(-S.diff(Es,s)-2*(1-s)/s**3)==0
assert S.diff(Es,s,2).subs(s,1)==2
# Scaled 1s: physical radial measure, Bohr radius and Hartree units.
r=S.symbols('r',positive=True)
psi=2*s**(-S.Rational(3,2))*S.exp(-r/s)
assert S.integrate(psi**2*r*r,(r,0,S.oo))==1
T=S.integrate(S.diff(psi,r)**2*r*r/2,(r,0,S.oo))
V=-S.integrate(psi**2*r,(r,0,S.oo))
assert S.simplify(T-1/(2*s*s))==0 and S.simplify(V+1/s)==0
p=S.diff(psi,s).subs(s,1)
assert S.integrate(p*p*r*r,(r,0,S.oo))==S.Rational(3,4)
H=lambda f:-S.diff(f,r,2)/2-S.diff(f,r)/r-f/r
assert S.integrate(p*(H(p)+p/2)*r*r,(r,0,S.oo))==S.Rational(1,2)
# Midpoint identity on rational reciprocal coordinates; positive endpoints.
count=0
for Q in [F(i,8) for i in range(1,33)]:
 for Hh in [F(1,8),F(1,4),F(1,2),F(1)]:
  if Q<=Hh:continue
  assert (E(Q+Hh)+E(Q-Hh))/2-E(Q)==Hh**2
  count+=1
print('PASS',count,'exact reciprocal midpoint checks')
print('PASS force, stiffness, normalized scaled 1s, kinetic/potential integrals, dilation metric 3/4 and energy moment 1/2')
print('PASS h=1/2 midpoint excess 1/4; h=1/4 excess 1/16; no step selection')
