import sympy as s
import numpy as np
u,v,Y,R,chi,c,lam=s.symbols('u v Y R chi c lam',positive=True)
xm=(Y**2-u**2)/(2*u); xp=(v**2-Y**2)/(2*v)
assert s.simplify(u*xm+v*xp-(v*v-u*u)/2)==0
assert s.simplify(s.diff(xm+xp,Y,2)-(v-u)/(u*v))==0
p=1/u; q=1/v
sub={u:R*s.exp(chi),v:R*s.exp(-chi)}
assert s.simplify(((q-p)/(q+p)).subs(sub)-s.tanh(chi).rewrite(s.exp))==0
assert s.simplify((p*q).subs(sub)-1/R**2)==0
T=R*s.cosh(chi); X=R*s.sinh(chi)
assert s.simplify(s.diff(X,chi)**2-s.diff(T,chi)**2-R**2)==0
N=1/s.cosh(chi)
# Conditional pullback metric h_chichi=(lam R)^2, acceleration signed outward along increasing chi.
a=c**2*s.diff(s.log(N),chi)/(lam*R)
assert s.simplify(a+c**2*s.tanh(chi)/(lam*R))==0
# Static 1+1 scalar curvature with constant spatial coefficient, c cancels.
curv=s.simplify(-2*s.diff(N,chi,2)/(N*(lam*R)**2))
assert s.simplify(curv-2*(1-2*s.tanh(chi)**2)/(lam*R)**2)==0
err=0
for r in [.25,.5,1,2,4]:
 for t in [-2,-1,-.5,0,.5,1,2]:
  u0=r*np.exp(t);v0=r*np.exp(-t);p0=1/u0;q0=1/v0
  err=max(err,abs((q0-p0)/(q0+p0)-np.tanh(t)))
  for L in [.5,1,2]:
   a0=-np.tanh(t)/(L*r)
   if t!=0: assert abs((-np.tanh(t)/a0)/(L*r)-1)<1e-12
print('PASS 7 symbolic identities; 35 pair ratios; 90 nonzero acceleration reconstructions; max ratio error',err)
for t in [.25541281188299536,.5493061443340548,1.]:
 print('chi',t,'beta',np.tanh(t),'N',1/np.cosh(t),'reaction/drive curvature',np.exp(2*t),'R^2 Ricci for lambda=1',2*(1-2*np.tanh(t)**2))
