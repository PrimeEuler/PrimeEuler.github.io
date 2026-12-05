import numpy as np
from scipy.linalg import expm
# spin-one Cartesian vector representation
J=np.array([[[0,0,0],[0,0,-1j],[0,1j,0]],[[0,0,1j],[0,0,0],[-1j,0,0]],[[0,-1j,0],[1j,0,0],[0,0,0]]])
I=np.eye(3)
Q=np.array([[(a@b+b@a)/2-2*I*(i==j)/3 for j,b in enumerate(J)] for i,a in enumerate(J)])
H=sum(np.kron(Q[i,j],Q[i,j]) for i in range(3) for j in range(3))
err=0.; counts=0
for m in np.arange(-10,10.25,.25):
 M=np.array([[0,1,2*m],[1,0,0],[2*m,0,0]],float)/8
 vals,R=np.linalg.eigh(M); lam=vals[-1]; K=M/(3*lam)
 # target real density = I/3-K, eigenvalues 2/3,1/3,0
 psi=np.sqrt(2/3)*R[:,0]+1j*np.sqrt(1/3)*R[:,1]
 q=np.einsum('a,ijab,b->ij',psi.conj(),Q,psi).real
 p=np.einsum('a,iab,b->i',psi.conj(),J,psi).real
 err=max(err,np.max(abs(q-K)),abs(np.linalg.norm(p)-2*np.sqrt(2)/3),np.max(abs(K@p-p/3)))
 # conditional interaction matches target; time-reversed state same quadrupole
 qc=np.einsum('a,ijab,b->ij',psi,Q,psi.conj()).real
 err=max(err,np.max(abs(qc-q)))
 block=np.einsum('b,abcd,d->ac',psi.conj(),H.reshape(3,3,3,3),psi)
 err=max(err,np.max(abs(block-np.einsum('ij,ijab->ab',K,Q))))
 counts+=1
assert err<1e-12
# central phase family and absence of pure-state zero polarization
v=np.array([1.,-1.,0.])/np.sqrt(2); z=np.array([0.,0.,1.]); psi=np.sqrt(2/3)*v+1j*z/np.sqrt(3)
rho=np.outer(psi,psi.conj()); mix=rho.real
print('central quadrupole',np.einsum('a,ijab,b->ij',psi.conj(),Q,psi).real)
print('central dipole',np.einsum('a,iab,b->i',psi.conj(),J,psi).real)
print('mixed eigenvalues',np.linalg.eigvalsh(mix))
print('station controls',counts,'max residual',err)
# independent joint dynamics: initial pure product central target, choose A=B
state=np.kron(psi,psi)
for t in [0,.25,1,2]:
 evolved=expm(-1j*t*H)@state
 a=evolved.reshape(3,3); rb=a.T@a.conj()
 print('s',t,'B purity',np.trace(rb@rb).real,'B quadrupole drift',np.max(abs(np.einsum('ijab,ba->ij',Q,rb).real-np.einsum('ijab,ba->ij',Q,rho).real)))
