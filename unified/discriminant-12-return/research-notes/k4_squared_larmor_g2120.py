import numpy as np
from scipy.linalg import expm
from scipy.special import jv
from numpy.polynomial.legendre import leggauss
j=2;m=np.arange(2,-3,-1); J=np.zeros((5,5)); k=np.arange(1,5); J[k-1,k]=np.sqrt(k*(5-k)); X=(J+J.T)/2; Y=(J-J.T)/(2j if False else 2*1j); Z=np.diag(m); Q=X@X-Y@Y; S=(X@Y+Y@X)/2; R=X@X+Y@Y
assert np.allclose(Q[np.ix_([1,3],[1,3])],[[0,3],[3,0]])
assert np.allclose(Q[np.ix_([0,2,4],[1,3])],0)
x,w=leggauss(40); phi=np.arange(64)*2*np.pi/64; basis=1j*x[:,None]*np.sqrt(1-x*x)[:,None]*np.stack([np.exp(-1j*phi),np.exp(1j*phi)])[:,None,:]
# basis shape (2,40,64), equal norms; use Fourier convention of v15.2101
v0=np.eye(5,dtype=complex)[:,1]; errors=[]
for e in [-.8,-.4,-.13,-.01,0,.01,.13,.4,.8]:
 a,b=jv(0,e),jv(1,e); angle=np.arctan2(b,a); t=-angle/3
 v=expm(-1j*t*Q)@v0; target=np.array([a,1j*b])/np.hypot(a,b)
 err=np.max(abs(v[[1,3]]-target)); errors.append(err); assert err<1e-12
 psi=np.einsum('i,ijk->jk',v[[1,3]],basis); dens=abs(psi)**2; weights=w[:,None]*2*np.pi/64
 shear=np.sum(dens*weights*(1-x*x)[:,None]*np.sin(2*phi)[None,:]/2)/np.sum(dens*weights)
 spin=np.vdot(v,S@v).real; radius=np.vdot(v,R@v).real
 assert abs(shear+2*spin/21)<1e-12 and abs(radius-5)<1e-12
 linear=np.sin(e)/(-7) # t=-eps/6 gives shear=-sin(eps)/7
 print(e,'angle',angle,'shear',shear,'spin',spin,'radius',radius,'linear_time_shear',linear,'err',err)
print('max state residual',max(errors))
