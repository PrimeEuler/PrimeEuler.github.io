import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
import sympy as s
u,g,d,I=s.symbols('u g d I',real=True,positive=True)
# detuned separatrix, use independent real delta
D=s.symbols('D',real=True); b=s.sqrt(g*g-D*D)
J=2*I*b*b/(g*s.cosh(u)-D)
assert s.simplify((b*s.diff(J,u))**2-J**2*(g*g-(J/(2*I)-D)**2))==0
assert s.simplify(J.subs(u,0)-2*I*(g+D))==0
# rms
p=s.symbols('p',real=True);q=2*s.sqrt(2)/3
assert s.integrate(q*q*s.cos(p)**2,(p,0,2*s.pi))/(2*s.pi)==s.Rational(4,9)
def rhs(t,v,e):
 x,y,z,px,py,pz,phi,P=v;c=np.cos(phi);r=np.sin(phi)
 return [px,py,pz,-x-e*z*c,-y-e*z*r,-z-e*(x*c+y*r),P,e*z*(x*r-y*c)]
for e in [.025,.0125]:
 g0=e/np.sqrt(2)
 for f in [-.5,0,.5]:
  d0=f*g0;b0=np.sqrt(g0*g0-d0*d0);P0=2+d0;seed=1e-5
  end=(np.log(4*g0/seed**2)+7)/b0
  sol=solve_ivp(rhs,[0,end],[seed,0,seed,0,0,0,0,P0],args=(e,),method='DOP853',rtol=2e-10,atol=2e-12,max_step=.7,dense_output=True)
  assert sol.success
  t=np.linspace(0,end,16001);v=sol.sol(t);x,y,z,px,py,pz,phi,P=v;L=x*py-y*px
  E=(x*x+y*y+z*z+px*px+py*py+pz*pz)/2+e*z*(x*np.cos(phi)+y*np.sin(phi))+P*P/2
  i=np.argmin(P);fit=minimize_scalar(lambda t:sol.sol(t)[7],bounds=(t[i-1],t[i+1]),method='bounded');peak=P0-fit.fun
  # compare raw action transfer to separatrix on centered slow time window
  u0=np.linspace(-3,3,601); obs=P0-sol.sol(fit.x+u0/b0)[7]; pred=2*b0*b0/(g0*np.cosh(u0)-d0)
  err=np.sqrt(np.mean((obs-pred)**2))/(2*(g0+d0))
  de=np.max(abs(E-E[0]));dj=np.max(abs(P+L-P0));assert de<1e-7 and dj<1e-7
  print(f'e={e} delta/g={f} peak/pred={peak/(2*(g0+d0)):.9f} profile NRMSE={err:.9f} dH={de:.3g} dJ={dj:.3g}',flush=True)
