from fractions import Fraction as F
import numpy as np
count=0
for n in range(1,129):
 j=F(n,2); T=j+F(1,2)
 for k in range(n+1):
  m=j-k; A=(j-m)*(j+m+1); B=(j+m)*(j-m+1); M=(A+B)/2
  assert M==j*(j+1)-m*m
  assert (B-A)/2==m
  assert A==T*T-(m+F(1,2))**2
  assert B==T*T-(m-F(1,2))**2
  assert M==T*T-m*m-F(1,4)
  assert M*M-A*B==m*m
  assert M+((B-A)/2)**2==j*(j+1)
  if M:
   assert (B-A)/(B+A)==m/M
  count+=1
print('exact states',count)
for n in [1,2,3,8,16,64,128]:
 j=n/2; m=j-np.arange(n+1); J=np.zeros((n+1,n+1)); k=np.arange(1,n+1); J[k-1,k]=np.sqrt(k*(n+1-k)); x=(J+J.T)/2; y=(J-J.T)/(2j) if False else (J-J.T)/(2*1j)
 M=x@x+y@y; expected=np.diag(j*(j+1)-m*m); err=np.max(abs(M-expected)); assert err<1e-10
 print(n,err)
