import sympy as s
from itertools import product
u=s.symbols('u1:5',real=True)
a,b,c,d=u
X=s.Matrix([2*(a*c+b*d),2*(a*d-b*c),a*a+b*b-c*c-d*d])
r=sum(t*t for t in u)
lap=lambda f:sum(s.diff(f,t,2) for t in u)
assert s.expand(X.dot(X)-r*r)==0
assert (X.jacobian(u)*X.jacobian(u).T-4*r*s.eye(3)).applyfunc(s.expand)==s.zeros(3)
assert all(lap(x)==0 for x in X)
# Pullback on arbitrary smooth test function and Cartesian double commutator.
F=s.Function('F')(*u)
H=lambda f:-lap(f)/(8*r)-f/r
for i,j in product(range(3),repeat=2):
    C=lambda f:H(X[j]*f)-X[j]*H(f)
    assert s.simplify(X[i]*C(F)-C(X[i]*F)-int(i==j)*F)==0
print('PASS KS radius, 9 Jacobian entries, 3 harmonic coordinates, 9 double commutators')
# radial Coulomb s states in physical coordinates; normalized radial moments
z=s.symbols('z',positive=True)
for n in range(1,9):
    p=s.assoc_laguerre(n-1,1,2*z/n)*s.exp(-z/n)
    assert s.simplify(-s.diff(p,z,2)/2-s.diff(p,z)/z-p/z+p/(2*n*n))==0
    norm=s.integrate(s.expand(s.assoc_laguerre(n-1,1,2*z/n)**2)*z*z*s.exp(-2*z/n),(z,0,s.oo))
    flat=s.integrate(s.expand(s.assoc_laguerre(n-1,1,2*z/n)**2)*z*s.exp(-2*z/n),(z,0,s.oo))
    assert s.simplify(norm/flat-n*n)==0
print('PASS 8 exact radial eigenfunctions and physical/flat normalization ratios n^2')
# 1s closure moments for unit STF E=diag(-1,-1,2)/sqrt(6)
# angular averages <(n^T E n)^2>=2/15; <|E n|^2>=1/3
m2=s.integrate(4*z**4*s.exp(-2*z),(z,0,s.oo))
m4=s.integrate(4*z**6*s.exp(-2*z),(z,0,s.oo))
assert (m2,m4)==(3,s.Rational(45,2))
assert s.Rational(2,15)*m4==3
assert s.Rational(2,3)*m2==2
print('PASS 1s unit-STF zeroth moment 3 and first moment 2 (atomic units)')
