import numpy as np
import sympy as s
j=3; C=j*(j+1); m=np.arange(-j,j+1); d=len(m); I=np.eye(d)
P=np.diag(np.sqrt(C-m[:-1]*(m[:-1]+1)),-1); J=[(P+P.T)/2,(P-P.T)/(2j),np.diag(m)]
Q=np.array([[(a@b+b@a)/2-C*I*(i==k)/3 for k,b in enumerate(J)] for i,a in enumerate(J)])
assert np.allclose(sum(Q[i,k]@Q[i,k] for i in range(3) for k in range(3)),90*I)
v=I[:,5]; mean=np.einsum('a,ijab,b->ij',v,Q,v); var=np.einsum('ijab,b->ija',Q,v); var=np.sum(abs(var)**2,axis=2)-abs(mean)**2
assert np.max(abs(mean))<1e-12
print('magic variances',var)
D=sum(np.kron(a,a) for a in J); L2=2*C*np.eye(d*d)+2*D
H=sum(np.kron(Q[i,k],Q[i,k]) for i in range(3) for k in range(3)); assert np.allclose(H,D@D+D/2-C*C*np.eye(d*d)/3)
e,U=np.linalg.eigh(L2); O=np.kron(I,Q[2,2]-Q[0,0]); results=[]
for F in range(7):
 V=U[:,abs(e-F*(F+1))<1e-8]; assert V.shape[1]==2*F+1
 z,W=np.linalg.eigh(V.conj().T@O@V); w=V@W[:,-1]; M=w.reshape(d,d); rho=M.T@M.conj(); q=np.einsum('ijab,ba->ij',Q,rho).real
 E=(F*(F+1)-2*C)/2; E=E*E+E/2-C*C/3
 assert np.max(abs(H@w-E*w))<1e-10
 results.append((F,E,z[-1],np.linalg.eigvalsh(q)))
 print(F,E,z[-1],np.linalg.eigvalsh(q), 'qyy',q[1,1])
assert len(set(r[1] for r in results))==7
# exact spectral moment formula for magic state, using ladder amplitudes
from scipy.optimize import minimize_scalar
for F in range(1,7):
 V=U[:,abs(e-F*(F+1))<1e-8]; B=V.conj().T@np.kron(I,Q[1,1])@V; A=V.conj().T@O@V
 obj=lambda l: np.linalg.eigvalsh(A+l*B)[-1]
 res=minimize_scalar(obj, bracket=(-1,0,1) if obj(0)<min(obj(-1),obj(1)) else (-1,1),method='brent',options={'xtol':1e-13})
 z,W=np.linalg.eigh(A+res.x*B); w=V@W[:,-1]; M=w.reshape(d,d); rho=M.T@M.conj(); q=np.einsum('ijab,ba->ij',Q,rho).real
 print('constrained',F,'lambda',res.x,'bound',res.fun/2,'diag',np.diag(q),'offdiag',np.max(abs(q-np.diag(np.diag(q)))))
assert np.allclose(var,[[7.5,7.5,15],[7.5,7.5,15],[15,15,0]])
assert abs(results[2][2]-11*np.sqrt(3)/7)<1e-12
lam=.8581213
bounds=[]
for F in range(7):
 V=U[:,abs(e-F*(F+1))<1e-8]
 bounds.append(np.linalg.eigvalsh(V.conj().T@(O+lam*np.kron(I,Q[1,1]))@V)[-1]/2)
print('global dual bounds',bounds)
V=U[:,abs(e-42)<1e-8]; B=V.conj().T@np.kron(I,Q[1,1])@V; A=V.conj().T@O@V
pairs=[]
for l in [.85812,.85813]:
 _,W=np.linalg.eigh(A+l*B); w=W[:,-1]; pairs.append((np.vdot(w,B@w).real,np.vdot(w,A@w).real/2))
t=-pairs[1][0]/(pairs[0][0]-pairs[1][0]); assert 0<t<1
print('feasible mixed stationary shear',t*pairs[0][1]+(1-t)*pairs[1][1], 'weights',t,1-t,'global upper',max(bounds))
