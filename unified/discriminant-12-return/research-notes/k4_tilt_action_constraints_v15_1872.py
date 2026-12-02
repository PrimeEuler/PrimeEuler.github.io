import sympy as s
import math
from scipy.optimize import brentq
from scipy.integrate import quad
w,D,C,d,a=s.symbols('w D C d a', positive=True)
Wp=(1+s.sqrt(1+16*D))/8
Wm=(1-s.sqrt(1+16*D))/8
assert s.simplify(4*(Wp-w)*(w-Wm)-(w*(1-4*w)+D))==0
# Intrinsic cone-cut axes: a=d/C, b=d/sqrt(C), C=cos(2 theta).
for name,cc in [('intercept',1/(2*a)),('minor',1/(4*a*a)),('area',1/(16*a**4))]:
 dd=a*cc; bb=s.simplify(dd/s.sqrt(cc))
 target={'intercept':dd,'minor':bb,'area':a*bb}[name]
 assert s.simplify(target-{'intercept':s.Rational(1,2),'minor':s.Rational(1,2),'area':s.Rational(1,4)}[name])==0
 print(name,'C=',cc,'d=',dd,'b=',bb)
 # canonical ellipse action integral, if axes are conjugate dimensionless coordinates
 for aa in [.5,.53,1/math.sqrt(3)]:
  cv=float(cc.subs(a,aa)); bv=aa*math.sqrt(cv)
  area=quad(lambda x:2*bv*math.sqrt(max(0,1-(x/aa)**2)),-aa,aa,epsabs=1e-12)[0]
  assert abs(area-math.pi*aa*bv)<1e-10
for z in [0,.25,.5,.75,.93,1]:
 R=brentq(lambda R:R**3-6*R**2+9*z*R-4*z*z,4,6,xtol=1e-13)
 u=1/R; A=1-2*u+z*u*u; W=(u-z*u*u)/A; Dv=z*u*u/A
 assert abs(4*W*W-W-Dv)<1e-12
 aa=math.sqrt(W)
 print(f'z={z:.2f} R={R:.12f} w={W:.12f} stress={Dv:.12f}')
 for name,cv in [('intercept',1/(2*aa)),('minor',1/(4*aa*aa)),('area',1/(16*aa**4))]:
  bb=aa*math.sqrt(cv); theta=math.degrees(math.acos(min(1,cv))/2)
  print(f'  {name:9} theta={theta:.9f} e2={1-cv:.9f} b={bb:.9f} d={aa*cv:.9f} area_ratio={4*aa*bb:.9f}')
 for R2 in [R,R+1,R+5,20]:
  uu=1/R2; AA=1-2*uu+z*uu**2; ww=(uu-z*uu**2)/AA; DD=z*uu**2/AA
  P=(1+math.sqrt(1+16*DD))/8; M=(1-math.sqrt(1+16*DD))/8
  assert abs(4*(P-ww)*(ww-M)-(ww*(1-4*ww)+DD))<1e-12
print('PASS symbolic constraints and factorization, 9 area integrals, 6 ISCO and 24 off-ISCO tests')
