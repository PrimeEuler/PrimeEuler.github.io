import sympy as s
from sympy.physics.wigner import clebsch_gordan as cg
# fixed F: singlet forces L=F; opposed product has half singlet and half triplet
for L in range(7):
 for M in range(-L,L+1):
  weights={F:s.simplify(cg(L,1,F,M,0,M)**2/2+(s.Rational(1,2) if F==L else 0)) for F in range(abs(L-1) if L else 0,L+2)}
  assert sum(weights.values())==1
  bound=sum(w for F,w in weights.items() if F>=5)
  if L<=3: assert bound==0
  if L==4: assert s.simplify(bound-s.Rational((5**2-M*M),2*5*9))==0
print('49 exact opposite-product F-weight checks')
# common sphere in ambient Euclidean norm T²+X²+Y²+Z²=R²
R,h,T=s.symbols('R h T',positive=True)
r2=(R**2+h**2)/2;t2=(R**2-h**2)/2
assert s.simplify(r2-t2-h**2)==0
assert s.simplify(r2+t2-R**2)==0
# magic-angle Larmor cone about spatial Z axis, z²=r²/3
z2=r2/3; transverse2=2*r2/3
assert s.simplify(z2+transverse2-r2)==0
# same-time interior/exterior slices: spatial magic cone radii
assert s.simplify((T*T+h*h)/3-(T*T-h*h)/3)==2*h*h/3
assert s.simplify(2*(T*T+h*h)/3-2*(T*T-h*h)/3)==4*h*h/3
print('5 exact sphere/cone slice identities')
# fixed Euclidean sphere exterior vs interior radial and time exchange
for N in range(2,101):
 RR=s.Rational(N,2); hh=s.Rational(1,2)
 out=(RR**2+hh**2)/2; inn=(RR**2-hh**2)/2
 assert out-inn==hh**2
 assert out/3-inn/3==hh**2/3
print('99 rational sphere controls')
