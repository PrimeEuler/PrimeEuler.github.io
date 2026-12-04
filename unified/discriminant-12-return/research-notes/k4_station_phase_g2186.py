import numpy as np
from scipy.linalg import expm
err=0.; count=0; cov=0.
for n in range(1,41):
 j=n/2; m=np.arange(n+1)-j; C=j*(j+1)
 p=np.diag(np.sqrt(C-m[:-1]*(m[:-1]+1)), -1).astype(complex)
 z=np.diag(m); x=(p+p.T)/2; y=(p-p.T)/(2j)
 ac=lambda a,b:a@b+b@a
 U=ac(x,y)/8; V=ac(x,z)/4
 H=U+ac(z,V)/2
 for i,a in enumerate(m):
  O=U+a*V
  for b in range(i+1,n+1):
   d=b-i; L=p[i+1,i] if i<n else 0
   target=(-1j*L*p[i+2,i+1]/16 if d==2 else a*(2*a+1)*L/8 if d==1 else 0)
   err=max(err,abs(O[b,i]-target))
   ht=(-1j*L*p[i+2,i+1]/16 if d==2 else (2*a+1)**2*L/16 if d==1 else 0)
   err=max(err,abs(H[b,i]-ht));count+=1
 assert np.max(abs(H-H.conj().T))<1e-12
 # time reversal: exp(-i pi Jy) K
 R=expm(-1j*np.pi*y)
 cov=max(cov,np.max(abs(R@U.conj()@R.conj().T-U)),np.max(abs(R@(H-U).conj()@R.conj().T+(H-U))))
 if n==2:
  print('j=1 U=',U,'spectrum',np.linalg.eigvalsh(U),'central column',U[:,1]);print('promoted=',H)
assert err<1e-10 and cov<1e-10
print('checks',count,'max amplitude residual',err,'max TR residual',cov)
