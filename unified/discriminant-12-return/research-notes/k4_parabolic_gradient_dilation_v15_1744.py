import sympy as s
x,r,u,v,e=s.symbols('x r u v eta', real=True)
for p in range(13):
 f=s.laguerre(p,x)
 rhs=((p+1)*s.laguerre(p+1,x)-(p*s.laguerre(p-1,x) if p else 0))/2
 assert s.expand(x*s.diff(f,x)+(1-x)*f/2-rhs)==0
print('PASS 13 Laguerre dilation generator identities')
# kernel derivative at zero rapidity, coefficients obtained exactly
for p in range(8):
 for q in range(8):
  # -(u-v)/(1-uv)^2
  c=-(q+1) if p==q+1 else (p+1 if q==p+1 else 0)
  expr=sum((k+1)*(-u+v)*(u*v)**k for k in range(9))
  assert s.expand(expr).coeff(u,p).coeff(v,q)==c
print('PASS 64 infinitesimal kernel coefficients')
# physical radial functions R, with measure r^2 dr; atomic units
count=0
for l in range(3):
 for n in range(l+1,5):
  for m in range(l+1,5):
   def R(n):
    z=2*r/n
    return s.sqrt((s.Rational(2,n))**3*s.factorial(n-l-1)/(2*n*s.factorial(n+l)))*z**l*s.exp(-z/2)*s.assoc_laguerre(n-l-1,2*l+1,z)
   f,g=R(n),R(m)
   def integ(h):
    # integrate positive half-line via explicit polynomial moments
    beta=s.Rational(1,n)+s.Rational(1,m)
    poly=s.Poly(s.expand(s.simplify(h*s.exp(beta*r))),r)
    return s.simplify(sum(c*s.factorial(k[0])/beta**(k[0]+1) for k,c in poly.terms()))
   D=integ(r*r*g*(r*s.diff(f,r)+s.Rational(3,2)*f))
   R2=integ(r**4*g*f)
   gap=-s.Rational(1,2*m*m)+s.Rational(1,2*n*n)
   assert s.simplify(D+gap*R2/2)==0,(n,m,l,D,R2)
   count+=1
print('PASS',count,'physical radial dilation commutator matrix elements')
# D on 1s: norm^2=3/4; bound s projection via closed Laguerre integral
from fractions import Fraction as F
S=F(0); M=128
for n in range(2,M+1):
 w=F(64*n**5,(n*n-1)**2*(n+1)**4)*F(n-1,n+1)**(2*n-2)
 S+=w
 if n<=4:
  f=2*s.exp(-r); g=2/s.Integer(n)**s.Rational(5,2)*s.exp(-r/n)*s.assoc_laguerre(n-1,1,2*r/n)
  m=1
  D=integ(r*r*g*(r*s.diff(f,r)+s.Rational(3,2)*f))
  assert s.simplify(D**2-s.Rational(w.numerator,w.denominator))==0
# w_n <= (1024/9)n^-3, tail <=512/(9 M^2)
tail=F(512,9*M*M); deficit=F(3,4)-S-tail
assert deficit>0
print('PASS exact bound dilation partial norm',float(S),'cutoff',M,'rigorous missing norm lower bound',float(deficit),'fraction',float(deficit/F(3,4)))
