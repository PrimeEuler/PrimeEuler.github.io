import numpy as np
from scipy.special import roots_genlaguerre,eval_genlaguerre,gammaln
from fractions import Fraction as F
err=0.; count=0
for N in range(1,33):
 for l in range(N):
  rho,w=roots_genlaguerre(80,2*l+1)
  p=eval_genlaguerre(N-l-1,2*l+1,rho)
  # radial probability has one extra rho relative to Laguerre orthogonality
  prob=w*p*p*rho; prob/=sum(prob)
  r=N*rho/2
  actual=np.array([sum(prob/r),sum(prob*r),sum(prob*r*r)])
  C=l*(l+1)
  expected=np.array([1/N**2,(3*N*N-C)/2,N*N*(5*N*N+1-3*C)/2])
  e=max(abs(actual/expected-1));err=max(err,e);assert e<1e-11
  A=F(N*N); M=F(3*N*N-C,2); B=F(N*N*(5*N*N+1-3*C),2)
  assert B/A**2==3*M/A-2+F(1,2*N*N)
  assert (B-M*M)/A**2==F(1,4)*(1-F(C,N*N)**2)+F(1,2*N*N)
  count+=1
print('states',count,'max relative residual',err)
for N,l in [(1,0),(2,0),(2,1),(3,2),(8,7),(32,31)]:
 C=l*(l+1);print(N,l,'a',N*N,'mean/a',(3-C/N**2)/2,'rms/a',np.sqrt((5+(1-3*C)/N**2)/2),'ecc2',1-C/N**2)
