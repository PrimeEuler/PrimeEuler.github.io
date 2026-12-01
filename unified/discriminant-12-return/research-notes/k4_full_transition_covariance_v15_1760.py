import sympy as s
from itertools import product
G=s.diag(1,-1,-1,-1)
h,k=s.symbols('h k',real=True)
d=s.Matrix([0,h,k,0]); e=s.Matrix([0,1,0,0]); u=s.Matrix([1,0,0,0])
S=d*d.T
assert s.trace(G*S)==-h*h-k*k
assert (e.T*G*S*G*e)[0]==h*h
assert (S*G*S).equals((-h*h-k*k)*S)
def boost(i,r):
 B=s.eye(4); c=(r+1/r)/2; b=(r-1/r)/2
 B[0,0]=B[i,i]=c; B[0,i]=B[i,0]=b
 return B
count=0
# Rational null pairs with equal initial energy and unequal transverse components.
for r1,r2 in product([s.Rational(0),s.Rational(1,3),s.Rational(1,2),s.Rational(1)],repeat=2):
 if r1==r2:continue
 def P(r):return s.Matrix([1,2*r/(1+r*r),(1-r*r)/(1+r*r),0])
 a,b=P(r1),P(r2); m=(a+b)/2; d=(a-b)/2; S=d*d.T
 assert (a.T*G*a)[0]==(b.T*G*b)[0]==0
 assert (m.T*G*d)[0]==0 and (m.T*G*m)[0]==-s.trace(G*S)
 for i,j in product(range(1,4),repeat=2):
  B=boost(i,s.Rational(2))*boost(j,s.Rational(3,2))
  assert B.T*G*B==G
  aa,bb=B*a,B*b; dd=(aa-bb)/2; SS=dd*dd.T; ee=B*e
  assert SS==B*S*B.T
  assert s.trace(G*SS)==s.trace(G*S)
  assert (ee.T*G*SS*G*ee)[0]==d[1]**2
  count+=1
print('PASS',count,'exact rational mixed-boost covariance and transported-axis tests')
# Same pair, different spatial reference axis: quarter projection not intrinsic.
a=s.Matrix([s.Rational(5,3),1,s.Rational(4,3),0]); b=s.Matrix([s.Rational(5,3),0,s.Rational(5,3),0]); d=(a-b)/2
assert (a.T*G*a)[0]==(b.T*G*b)[0]==0
assert -(d.T*G*d)[0]==s.Rational(5,18)
assert d[1]**2==s.Rational(1,4) and d[2]**2==s.Rational(1,36)
print('PASS example: longitudinal quarter = 1/4; full invariant = 5/18; transverse variance = 1/36')
