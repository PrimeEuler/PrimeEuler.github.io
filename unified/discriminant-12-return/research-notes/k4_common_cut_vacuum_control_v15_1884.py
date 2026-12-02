import sympy as s
from fractions import Fraction as F
H,C=s.symbols('H C',positive=True)
levels=[s.Rational(0),s.Rational(1,4),s.Rational(1,2)]
b=[H**2-m**2 for m in levels]
assert b[0]-b[1]==s.Rational(1,16)
assert b[1]-b[2]==s.Rational(3,16)
assert s.simplify(((b[1]-b[2])/s.sqrt(C))/((b[0]-b[1])/s.sqrt(C)))==3
assert levels[2]-levels[1]==levels[1]-levels[0]
for n in range(1,101):
 h=F(n+50,100)
 for c in [F(1),F(3,4),F(1,2),F(1,4)]:
  B=[h*h-m*m for m in [F(0),F(1,4),F(1,2)]]
  assert (B[1]-B[2])/c==3*(B[0]-B[1])/c
print('PASS common-plane squared-axis and area difference ratio 3:1; action difference ratio 1:1; 400 rational cases')
e,L,hbar,c=s.symbols('epsilon L hbar c',positive=True)
# scalar Dirichlet interval: exponential frequency-index regulator; continuum subtraction
series=s.series(1/(4*s.sinh(e/2)**2)-1/e**2,e,0,4)
assert series.removeO().subs(e,0)==-s.Rational(1,12)
E=-s.pi*hbar*c/(24*L)
assert -s.diff(E,L)==-s.pi*hbar*c/(24*L**2)
print('PASS regulated 1D Dirichlet scalar vacuum energy and force:', E, -s.diff(E,L))
print('Regulated sum minus continuum:',series)
print('No wavelength cutoff follows from shell parameter without a wave operator and boundary map.')
