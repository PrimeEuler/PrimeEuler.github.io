import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
T,X=s.symbols('T X', positive=True)
tau=s.sqrt(T*T-X*X); chi=s.atanh(X/T); K=X**2/tau**4
for J in (tau,tau*chi):
 assert s.simplify(s.diff(J,T,2)+K*J)==0
assert s.simplify(tau*s.diff(tau*chi,T)-s.diff(tau,T)*tau*chi)==-X
# equal initial cosmic age, normalize tau0=1; elapsed proper time delta in units tau0
for b in [.25,.5]:
 t0=1/np.sqrt(1-b*b); x=b*t0; c0=np.arctanh(b)
 for d in [.1,.25,.5,1,2]:
  t=t0+d; a=np.sqrt(t*t-x*x); c=np.arctanh(x/t)
  J=a*(1+t0/x*(c-c0)); V=(t*a*0 if False else t/a*(1+t0/x*(c-c0))-t0/a)
  sol=solve_ivp(lambda t,y:[y[1],-x*x/(t*t-x*x)**2*y[0]],(t0,t),[1,0],rtol=1e-12,atol=1e-14,method='DOP853')
  assert max(abs(sol.y[:,-1]-[J,V]))<1e-10
  print(b,d,J,1-J,V)
print('PASS')
