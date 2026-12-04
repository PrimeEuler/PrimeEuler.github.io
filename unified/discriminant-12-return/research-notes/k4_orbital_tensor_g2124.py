import numpy as np
from scipy.special import sph_harm_y
from numpy.polynomial.legendre import leggauss
x,w=leggauss(48); ph=np.arange(96)*2*np.pi/96
th=np.arccos(x)[:,None]; phi=ph[None,:]
r=[np.sqrt(1-x*x)[:,None]*np.cos(phi),np.sqrt(1-x*x)[:,None]*np.sin(phi),np.broadcast_to(x[:,None],(48,96))]
weights=np.broadcast_to(w[:,None]*2*np.pi/96,(48,96)).ravel()
for l in range(0,13):
 m=np.arange(l,-l-1,-1); d=len(m); I=np.eye(d); c=l*(l+1)
 U=np.stack([sph_harm_y(l,int(k),th,phi).ravel() for k in m],axis=1)
 P=np.zeros((d,d)); k=np.arange(1,d); P[k-1,k]=np.sqrt(k*(d-k)); J=[(P+P.T)/2,(P-P.T)/(2j),np.diag(m)]
 err=0.; norm=np.max(abs(U.conj().T@(weights[:,None]*U)-I))
 for a in range(3):
  for b in range(a,3):
   D=U.conj().T@((weights*(r[a]*r[b]).ravel())[:,None]*U)-I*(a==b)/3
   Q=(J[a]@J[b]+J[b]@J[a])/2-c*I*(a==b)/3
   err=max(err,np.max(abs(D+2*Q/((2*l-1)*(2*l+3)))))
 assert max(err,norm)<1e-11
 print(l, 'tensor error',err,'orthogonality',norm)
print('78 tensor matrices passed')
