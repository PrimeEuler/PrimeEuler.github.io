import sympy as s
from fractions import Fraction as F
from itertools import product
q,h=s.symbols('q h',positive=True)
for f,target in [(q*q,h*h),(q**3,3*q*h*h),(q**3-q*q,(3*q-1)*h*h)]:
 assert s.expand((f.subs(q,q+h)+f.subs(q,q-h))/2-f-target)==0
count=0
for Q,H in product([F(i,10) for i in range(1,31)],[F(1,8),F(1,4),F(1,2)]):
 if Q<=H:continue
 for f,target in [(lambda x:x*x,H*H),(lambda x:x**3,3*Q*H*H),(lambda x:x**3-x*x,(3*Q-1)*H*H)]:
  assert (f(Q+H)+f(Q-H))/2-f(Q)==target
  count+=1
# Angular sphere averages for diagonal real strain, by rotational diagonalization.
x,y,z=s.symbols('x y z'); a,b,c=s.symbols('a b c',real=True)
def av(p):
 out=0
 for powers,coef in s.Poly(s.expand(p),x,y,z).terms():
  if any(k%2 for k in powers):continue
  out+=coef*s.prod(s.factorial2(k-1) for k in powers)/s.factorial2(sum(powers)+1)
 return s.expand(out)
A=a*x*x+b*y*y+c*z*z; B=a*a*x*x+b*b*y*y+c*c*z*z
tr=a+b+c; tr2=a*a+b*b+c*c
assert av(A)==tr/3
assert s.expand(av(A*A)-(tr*tr+2*tr2)/15)==0
assert av(B)==tr2/3
# E/T0 quadratic coefficient from T and V=-2T0
coef=s.expand(2*tr2/3-2*av(-B+s.Rational(3,2)*A*A))
assert s.expand(coef-(s.Rational(14,15)*tr2-tr*tr/5))==0
# 1s traceless tangent radial factor r, angular mean square 2/15.
r=s.symbols('r',positive=True)
avr=lambda p:s.integrate(4*r*r*s.exp(-2*r)*p,(r,0,s.oo))
L=lambda p,l:-s.diff(p,r,2)/2+(1-1/r)*s.diff(p,r)+l*(l+1)*p/(2*r*r)
assert s.simplify(L(r,2)-(1+2/r))==0
m0=s.Rational(2,15)*avr(r*r); m1=s.Rational(2,15)*avr(r*L(r,2))
p=(r-s.Rational(3,2))/s.sqrt(3)
n0=avr(p*p); n1=avr(p*L(p,0))
assert (m0,m1,n0,n1)==(s.Rational(2,5),s.Rational(7,15),s.Rational(1,4),s.Rational(1,6))
print('PASS',count,'rational force midpoint checks; 3 symbolic force identities')
print('PASS spherical averages and general strain Hessian')
print('unit scalar tangent moments',n0,n1,'unit STF tangent moments',m0,m1)
print('Hessian ratio',m1/n1,'mean excitation ratio',(m1/m0)/(n1/n0))
