import numpy as np
from scipy.special import eval_genlaguerre, gammaln, roots_genlaguerre
from scipy.integrate import quad
from math import sqrt

def S(p,l,x):
 a=2*l+1
 return np.exp(.5*(gammaln(p+1)-gammaln(p+a+1)))*x**(l+1)*np.exp(-x/2)*eval_genlaguerre(p,a,x)
def deriv(p,l,x):
 a=2*l+1
 pref=np.exp(.5*(gammaln(p+1)-gammaln(p+a+1)))*x**(l+1)*np.exp(-x/2)
 return ( (l+1)/x-.5)*S(p,l,x)-pref*(eval_genlaguerre(p-1,a+1,x) if p else 0)
def physical(n,l,r):
 beta=2/n
 return sqrt(beta/(2*n))*S(n-l-1,l,beta*r)
worst=[0.,0.,0.,0.]
for l in range(5):
 a=2*l+1; x,w=roots_genlaguerre(32,a)
 L=np.array([np.exp(.5*(gammaln(p+1)-gammaln(p+a+1)))*eval_genlaguerre(p,a,x) for p in range(8)])
 worst[0]=max(worst[0],np.max(abs((L*w)@L.T-np.eye(8))))
 for p in range(8):
  n=p+l+1; y=S(p,l,x); dy=deriv(p,l,x)
  worst[1]=max(worst[1],np.max(abs((n-x/2)*y+x*dy-sqrt((p+1)*(p+2*l+2))*S(p+1,l,x))))
  worst[2]=max(worst[2],np.max(abs((n-x/2)*y-x*dy-(sqrt(p*(p+2*l+1))*S(p-1,l,x) if p else 0))))
  worst[3]=max(worst[3],abs(np.sum(w*x*L[p]**2)-2*n))
print('max errors',worst)
for l in range(4):
 ns=list(range(l+1,l+6)); G=np.array([[quad(lambda r:physical(n,l,r)*physical(m,l,r),0,np.inf,epsabs=2e-12)[0] for m in ns] for n in ns]);print('physical',l,np.max(abs(G-np.eye(5))))
for n,l in [(1,0),(2,0),(2,1),(3,0),(3,1),(3,2),(5,2)]:
 mean=quad(lambda r:r*physical(n,l,r)**2,0,np.inf,epsabs=2e-11)[0]
 inv=quad(lambda r:physical(n,l,r)**2/r,0,np.inf,epsabs=2e-11)[0]
 print('moment',n,l,mean,inv, 'expected', (3*n*n-l*(l+1))/2,1/n**2)
assert max(worst)<1e-10
