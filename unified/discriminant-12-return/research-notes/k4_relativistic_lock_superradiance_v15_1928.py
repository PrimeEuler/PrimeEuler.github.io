import sympy as s
import numpy as np
from scipy.optimize import brentq
r=s.symbols('r', positive=True)
J=r/s.sqrt(r-3); E=(r-2)/s.sqrt(r*(r-3)); O=r**(-s.Rational(3,2))
B=3*(r-3)**s.Rational(3,2)/(r**s.Rational(5,2)*(r-6))
assert s.simplify(s.diff(E,r)-O*s.diff(J,r))==0
assert s.simplify(s.diff(O,r)+B*s.diff(J,r))==0
assert s.limit((r-6)*B,r,6,dir='+')==1/(4*s.sqrt(2))
b=s.lambdify(r,B,'numpy'); j=s.lambdify(r,J,'numpy'); o=s.lambdify(r,O,'numpy')
for beta in [.01,.03,.1,.3,1]:
 R=brentq(lambda x:b(x)-beta,6.000001,1000)
 print('beta',beta,'fold r',R,'J',j(R),'Omega',o(R),'radial ratio',np.sqrt(1-6/R))
for R in [6.01,6.1,7,8,10,20,100]:
 d=1e-5; approx=-(o(R+d)-o(R-d))/(j(R+d)-j(R-d))
 assert abs(approx/b(R)-1)<1e-5
 print('r',R,'sensitivity',b(R),'Newtonian same r',3/R**2,'ratio',b(R)/(3/R**2))
# Kerr dimensionless M=1, horizon flux sign and irreducible mass inequality
for a in [0,.5,.9,.99,.999]:
 rp=1+np.sqrt(1-a*a); oh=a/(2*rp)
 print('spin',a,'r+',rp,'OmegaH',oh,'m2 threshold',2*oh)
 for m in [-2,0,2]:
  for w in [.01,.1,.5,1.]:
   fE=w*(w-m*oh); fJ=m*(w-m*oh)
   assert abs(fE-oh*fJ-(w-m*oh)**2)<1e-12
print('PASS symbolic derivatives, seven finite differences, sixty horizon flux sign checks')
