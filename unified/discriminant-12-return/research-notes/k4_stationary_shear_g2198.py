import numpy as np
import sympy as s
from scipy.linalg import expm
# Cartesian spin 1; joint ket represented as 3x3 coefficient matrix
J=np.array([[[0,0,0],[0,0,-1j],[0,1j,0]],[[0,0,1j],[0,0,0],[-1j,0,0]],[[0,-1j,0],[1j,0,0],[0,0,0]]])
I=np.eye(3); Q=np.array([[(a@b+b@a)/2-2*I*(i==k)/3 for k,b in enumerate(J)] for i,a in enumerate(J)])
H=sum(np.kron(Q[i,k],Q[i,k]) for i in range(3) for k in range(3))
D=np.diag([1.,0.,-1.]); O=np.kron(I,D)
E=lambda i,k:np.outer(I[i],I[k])
B0=[I/np.sqrt(3)]
B1=[(E(i,k)-E(k,i))/np.sqrt(2) for i,k in [(0,1),(0,2),(1,2)]]
B2=[np.diag([1,-1,0])/np.sqrt(2),np.diag([1,1,-2])/np.sqrt(6)]+[(E(i,k)+E(k,i))/np.sqrt(2) for i,k in [(0,1),(0,2),(1,2)]]
for f,bs,en in zip(range(3),[B0,B1,B2],[5/3,-5/6,1/6]):
 V=np.column_stack([b.ravel() for b in bs]); assert np.allclose(V.conj().T@V,np.eye(len(bs)))
 assert np.allclose(H@V,en*V)
 spec=np.linalg.eigvalsh(V.conj().T@O@V);print('F',f,'contrast spectrum',spec)
 assert abs(max(spec)-[0,.5,1/np.sqrt(3)][f])<1e-12
# analytic diagonal F=2 compression
B=s.Matrix([[1/s.sqrt(2),1/s.sqrt(6)],[-1/s.sqrt(2),1/s.sqrt(6)],[0,-2/s.sqrt(6)]])
K=B.T*s.diag(1,0,-1)*B
assert s.simplify(K.charpoly().as_expr()-(s.Symbol('lambda')**2-s.Rational(1,3)))==0
q=1/(2*s.sqrt(3)); p=s.Matrix([s.Rational(1,3)+q,s.Rational(1,3),s.Rational(1,3)-q]);
assert s.simplify(p[0]-p[1]-p[2]-2*s.sqrt(p[1]*p[2]))==0
p=np.array(p,float).ravel(); M=np.diag(np.sqrt(p)*[1,-1,-1]); psi=M.ravel(); rb=M.T@M.conj()
assert abs(np.trace(M))<1e-12 and np.allclose(H@psi,psi/6)
assert np.allclose(np.einsum('ijab,ba->ij',Q,rb),np.eye(3)/3-rb)
print('stationary marginal',p,'shear amplitude',float(q),'purity',np.trace(rb@rb),'entropy bits',-sum(p*np.log2(p)))
err=0.
for m in np.arange(-10,10.25,.25):
 K=np.array([[0,1,2*m],[1,0,0],[2*m,0,0]])/8
 vals,R=np.linalg.eigh(K); A=R@M@R.T; v=A.ravel(); rho=A.T@A.conj(); target=K/vals[-1]*float(q)
 err=max(err,np.max(abs(H@v-v/6)),np.max(abs(np.einsum('ijab,ba->ij',Q,rho)-target)))
 for t in [.25,1,2]:
  w=(expm(-1j*t*H)@v).reshape(3,3); rr=w.T@w.conj();err=max(err,np.max(abs(rr-rho)))
assert err<1e-12
print('81 stations, 243 evolution controls, max residual',err)
