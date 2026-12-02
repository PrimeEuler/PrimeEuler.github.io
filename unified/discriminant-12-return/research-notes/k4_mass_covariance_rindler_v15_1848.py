import sympy as s
from fractions import Fraction as F
f,g,k,x=s.symbols('f g k x',real=True)
assert s.expand(f*(1-f)+(f-s.Rational(1,2))**2)==s.Rational(1,4)
# 1+1 metric ds²=-N(x)²dt²+dx² (c=1), R^x_txt=N*N''.
for N,target in [(1+g*x,0),(1+g*x+k*x*x/2,k)]:
    Gtt=N*s.diff(N,x); Gtx=s.diff(N,x)/N
    R=s.simplify(s.diff(Gtt,x)-Gtt*Gtx)
    assert s.simplify(R/N-target)==0
    print('lapse',N,'R^x_txt/N =',s.simplify(R/N),'orthonormal curvature at origin',s.simplify((R/N**2).subs(x,0)))
# Mass weighted covariance of the endpoints at unit separation, COM zero.
n=0
for a in range(1,41):
 for b in range(1,41):
    p=F(a,a+b); q=1-p
    assert p*q+ (p-F(1,2))**2==F(1,4)
    assert p*q+q*(-p)==0
    assert p*q*q+q*p*p==p*q
    n+=1
print('PASS',n,'exact mass partition / COM covariance tests')
# STF shape from the mass covariance at unit separation along x.
Q=s.diag(s.Rational(2,3),-s.Rational(1,3),-s.Rational(1,3))
assert s.trace(Q*Q)==s.Rational(2,3)
C=f*(1-f)*Q
assert s.expand(s.trace(C*C)-s.Rational(2,3)*f**2*(1-f)**2)==0
assert s.trace(C.subs(f,s.Rational(1,2))**2)==s.Rational(1,24)
print('PASS STF covariance contraction, equal mass 1/24')
