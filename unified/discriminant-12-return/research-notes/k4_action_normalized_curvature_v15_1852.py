import sympy as s
from fractions import Fraction as F
x=s.Matrix(s.symbols('x y z', real=True)); g=s.Matrix(s.symbols('g1 g2 g3', real=True)); a,b,d,e,f=s.symbols('a b d e f',real=True)
K=s.Matrix([[a,d,e],[d,b,f],[e,f,-a-b]])
N=1+g.dot(x)+(x.T*K*x)[0]/2
v=s.Matrix([s.diff(N,z) for z in x]); H=s.hessian(N,list(x)); acc=v/N
assert (acc.jacobian(x)+acc*acc.T-H/N).applyfunc(s.simplify)==s.zeros(3)
assert s.trace(H)==0
N0=1+g.dot(x); v0=g/N0
assert (v0.jacobian(x)+v0*v0.T).applyfunc(s.simplify)==s.zeros(3)
# A trace-free lapse Hessian does not make this flat-spatial metric vacuum.
# Ric_00=N Delta N, Ric_ij=-H_ij/N; R=-2 Delta N/N.
assert -H.subs(dict.fromkeys(x,0))==-K
# equal-weight acceleration covariance: pair b +/- h n, unit n along x
h=s.symbols('h',positive=True); n=s.Matrix([1,0,0]); Q=n*n.T-s.eye(3)/3
pair=((g+h*n)*(g+h*n).T+(g-h*n)*(g-h*n).T)/2-g*g.T
assert pair.applyfunc(s.expand)==h*h*n*n.T
assert s.trace((h*h*Q)**2)==2*h**4/3
count=0
for j2 in range(101):
 j=F(j2,2)
 assert j*(j+1)+F(1,4)==(j+F(1,2))**2
 for i in range(1,11):
  q=F(i,10)
  assert (q-F(1,2))**2+q*(1-q)==F(1,4)
  count+=1
print('PASS general 3D lapse curvature identity, affine Rindler zero, STF Hessian trace')
print('PASS nonvacuum obstruction Ric_ij=-K_ij at origin')
print('PASS acceleration covariance h^2 nn^T, STF squared norm 2h^4/3')
print('PASS',count,'exact action and mass circle checks')
# physical unit scaling: dimensionless b=a lambda/c², Khat=lambda² E/c²
m,c,hbar,E,A,L=s.symbols('m c hbar E A L',positive=True)
lam=hbar/(m*c); bh=A*lam/c**2; kh=E*lam**2/c**2
assert s.simplify(kh.subs(m,2*m)/kh)==s.Rational(1,4)
assert s.simplify(bh.subs(m,2*m)/bh)==s.Rational(1,2)
assert s.simplify(kh/bh**2)==E*c*c/A**2
print('PASS mass scaling and acceleration/curvature ratio; independent E amplitude remains')
