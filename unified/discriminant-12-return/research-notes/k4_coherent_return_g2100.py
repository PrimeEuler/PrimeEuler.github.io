import numpy as np
from fractions import Fraction
for n in [0,1,2,3,8,16,64,128]:
 d=n+1
 U=np.zeros((n+2,d)); L=np.zeros((n,d)); A=U.copy(); B=L.copy()
 for j in range(d):
  U[j,j]=np.sqrt(d-j); A[j+1,j]=np.sqrt(j+1)
  if j: L[j-1,j]=np.sqrt(j)
  if j<n: B[j,j]=np.sqrt(n-j)
 V=np.vstack((U,L))/np.sqrt(d); W=np.vstack((A,B))/np.sqrt(d)
 J=np.zeros((d,d))
 for j in range(1,d): J[j-1,j]=np.sqrt(j*(d-j))
 e=max(np.max(abs(V.T@V-np.eye(d))),np.max(abs(W.T@W-np.eye(d))),np.max(abs(W.T@V-2*J/d)))
 assert e<1e-12
 H=np.block([[np.zeros((d,d)),V.T],[V,np.zeros((2*d,2*d))]])/2
 ev=np.linalg.eigvalsh(H); expected=np.r_[-np.ones(d)/2,np.zeros(d),np.ones(d)/2]
 se=np.max(abs(ev-expected)); assert se<1e-12
 if n:
  a=np.sqrt(n/d); b=1/np.sqrt(d)
  star=np.array([[0,a,b],[a,0,0],[b,0,0]])/2
  pair=star[:2,:2]
  assert np.max(abs(np.linalg.eigvalsh(star)-[-.5,0,.5]))<1e-12
  assert abs(np.ptp(np.linalg.eigvalsh(pair))-a)<1e-12
  assert abs((W.T@V)[0,1]-2*a*b)<1e-12
  print(n,'overlap',2*a*b,'pair gap',a,'star gap',1.,'operator error',e,'spectrum error',se)
 else: print(n,'operator error',e,'spectrum error',se)
for n in range(1,257):
 F=Fraction(n,n+1); assert 4*F*(1-F)==Fraction(4*n,(n+1)**2)
print('256 exact overlap-square identities passed')
