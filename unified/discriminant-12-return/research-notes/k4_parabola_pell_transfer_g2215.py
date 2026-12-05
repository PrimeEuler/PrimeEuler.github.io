import sympy as s
from fractions import Fraction as F
from math import sqrt
K,T,y=s.symbols('K T y',positive=True)
X=(y*y-K*K)/(2*K)
nk=s.diff(X,y,2)/(1+s.diff(X,y)**2)**s.Rational(3,2)
assert s.simplify(nk.subs(y,0)-1/K)==0
assert s.simplify(nk.subs(y,s.sqrt(K*(2*T-K)))-s.sqrt(K)/(2*T)**s.Rational(3,2))==0
L=2+s.sqrt(3)
assert s.expand(L**4)==97+56*s.sqrt(3)
assert s.expand(L**2)==7+4*s.sqrt(3)
# curvature-proportional stiffness, equal inertia, same action T:
assert s.simplify((s.sqrt(K)/(2*T)**s.Rational(3,2))/(s.sqrt(K/2)/(2*T)**s.Rational(3,2))-s.sqrt(2))==0
# At arbitrary rational K and rational squared ordinate, curvature squared is rational.
count=0
for n in range(1,129):
 t=F(n+1,2)
 for i in range(1,4*(n+1)+1):
  k=F(i,4)
  if k>2*t: continue
  y2=k*(2*t-k)
  curvature2=1/(k*k*(1+y2/(k*k))**3)
  assert curvature2==k/(2*t)**3
  count+=1
# Opposed pair at same T, vertex vs circle; signed curvature not stiffness.
print('5 symbolic checks;',count,'exact rational action stations')
print('target frequency',float(L),'target stiffness',float(L**2))
print('vertex frequency ratio',sqrt(2),'circle frequency ratio',2**.25,'common-clock node ratio',2)
print('required mass ratio for target frequency, vertex',float(2/L**2),'circle',float(s.sqrt(2)/L**2))
# In continuous circle model K1/K2=L^4, station ratio irrational
print('required common-circle parameter ratio',float(L**4))
# Canonical drift and momentum kick: dimensionless scaled coordinates.
a,b=s.symbols('a b',positive=True)
D=s.Matrix([[1,a],[0,1]]); J=s.Matrix([[1,0],[b,1]])
assert D*J==s.Matrix([[1+a*b,a],[b,1]])
assert (D*J).det()==1
assert (D*J).subs({a:1,b:2})==s.Matrix([[3,1],[2,1]])
assert s.trace(D*J)==2+a*b
assert s.trace(D*J.subs(b,-b))==2-a*b
assert (D*J.subs(b,-b)).subs({a:1,b:6}).charpoly().as_expr()==s.Symbol('lambda')**2+4*s.Symbol('lambda')+1
print('6 additional drift-kick identities; trace +4 at ab=2, trace -4 at restoring ab=6')
