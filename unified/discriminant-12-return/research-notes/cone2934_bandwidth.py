"""Exact rational compact retarded secant band, using G2933 and G2931."""
from fractions import Fraction as F
# Norm and angular derivative of stacked raw first moment S_1.
M,D=76,215
assert 3*34**2+47**2<M*M
assert 3*97**2+134**2<D*D
# C1 = (S_+ - S_-)/(2 sin alpha). For alpha<=3/8, sin alpha >= alpha(1-alpha^2/6).
# Otherwise use average endpoint norms divided by sin alpha.
h=F(3,8);l=1-h*h/6
assert F(D)/l<221
assert F(M)/(h*l)<221
# C0 <= M; combined block operator norm:
A=234
assert M*M+221**2<A*A
# Remainder in raw projected rows: compression from weighted quotient <=32.
# Four planes /sqrt3 factor <2; prior e,md <=2||y||.
B=32*2*2*(7776+24624)
assert B==4147200
# G2931 minimum displayed guarded local lower=2.761218489...e-5;
# conservative rational floor with >10% slack. Pending independent audit.
g=F(1,40000)
def loss(w):return (A*w+B*w*w)/g
for w in [F(1,20000000),F(1,19000000),F(1,10000000)]:
    print('omega',float(w),'loss',float(loss(w)),'relative secant retention',float(1-loss(w)),
          'weighted pair gain >=',float((1-loss(w))*g/32))
assert loss(F(1,20000000))<F(1,2)
assert loss(F(1,19000000))<F(1,2)
assert loss(F(1,10000000))<1
# inverse for e,md: bound <=2||y|| <= 64 eps/(g-Aw-Bw²)
w=F(1,20000000);gnew=g-A*w-B*w*w
print('new half-retention bandwidth / old 9e-10 =',float(w/F(9,10**10)))
print('uniform inverse constant <=',float(64/gnew))
# dimensionless curvature and frequency conversion; L=5 ell, focal length h=ell/2.
from math import pi
clight=299792458
for ell in [.01,.1,1.,10.]:
    f=float(w)*clight/(2*pi*ell)
    # dimensionless E for sinusoidal linear TT strain amplitude 1e-21 at the band edge
    E=float(w)**2/2*1e-21
    print('ell (m)',ell,'L (m)',5*ell,'edge (Hz)',f,'dimensionless curvature (h_TT=1e-21)',E)
