import numpy as np
from scipy.special import spherical_jn,lpmv
from scipy.optimize import brentq
from scipy.integrate import quad
from math import factorial
# Coherent null-vector projection; Fourier quadrature exact for trigonometric polynomials in exact arithmetic.
chi=2*np.pi*np.arange(128)/128
th=np.linspace(.001,np.pi-.001,501)
ct=np.cos(th); st=np.sin(th)
base=ct[:,None]+1j*st[:,None]*np.cos(chi)
err=0; derr=0
for l in range(1,9):
 for m in range(l+1):
  phase=np.exp(-1j*m*chi); fac=(-1j)**m*factorial(l)/factorial(l+m)
  exact=fac*lpmv(m,l,ct)
  I=np.mean(base**l*phase,axis=1)
  dI=np.mean(l*base**(l-1)*(-st[:,None]+1j*ct[:,None]*np.cos(chi))*phase,axis=1)
  prev=lpmv(m,l-1,ct) if m<l else np.zeros_like(ct)
  dP=(l*ct*lpmv(m,l,ct)-(l+m)*prev)/st
  err=max(err,np.max(abs(I-exact)));derr=max(derr,np.max(abs(dI-fac*dP)))
print('max coherent amplitude and derivative errors',err,derr)
# Angular integrals of vector spherical harmonics: |X|^2=(|dtheta Y|^2+m²|Y|²/sin²theta)/L.
# Compare their normalized polar marginal to scalar spherical harmonic density.
for l,m in [(1,0),(1,1),(2,0),(2,1),(2,2),(3,2)]:
 L=l*(l+1); norm=(2*l+1)/2*factorial(l-m)/factorial(l+m)
 def vals(z):
  p=lpmv(m,l,z); prev=lpmv(m,l-1,z) if m<l else 0
  dp=(l*z*p-(l+m)*prev)/np.sqrt(1-z*z)
  return norm*p*p,norm*(dp*dp+m*m*p*p/(1-z*z))/L
 a=quad(lambda z:vals(z)[0],-1,1)[0]; b=quad(lambda z:vals(z)[1],-1,1)[0]
 tv=quad(lambda z:abs(vals(z)[0]-vals(z)[1]),-1,1,epsabs=1e-10,limit=300)[0]/2
 print('angular',l,m,a,b,tv)
# PEC spherical cavity: TE u(a)=0, TM u'(a)=0; angular integrated radial energy per dx, common factors omitted.
for l in range(1,4):
 L=l*(l+1); u=lambda x:x*spherical_jn(l,x); du=lambda x:spherical_jn(l,x)+x*spherical_jn(l,x,True)
 def first(f):
  xx=np.linspace(.001,25,5000);return next(brentq(f,a,b) for a,b in zip(xx[:-1],xx[1:]) if f(a)*f(b)<0)
 for mode,a in [('TE',first(u)),('TM',first(du))]:
  e=quad(lambda x:u(x)**2,0,a,epsabs=1e-12)[0]
  tang=quad(lambda x:du(x)**2,0,a,epsabs=1e-12)[0]
  rad=quad(lambda x:L*spherical_jn(l,x)**2,0,a,epsabs=1e-12)[0]
  print('mode',l,mode,'ka',a,'M norm',e,'N tang',tang,'N rad',rad,'rad fraction',rad/(tang+rad),'balance',tang+rad-e)
  assert abs(tang+rad-e)<1e-10
