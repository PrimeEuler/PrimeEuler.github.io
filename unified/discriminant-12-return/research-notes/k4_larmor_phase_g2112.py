import numpy as np
from scipy.special import jv
from numpy.polynomial.legendre import leggauss
import sympy as s
z=s.symbols('z',real=True)
P=(3*z*z-1)/2
assert s.integrate(P**2,(z,-1,1))==s.Rational(2,5)
assert s.integrate(z*z*P**2,(z,-1,1))/s.integrate(P**2,(z,-1,1))==s.Rational(11,21)
assert s.integrate(z*z*(1-z*z)**2,(z,-1,1))/s.integrate((1-z*z)**2,(z,-1,1))==s.Rational(1,7)
# full azimuthal kernel; phase modulation is a multiplier, not coordinate shift
x,w=leggauss(48); phi=np.arange(64)*2*np.pi/64; chi=np.arange(512)*2*np.pi/512
K=(x[:,None,None]+1j*np.sqrt(1-x*x)[:,None,None]*np.cos(chi[None,None,:]-phi[None,:,None]))**2
p=(3*x*x-1)/2; q=(1-x*x)[:,None]*np.cos(2*phi)[None,:]/2
weights=w[:,None]*2*np.pi/len(phi)
maxerr=0.; maxmoment=0.
for eps in [0,.001,.01,.05,.1,.2,.4,.8]:
 a=np.mean(K*np.exp(1j*eps*np.cos(2*chi)),axis=2)
 exact=jv(0,eps)*p[:,None]-1j*jv(1,eps)*q
 err=np.max(abs(a-exact)); maxerr=max(maxerr,err); assert err<1e-12
 dens=abs(a)**2; norm=np.sum(dens*weights); moment=np.sum(dens*weights*x[:,None]**2)/norm
 mix=jv(1,eps)**2/(3*jv(0,eps)**2+jv(1,eps)**2)
 pred=11/21-8/21*mix; maxmoment=max(maxmoment,abs(moment-pred)); assert abs(moment-pred)<1e-12
 # opposite phase sign is exactly density even for this state
 minus=np.mean(K*np.exp(-1j*eps*np.cos(2*chi)),axis=2)
 assert np.max(abs(abs(minus)**2-dens))<1e-12
 print(f'eps={eps:g} mix={mix:.12g} z2={moment:.12g} shift={moment-11/21:.12g} amplitude_error={err:.3g}')
# amplitude rather than phase perturbation has a linear cross term, measured by x2-y2
for eps in [.001,.01,.1]:
 a=np.mean(K*(1+eps*np.cos(2*chi)),axis=2); exact=p[:,None]-eps*q/2 # q already sin² cos2phi /2; Fourier cos2 multiplier gives -sin² cos2phi/4
 assert np.max(abs(a-exact))<1e-12
 dens=abs(a)**2; norm=np.sum(dens*weights); anis=np.sum(dens*weights*(1-x*x)[:,None]*np.cos(2*phi)[None,:])/norm
 print('amplitude modulation',eps,'x2-y2',anis)
print('max amplitude residual',maxerr,'max moment residual',maxmoment)
