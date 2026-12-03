import sympy as s
from fractions import Fraction as Q
n,k,rho,r,p,x,a,b=s.symbols('n k rho r p x a b',positive=True)
chi=s.symbols('chi',real=True)
D=(n+k)/2; X=(n-k)/2
checks=[1/n/k-1/(n*k),1/k-1/n-2*X/(n*k),D**2-X**2-n*k]
Y2=a*a+2*a*b*x+(b*b-1)*x*x
checks += [Y2+x*x-(a+b*x)**2,Y2.subs(b,1)-a*a-2*a*x,Y2.subs(b,0)-a*a+x*x]
F=1-p/r
for g in [s.Rational(1,2),s.Integer(1),s.Integer(2)]:
 A=F**g; E=F**((g-1)/2)
 checks += [s.diff(s.log(E),r)-s.diff(s.log(A/F),r)/2]
# fixed k transport: n changes, product not constant
checks += [s.diff(n*k,n)-k, s.diff(s.log(s.sqrt(2*p*(2*r-2*p))),r)-1/(2*(r-p))]
for c in checks: assert s.simplify(c)==0,c
count=0
for i in range(1,65):
 for j in range(1,65):
  assert Q(1,j)-Q(1,i)==Q(i-j,i*j)
  count+=1
print('symbolic',len(checks),'rational pairs',count)
for g in [.5,1,2]:
 print('lapse exponent',g,'energy at r/p=2,8',*[ (1-1/z)**((g-1)/2) for z in [2,8]])
