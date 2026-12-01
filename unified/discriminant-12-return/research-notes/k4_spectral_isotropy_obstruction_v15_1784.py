import sympy as s
from fractions import Fraction as F
b,a,z,k,n=s.symbols('b a z k n',positive=True)
f=lambda d:2*d/(d*d-z*z)
X=4*f(b);Y=f(a)+3*f(b-1);Z=2*f(1)+2*f(b)
assert s.factor(X-Z)==-4*(b-1)*(b+z*z)/((b-z)*(b+z)*(z-1)*(z+1))*(-1) or s.simplify((X-Z)-4*(1-b)*(b+z*z)/((b*b-z*z)*(1-z*z)))==0
assert s.simplify((X-Z).subs(z,0)-4*(1/b-1))==0
# stable full-shell comparator F(N)=k*(N-1)^2, lambda=1
E=k*(n-1)**2-n*(n+2)/4+s.Rational(3,4)
assert s.factor(E-(n-1)*(k*(n-1)-(n+3)/4))==0
count=0
for K in [F(3,2),F(2),F(3),F(5)]:
 A=K+F(3,4);B=K-F(1,4)
 assert A>0 and B>1
 for N in range(2,101): assert K*(N-1)**2-F(N*(N+2),4)+F(3,4)>0
 for w in [F(i,8) for i in range(81)]:
  if w in [A,B,B-1,F(1)]:continue
  f0=lambda d:2*d/(d*d-w*w)
  xx=4*f0(B); zz=2*f0(1)+2*f0(B)
  assert xx-zz==4*(1-B)*(B+w*w)/((B*B-w*w)*(1-w*w))
  assert xx!=zz
  count+=1
print('PASS symbolic response difference and stable-shell energy factorization')
print('PASS 396 strict shell energy checks;',count,'exact off-pole response checks')
K=F(2); A=K+F(3,4); B=K-F(1,4)
print('kappa/lambda=2 gaps',A,1,B,B-1)
print('static dimensionless response',8/B,2/A+6/(B-1),4+4/B)
