import sympy as s
from functools import lru_cache
from sympy.physics.hydrogen import R_nl
A,B,r=s.symbols('A B r',nonnegative=True)
@lru_cache(None)
def J(h,p,q,n,m):
    a=s.Rational(2,n); b=s.Rational(2,m); beta=(a+b)/2
    # coefficient of t^p u^q in h! (1-t)^h (1-u)^h / [beta+(a-beta)t+(b-beta)u-beta*t*u]^(h+1)
    # evaluate equivalent finite Laguerre series by exact gamma moments
    return s.simplify(sum((-1)**(i+j)*s.binomial(p,i)*s.binomial(q,j)*a**i*b**j*s.factorial(h+i+j)/(s.factorial(i)*s.factorial(j)*beta**(h+i+j+1)) for i in range(p+1) for j in range(q+1)))
def elem(n,p,m,q,poly):
    return s.simplify(s.Rational(4,n*n*m*m)*sum(c*J(i,p,q,n,m)*J(j,n-1-p,m-1-q,n,m) for (i,j),c in s.Poly(poly,A,B).terms()))
def mixed(n,v,m,w,poly):
    return s.simplify(sum(x*y*elem(n,p,m,q,poly) for p,x in enumerate(v) for q,y in enumerate(w)))
R=A+B; z=A-B; H2=A*A-4*A*B+B*B
for n in range(1,6):
 for m in range(1,6):
  for p in range(n):
   for q in range(m):
    assert elem(n,p,m,q,R)==int(n==m and p==q)
print('PASS 225 exact physical overlap tests')
v1=[1]; v2=[1/s.sqrt(2),-1/s.sqrt(2)]; v3=[1/s.sqrt(6),-2/s.sqrt(6),1/s.sqrt(6)]
for n,l,v,m,L,w,op,ang,power in [(1,0,v1,2,1,v2,R*z,1/s.sqrt(3),1),(1,0,v1,3,2,v3,R*H2,1/s.sqrt(5),2),(2,1,v2,3,2,v3,R*z,2/s.sqrt(15),1)]:
    x=mixed(n,v,m,w,op); direct=s.simplify(ang*s.integrate(R_nl(n,l,r)*R_nl(m,L,r)*r**(power+2),(r,0,s.oo)))
    assert s.simplify(x-direct)==0
    print('transition',n,l,m,L,'matrix',x,'decimal',s.N(x,12))
# verify generating kernel coefficients independently on sample
u,v=s.symbols('u v'); n,m=2,3; a=s.Rational(2,n);b=s.Rational(2,m);beta=(a+b)/2
for h in range(4):
 f=s.factorial(h)*(1-u)**h*(1-v)**h/(beta+(a-beta)*u+(b-beta)*v-beta*u*v)**(h+1)
 for p in range(2):
  for q in range(3):
   x=s.diff(f,u,p,v,q).subs({u:0,v:0})/s.factorial(p)/s.factorial(q)
   assert s.simplify(x-J(h,p,q,n,m))==0
print('PASS 24 generating kernel checks')
