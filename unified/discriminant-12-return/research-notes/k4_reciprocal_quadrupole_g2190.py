import numpy as np
from scipy.linalg import expm

def spin(j):
 m=np.arange(-j,j+1); p=np.diag(np.sqrt(j*(j+1)-m[:-1]*(m[:-1]+1)),-1).astype(complex)
 return [(p+p.T)/2,(p-p.T)/(2j),np.diag(m)]
def quad(J,j):
 return [[(a@b+b@a)/2-(j*(j+1)/3)*np.eye(len(a))*(i==k) for k,b in enumerate(J)] for i,a in enumerate(J)]
def norm(a): return np.max(np.abs(a))
def comm(a,b): return a@b-b@a
err=0; rows=0
for a in [.5,1,1.5,2,2.5,3]:
 for b in [.5,1,1.5,2,2.5,3]:
  A,B=spin(a),spin(b); I=np.eye(len(A[0])); K=np.eye(len(B[0])); D=sum(np.kron(x,y) for x,y in zip(A,B)); qa,qb=quad(A,a),quad(B,b)
  H=sum(np.kron(qa[i][k],qb[i][k]) for i in range(3) for k in range(3)); ref=D@D+D/2-a*(a+1)*b*(b+1)*np.eye(len(D))/3
  err=max(err,norm(H-ref),norm(H-H.conj().T))
  for i in range(3): err=max(err,norm(comm(H,np.kron(A[i],K)+np.kron(I,B[i]))))
  R=np.kron(expm(-1j*np.pi*A[1]),expm(-1j*np.pi*B[1]));err=max(err,norm(R@H.conj()@R.conj().T-H))
  levels=[]
  for f in np.arange(abs(a-b),a+b+1):
   d=(f*(f+1)-a*(a+1)-b*(b+1))/2; levels += [d*d+d/2-a*(a+1)*b*(b+1)/3]*int(2*f+1)
  err=max(err,norm(np.linalg.eigvalsh(H)-np.sort(levels)));rows+=1
  if a==b==1:
   print('j=1 spectrum',np.linalg.eigvalsh(H)); print('exchange commutator',norm(comm(H,np.kron(A[2],K))))
   print('central column',H[:,4]);print('conditional B=0',H.reshape(3,3,3,3)[:,1,:,1])
assert err<1e-10
print('36 spin pairs, max residual',err)
