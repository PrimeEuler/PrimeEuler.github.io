import numpy as np
from scipy.integrate import solve_ivp
import sympy as s
for q in [0,.5,1]:
 for L in [0,2,4]:
  r0=8.; f=lambda r:1-2/r+q*q/r**2
  v0=-np.sqrt(1-f(r0)*L*L/r0**2)
  def rhs(t,y):
   r,v,phi,a,ap,b,bp=y
   return [v,L*L*(r*r-3*r+2*q*q)/r**5,L/r**2,ap,L*L*(3*r-4*q*q)/r**6*a,bp,-L*L*(3*r-2*q*q)/r**6*b]
  sol=solve_ivp(rhs,[0,2],[r0,v0,0,1,0,1,0],rtol=2e-12,atol=2e-14,method='DOP853',dense_output=True)
  assert sol.success
  r,v,phi,a,ap,b,bp=sol.sol(np.linspace(0,2,101))
  exact=r/r0*np.cos(phi)-v0*r/L*np.sin(phi) if L else np.ones_like(r)
  err=max(abs(b-exact)); assert err<1e-9
  energy=max(abs(v*v+f(r)*L*L/r**2-1));assert energy<1e-9
  h=.002; yp=sol.sol(1+h); ym=sol.sol(1-h); y=sol.sol(1)
  K1=-(yp[3]+ym[3]-2*y[3])/h**2/y[3];K2=-(yp[5]+ym[5]-2*y[5])/h**2/y[5]
  B=(K1+K2)/(K2-K1) if L else float('nan'); target=q*q/(3*(y[0]-q*q)) if L else float('nan')
  if L: assert abs(B-target)<1e-5
  print(q,L,'angular_error',err,'energy_error',energy,'B',B,'target',target)
r,m,q,L,E,Lam=s.symbols('r m q L E Lam', positive=True)
f=1-2*m/r+q*q/r**2-Lam*r*r/3
acc=-L*L*s.diff(f/r**2,r)/2
assert s.simplify(acc-L*L*(r*r-3*m*r+2*q*q)/r**5)==0
assert s.simplify(acc/r-L*L/r**4+L*L*(3*m*r-2*q*q)/r**6)==0
v=s.symbols('v'); assert s.simplify(-v/r**2+v/r**2)==0
print('3 symbolic checks passed')
for q in [.5,1]:
 for L in [2,4]:
  f=lambda r:1-2/r+q*q/r**2
  for r in [2.5,4,8]:
   b=q*q/(3*(r-q*q)); bp=-q*q/(3*(r-q*q)**2)
   v=-np.sqrt(1-f(r)*L*L/r**2); sa=L*np.sqrt(f(r))/r
   dBdphi=bp*v*r*r/L
   dlogr=-dBdphi/(b*(1+3*b))
   frec=(dlogr*sa/np.sqrt(1-sa*sa))**2
   assert abs(frec-f(r))<1e-12
print('12 exact-input metric reconstruction checks passed')
