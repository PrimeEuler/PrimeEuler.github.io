import sympy as s
import numpy as np
from scipy.integrate import quad
x,p=s.symbols('x p',positive=True)
r=p+x
F=x/r
S=s.sqrt(p/x)
eta=s.asinh(S)
D=lambda f:s.diff(f,x)*s.sqrt(F)
beta=s.sqrt(p/r)
g=D(s.log(F)/2)
checks=[D(eta)+s.sqrt(p)/(2*r*s.sqrt(x)),g-p/(2*r**2*s.sqrt(F)),g+beta*D(eta)]
# Static connection, photon frequency transport and boost energy.
for a in [s.Rational(1,2),s.Integer(1),s.Integer(2)]:
 A=F**a
 gphys=D(s.log(A)/2)
 E=s.sqrt(A)*s.cosh(eta)
 checks.extend([gphys-a*g,s.diff(s.log(E),x)-(a-1)*s.diff(s.log(F),x)/2])
 # fixed geometric boost is geodesic iff its Killing energy is constant
 checks.append(s.diff(s.log(E),x)-(gphys+beta*D(eta))/s.sqrt(F))
# optical radial response and connection comparison
checks.append(F/(2*r)*s.diff(s.log(F**2/F),x)-p/(2*r**3))
for j,c in enumerate(checks):
 assert s.simplify(c)==0,(j,c)
print('symbolic checks',len(checks))
# independently integrate static connection over proper distance, p=1
for a in [.5,1,2]:
 for lo,hi in [(1.01,2),(2,8),(8,100)]:
  f=lambda r:1-1/r
  val=quad(lambda r:a/(2*r*r*f(r)),lo,hi,epsabs=1e-12,epsrel=1e-12)[0]
  exact=a/2*np.log(f(hi)/f(lo))
  assert abs(val-exact)<1e-11
  print('clock integral',a,lo,hi,'error',abs(val-exact))
 for rr in [1.01,2,8,100]:
  f=1-1/rr; E=f**((a-1)/2)
  # acceleration magnitude signed outward in comoving radial frame
  accel=(a-1)/(2*rr**2*f)
  print('control',a,rr,'E',E,'proper acceleration/c²',accel)
