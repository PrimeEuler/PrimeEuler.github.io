import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

def rhs(t,v,I,e):
 x,y,z,px,py,pz,phi,P=v
 c,s=np.cos(phi),np.sin(phi)
 return [px,py,pz,-x-e*z*c,-y-e*z*s,-z-e*(x*c+y*s),P/I,e*z*(x*s-y*c)]

for e in [.1,.05,.025,.0125,.00625]:
 I=1.; seed=1e-5; g=e/np.sqrt(2); end=(np.log(4*g/seed**2)+6)/g
 v0=[seed,0,seed,0,0,0,0,2.]
 sol=solve_ivp(rhs,[0,end],v0,args=(I,e),method='DOP853',rtol=2e-11,atol=2e-13,max_step=.5,dense_output=True)
 assert sol.success
 t=np.linspace(0,end,20001); v=sol.sol(t); x,y,z,px,py,pz,phi,P=v
 E=(x*x+y*y+z*z+px*px+py*py+pz*pz)/2+e*z*(x*np.cos(phi)+y*np.sin(phi)); H=E+P*P/2; L=x*py-y*px
 assert np.max(abs(H-H[0]))<1e-7 and np.max(abs(P+L-2))<1e-7
 i=np.argmin(P); fit=minimize_scalar(lambda t:sol.sol(t)[7],bounds=(t[max(0,i-1)],t[min(len(t)-1,i+1)]),method='bounded')
 ratio=(2-fit.fun)/e
 print(e, ratio, fit.x, np.max(abs(H-H[0])),np.max(abs(P+L-2)),flush=True)
