import numpy as np
from scipy.special import comb
from scipy.linalg import expm
for n in [1,2,3,4,8,16,32]:
 j=n/2; m=j-np.arange(n+1); z=np.diag(m); p=np.zeros((n+1,n+1)); k=np.arange(1,n+1); p[k-1,k]=np.sqrt(k*(n+1-k)); x=(p+p.T)/2; y=(p-p.T)/(2j if False else 2*1j); J=[x,y,z]; C=sum(A@A for A in J); c=j*(j+1); u=np.sqrt(comb(n,np.arange(n+1)))/2**(n/2)
 def moments(v):
  M=np.array([[np.vdot(v,(A@B+B@A)@v).real/2 for B in J] for A in J]); return M, np.linalg.eigvalsh(M-c*np.eye(3)/3)
 M0,q0=moments(u); err=np.max(abs(C-c*np.eye(n+1))); assert err<1e-10
 for t in [.17,.31,.63]:
  v=np.exp(-1j*t*m*m)*u; M,q=moments(v); rot=expm(-1j*t*z)@u; Mr,qr=moments(rot)
  assert abs(np.trace(M)-c)<1e-10 and np.max(abs(qr-q0))<1e-10
  pred=j*(j-.5)*np.cos(2*t)**max(n-2,0)
  assert abs(M[0,0]-M[1,1]-pred)<1e-10
  assert abs(np.vdot(v,x@v).real-j*np.cos(t)**(n-1))<1e-10
  if t==.31: print(n,'trace error',abs(np.trace(M)-c),'Q eigen initial',q0,'Q eigen twist',q,'shape change',np.linalg.norm(q-q0)/c)
print('21 rotation/twist comparisons passed')
