import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
import sympy as s
J,I,a,w,b,k,psi,F=s.symbols('J I a w b k psi F', positive=True)
H=-a/J**2+w*I+b*I**2/2-k*I*s.cos(2*psi)
Om=2*a/J**3
Id=-s.diff(H,psi); Jd=-Id-F; pd=s.diff(H,I)-s.diff(H,J)
assert s.simplify(s.diff(H,I)*Id+s.diff(H,J)*Jd+s.diff(H,psi)*pd+Om*F)==0
assert s.simplify(s.diff(H,J,2)+s.diff(H,I,2)-(b-3*Om/J))==0
print('PASS symbolic energy, angular momentum and relative curvature')
a0=9**3/2; k0=.02
for beta in [.5,.1]:
 w0=1-beta+k0
 for flux in [0.,.0001,.0005]:
  def rhs(t,y):
   j,i,p,work=y; om=2*a0/j**3; di=-2*k0*i*np.sin(2*p)
   return [-di-flux,di,w0+beta*i-om-k0*np.cos(2*p),-om*flux]
  def energy(j,i,p):return -a0/j**2+w0*i+beta*i*i/2-k0*i*np.cos(2*p)
  def stop(t,y):return y[0]-4
  stop.terminal=True;stop.direction=-1
  y0=[9,1,.001,0]; sol=solve_ivp(rhs,[0,400],y0,rtol=1e-10,atol=1e-12,max_step=.25,events=stop)
  j,i,p,work=sol.y; t=sol.t
  assert max(abs(j+i-(10-flux*t)))<1e-8
  assert max(abs(energy(j,i,p)-energy(*y0[:3])-work))<1e-8
  print('beta',beta,'flux',flux,'t',t[-1],'J',j[-1],'I',i[-1],'phase range',np.ptp(p),'energy residual',max(abs(energy(j,i,p)-energy(*y0[:3])-work)))
  if beta==.5 and flux>0:
   jf=(6*a0/beta)**.25; Nfold=jf+(2*a0/jf**3+k0-w0)/beta; print("fold J",jf,"Nfold",Nfold,"Nfinal",10-flux*t[-1])
   if 10-flux*t[-1]<=Nfold: continue
   je=brentq(lambda j:w0+beta*(10-flux*t[-1]-j)-2*a0/j**3-k0,jf,9)
   print('stable branch equilibrium I',10-flux*t[-1]-je,'initial tracking rate',flux*(1/3)/(.5-1/3))
G=6.67430e-11;c=299792458.;Ms=1.98847e30
for mass in [1,10,30,1e6]:
 M=mass*Ms; R=2*G*M/c**2; tidal=G*M/R**3
 print('mass solar',mass,'R km',R/1000,'horizon tidal s^-2',tidal)
print('PASS six integrated conservation checks')
