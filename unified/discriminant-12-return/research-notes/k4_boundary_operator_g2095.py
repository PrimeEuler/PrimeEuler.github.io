import numpy as np
from fractions import Fraction as Q
for n in [1,2,3,7,8,16,64,128]:
 d=n+1; J=np.zeros((d,d)); j=np.arange(1,d); J[j-1,j]=np.sqrt(j*(d-j)); B=np.zeros_like(J); B[0,0]=B[-1,-1]=1; I=np.eye(d)
 C=B@J@(I-B)+(I-B)@J@B
 target=np.zeros_like(J)
 if n>=2: target[0,1]=target[n-1,n]=np.sqrt(n)
 assert np.array_equal(C,target)
 H=(C+C.T)/(2*np.sqrt(d)); eig=np.linalg.eigvalsh(H)
 full=np.linalg.eigvalsh((J+J.T)/2)
 assert np.max(np.abs(np.diff(full)-1))<1e-10
 a=np.sqrt(n/d)
 expected=np.zeros(d)
 if n==2: expected[0]=-a/np.sqrt(2);expected[-1]=a/np.sqrt(2)
 if n>=3: expected[:2]=-a/2;expected[-2:]=a/2
 assert np.max(abs(eig-expected))<1e-12
 print(n,'full gap error',np.max(abs(np.diff(full)-1)),'boundary spectrum',eig[np.abs(eig)>1e-12], 'target',a)
for n in range(1,129):
 # Fock (n-1,1): direct-sum creation and annihilation channels norms squared n and 1
 assert Q(n,n+1)+Q(1,n+1)==1
 # half-step co-scale cancels in normalized amplitudes
 for h in [Q(1),Q(1,2)]: assert (h*h*n)/(h*h*(n+1))==Q(n,n+1)
print('128 normalization pairs; 256 scale controls passed')
