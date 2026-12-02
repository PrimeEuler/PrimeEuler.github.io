import numpy as np
from scipy.integrate import quad

def state(a,e,t):
 s=np.sqrt(1-a*a); r=1+s*np.cosh(e); D=s*s*np.sinh(e)**2; S=r*r+a*a*np.cos(t)**2
 g= (r*r+a*a+2*a*a*r*np.sin(t)**2/S)*np.sin(t)**2
 shift=-2*a*r*np.sin(t)**2/(S*g); rho=np.sqrt(D)*np.sin(t); N=rho/np.sqrt(g)
 return r,S,rho,g,shift,N

def operational(a,e,t):
 r,S,rho,g,b,N=state(a,e,t)
 plus=-b+N/np.sqrt(g); minus=-b-N/np.sqrt(g)
 return g*(plus-minus)/2

def measure(a,e,t,h,metric):
 def length(x,y):
  r,S,rho,g,b,N=state(a,x,y)
  H=(1-a*a)*(np.sinh(x)**2+np.sin(y)**2)
  return np.sqrt(metric(S,H,r))
 d1=quad(lambda x:length(x,t),e-h,e+h,epsabs=1e-13)[0]
 d2=quad(lambda y:length(e,y),t-h,t+h,epsabs=1e-13)[0]
 return ((operational(a,e+h,t)-operational(a,e-h,t))/d1)**2+((operational(a,e,t+h)-operational(a,e,t-h))/d2)**2
kerr=lambda S,H,r:S
flat=lambda S,H,r:H
modified=lambda S,H,r:S*(1+.3/r**2)
maxerr=0
for a in [0,.602,.9,.99]:
 for e in [.4,1.235,2]:
  for t in np.deg2rad([35,90,145]):
   r,S,rho,g,b,N=state(a,e,t); H=(1-a*a)*(np.sinh(e)**2+np.sin(t)**2)
   assert abs(operational(a,e,t)-rho)<1e-12
   for metric in [kerr,flat,modified]:
    exact=H/metric(S,H,r); num=measure(a,e,t,1e-4,metric); maxerr=max(maxerr,abs(num-exact)); assert abs(num-exact)<1e-7
print('PASS 36 area reconstructions, 108 finite proper distance comparisons; max error',maxerr)
a=.602;e=1.235;t=np.deg2rad(145);r,S,rho,g,b,N=state(a,e,t);H=(1-a*a)*(np.sinh(e)**2+np.sin(t)**2)
print('selected r, rho, N, gphiphi, shift, H, Sigma',r,rho,N,g,b,H,S)
print('exact Kerr, modified, H comparator',H/S,H/modified(S,H,r),1.)
for h in [.02,.01,.005,.0025,.0001]:print('step',h,'Kerr',measure(a,e,t,h,kerr),'error',abs(measure(a,e,t,h,kerr)-H/S))
# Actual flat geometry uses different Killing block: rho=sqrt(gphiphi), N=1.
print('Flat full metric has A=1; H comparator with retained Kerr Killing block is NOT Minkowski.')
