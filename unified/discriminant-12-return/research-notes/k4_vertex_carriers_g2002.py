import sympy as s
from itertools import product
n,k,h,r=s.symbols('n k h r', positive=True)
X=(n-k)/2; Y2=n*k; D=(n+k)/2; P=n*k/4; C2=D**2/Y2
checks=[n*n-2*n*X-Y2,k*k+2*k*X-Y2,D**2-X**2-Y2,4*P-Y2,C2-1-X**2/Y2,C2.subs({n:h*n,k:h*k}, simultaneous=True)-C2]
for a in checks: assert s.simplify(a)==0
rho,chi=s.symbols('rho chi', real=True, positive=True)
assert s.simplify(s.expand((D.subs({n:rho*s.exp(chi),k:rho*s.exp(-chi)})/rho-s.cosh(chi)).rewrite(s.exp)))==0
for a in [s.Rational(1,2),s.Rational(1,4)]:
 for i,j in product(range(1,33),repeat=2):
  N,K=2*a*i,2*a*j; x=(N-K)/2; d=(N+K)/2
  assert d*d-x*x==N*K
  assert d*d/(N*K)==s.Rational((i+j)**2,4*i*j)
for name,R,H in [('common',r,s.log(2)/2),('fixed_product',s.Integer(1),s.log(r)),('mixed',r,s.log(r)),('balanced',r,s.Integer(0))]:
 vals=[s.simplify(s.diff(s.log(R*s.cosh(H)),r)),s.simplify(s.diff(s.log(R**2/4),r)),s.simplify(s.diff(s.log(s.cosh(H)),r))]
 print(name,vals,'at r=2:',[v.subs(r,2).evalf(10) for v in vals])
print('7 symbolic identities; 2048 exact mesh pairs passed (2 scale copies of 1024)')
