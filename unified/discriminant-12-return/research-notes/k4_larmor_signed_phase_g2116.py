import numpy as np
from scipy.special import jv
from numpy.polynomial.legendre import leggauss
import sympy as s
z=s.symbols('z',real=True)
w0=z*z*(1-z*z)
assert s.integrate(z*z*w0,(z,-1,1))/s.integrate(w0,(z,-1,1))==s.Rational(3,7)
x,w=leggauss(40); phi=np.arange(64)*2*np.pi/64; chi=np.arange(512)*2*np.pi/512
K=(x[:,None,None]+1j*np.sqrt(1-x*x)[:,None,None]*np.cos(chi[None,None,:]-phi[None,:,None]))**2
weights=w[:,None]*2*np.pi/len(phi)
maxerr=0.; maxmom=0.
for eps in [-.8,-.4,-.13,-.01,0,.01,.13,.4,.8]:
 a=np.mean(K*np.exp(-1j*chi+1j*eps*np.cos(2*chi)),axis=2)
 J0,J1=jv(0,eps),jv(1,eps)
 exact=1j*x[:,None]*np.sqrt(1-x*x)[:,None]*(J0*np.exp(-1j*phi)+1j*J1*np.exp(1j*phi))
 err=np.max(abs(a-exact)); maxerr=max(maxerr,err); assert err<1e-12
 dens=abs(a)**2; norm=np.sum(dens*weights)
 xy=np.sum(dens*weights*(1-x*x)[:,None]*np.sin(2*phi)[None,:]/2)/norm
 zz=np.sum(dens*weights*x[:,None]**2)/norm
 pred=-2/7*J0*J1/(J0*J0+J1*J1)
 maxmom=max(maxmom,abs(xy-pred),abs(zz-3/7)); assert max(abs(xy-pred),abs(zz-3/7))<1e-12
 print(f'{eps:+.2f} xy={xy:+.12g} transverse_split={2*abs(xy):.12g} zz={zz:.12g}')
# Ramsey correlation control: relative uniform phase is not a spatial phase modulation
for bias in [0,np.pi/2,np.pi]:
 for delta in [-.13,.13]:
  psi=np.array([np.cos((bias+delta)/2),1j*np.sin((bias+delta)/2)])
  corr=np.vdot(psi,np.diag([-2,2])@psi).real
  assert abs(corr+2*np.cos(bias+delta))<1e-12
print('max amplitude',maxerr,'max moments',maxmom)
