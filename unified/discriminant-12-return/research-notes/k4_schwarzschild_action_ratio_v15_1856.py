import sympy as s
from fractions import Fraction as F
r,g,L=s.symbols('r g L',positive=True)
f=1-2*g/r
N=s.sqrt(f)
# spatial orthonormal Hessian of lapse: radial f N''+f'/2 N', tangential f N'/r
Er=s.simplify((f*s.diff(N,r,2)+s.diff(f,r)*s.diff(N,r)/2)/N)
Et=s.simplify(f*s.diff(N,r)/(r*N))
a=s.simplify(s.sqrt(f)*s.diff(N,r)/N)
assert s.simplify(Er+2*g/r**3)==0
assert s.simplify(Et-g/r**3)==0
assert s.simplify(Er+2*Et)==0
# spatial Ricci eigenvalues of dr^2/f+r^2 dOmega^2
Ricr=-s.diff(f,r)/r
Rict=(1-f-r*s.diff(f,r)/2)/r**2
assert s.simplify(Ricr-Er)==0 and s.simplify(Rict-Et)==0
Xi=s.simplify(Et/a**2)
assert s.simplify(Xi-(r/g-2))==0
assert s.simplify(1/(Xi+2)-g/r)==0
assert s.simplify((L**2*Et)/(L*a)**2-Xi)==0
assert s.simplify(1/(a**2*Xi*(Xi+2))-r**2)==0
assert s.simplify(1/(a**2*Xi*(Xi+2)**3)-g**2)==0
# flat Rindler same local acceleration, Hessian zero
x,A=s.symbols('x A',real=True)
NR=1+A*x
assert s.diff(NR,x,2)==0 and s.diff(NR,x).subs(x,0)==A
# circular null and timelike orbit controls from effective potential
ell=s.symbols('ell',positive=True)
Vnull=f/r**2
assert s.simplify(s.diff(Vnull,r).subs(r,3*g))==0
V=f*(1+ell**2/r**2)
ell2=g*r*r/(r-3*g)
assert s.simplify(s.diff(V,r).subs(ell**2,ell2))==0
assert s.simplify(s.diff(V,r,2).subs(ell**2,ell2)-2*g*(r-6*g)/(r**3*(r-3*g)))==0
count=0
for p in range(1,41):
 for q in range(1,41):
  u=F(p,2*p+q); xi=1/u-2
  assert 1/(xi+2)==u and xi>0
  count+=1
print('PASS orthonormal lapse Hessian, spatial Ricci vacuum equations, trace')
print('PASS acceleration ratio, action normalization, radius inversion, matched Rindler control')
print('PASS photon sphere and timelike stability boundary')
print('PASS',count,'exact rational compactness inversions')
for R in [3,4,6]: print('r/rg',R,'compactness',F(1,R),'lapse squared',1-F(2,R),'Xi',R-2)
