import numpy as np
import sympy as s
from scipy.integrate import quad,solve_ivp
from scipy.optimize import minimize_scalar
c=.4281716740068322
k=4*c*c*(1-c)/(1-2*c*c)
z=.3195623228643696
b=.003
u,t=s.symbols('u t',real=True); p=t*(1-t)
f=(1-2*t)*(1+2*p)/(12*p*p)
assert s.simplify(f-s.diff(2*s.log(p)-1/p,t)/12)==0
assert s.simplify(s.diff(f,t).subs(t,s.Rational(1,2))+4)==0
v=s.symbols('v',positive=True); x=(v*v-1)/(v*v+1); pp=(1-x*x)/4
assert s.factor(-x*(1+2*pp)/(12*pp**2)+((v**4-v**-4)/2+4*(v**2-v**-2)/2)/6)==0
ff=s.lambdify(t,f,'numpy'); df=s.lambdify(t,s.diff(f,t),'numpy')
sig=lambda t:k*ff(t)
rate=lambda t:-k*df(t)/np.sqrt(1-sig(t)**2)
print('c,k,z',c,k,z,'edge sigma',sig(c),'phase jump',np.arccos(sig(c)),'degrees',np.degrees(np.arccos(sig(c))),'center rate',rate(.5),'edge rate',rate(c),'free phase advance',np.pi-2*np.arccos(sig(c)))
def coeff(fun,breaks=(0.,1.)):
 def rhs(t,y):
  e=fun(t); return [t*t*e, t*(1-t)*(1-2*t)*e/12,(1-t)**2*e*y[0]]
 Y=np.zeros(3)
 for l,r in zip(breaks,breaks[1:]):Y=solve_ivp(rhs,(l,r),Y,rtol=2e-12,atol=2e-14).y[:,-1]
 return Y[1],Y[2]
def opt(J,h):
 h0=1/180
 zz=[0,1,.5,h/(h+h0),np.clip((b-h)/(h0-h),0,1) if h!=h0 else .5]
 val=lambda z:2*np.sqrt(z*(1-z))*J*min(1,b/(z*h0+(1-z)*h))
 zz=max(zz,key=val);return val(zz),zz,min(1,b/(zz*h0+(1-zz)*h))
for mode in ['uniform','rapidity','circle']:
 def fun(t,q):
  x=2*t-1
  if mode=='uniform':return -np.sin(q*x)
  if mode=='rapidity':return -np.sin(q*np.arctanh(np.clip(x,-1+1e-15,1-1e-15)))
  return -np.sin(q*np.arcsin(x))
 for q in ([np.pi/2] if mode=='uniform' else [1.]):
  J,h=coeff(lambda t:fun(t,q), (0,.001,.5,.999,1));print(mode,q,J,h,opt(J,h))
 if mode=='uniform':
  rr=minimize_scalar(lambda q:-opt(*coeff(lambda t:fun(t,q)))[0],bounds=(0,np.pi/2),method='bounded',options={'xatol':1e-10});print('uniform fitted',rr.x,opt(*coeff(lambda t:fun(t,rr.x))))
J,h=coeff(lambda t:1 if t<c else -1 if t>1-c else -np.sin(4*k*(t-.5)),(0,c,1-c,1));print('local matched slope',J,h,opt(J,h))
J,h=coeff(lambda t:1 if t<c else -1 if t>1-c else sig(t),(0,c,1-c,1));print('target',J,h,opt(J,h))
