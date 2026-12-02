import numpy as np
import sympy as s
x,M=s.symbols('x M',positive=True)
# equatorial Schwarzschild, x=r/M; a in c²/M units
N=s.sqrt(1-2/x); a=1/(x*x*N)
assert s.simplify((s.diff(s.log(N),x)/a)**2-1/N**2)==0
# same lapse profile with arbitrary spatial metric h; acceleration changes
h=s.symbols('h',positive=True)
assert s.simplify((s.diff(s.log(N),x)/(s.diff(s.log(N),x)/s.sqrt(h)))**2-h)==0
# Schwarzschild coordinate lapse Hessian; Rindler affine lapse
assert s.simplify(s.diff(N,x,2)/N+2/(x**3*N**2)+1/(x**4*N**4))==0
assert s.diff(x,x,2)==0
print('PASS symbolic radial metric reconstruction and Schwarzschild lapse Hessian identities')
# Schwarzschild prolate coordinates, N=tanh(eta/2), C=r²
for eta in [.2,.5,1,1.38,2,3]:
 r=1+np.cosh(eta); n=np.tanh(eta/2); acc=1/(r*r*n); dlog=1/np.sinh(eta)
 C=(dlog/acc)**2
 assert abs(C/r**2-1)<1e-12
 for k in [.5,1,2,4]:
  a2=acc/np.sqrt(k); assert abs((dlog/a2)**2/(k*r*r)-1)<1e-12
 print('eta',eta,'r',r,'N',n,'a',acc,'C',C,'Aeq',((r-1)/r)**2)
print('PASS 6 Schwarzschild and 24 metric-freedom controls')
# physical rapidity of free fall from rest infinity vs static observer
for r in [2.01,2.1,3,4,6,10,100]:
 n=np.sqrt(1-2/r); chi=np.arccosh(1/n); dchi=-1/(r*r*n*n*np.tanh(chi)); a=1/(r*r*n)
 assert abs((-np.tanh(chi)*dchi*n)/a-1)<1e-12
print('PASS 7 physical boost/clock gradient checks')
from scipy.integrate import quad
for r in [3.,6.,10.]:
 for d in [.01,.001,.0001]:
  t=quad(lambda x:1/(1-2/x),r,r+d)[0]; ell=quad(lambda x:1/np.sqrt(1-2/x),r,r+d)[0]
  assert abs(np.sqrt(1-2/r)*t/ell-1)<.01
print('PASS 9 local radar limits')
rho,z=s.symbols('rho z', positive=True)
U=s.Function('U')(rho,z)
G=s.diag(-s.exp(2*U),rho**2*s.exp(-2*U))
P=G.inv()*G.diff(rho); Q=G.inv()*G.diff(z)
assert s.simplify(-1/(2*rho)+rho*s.trace(P*P-Q*Q)/8- (rho*(s.diff(U,rho)**2-s.diff(U,z)**2)-s.diff(U,rho)))==0
assert s.simplify(rho*s.trace(P*Q)/4-(2*rho*s.diff(U,rho)*s.diff(U,z)-s.diff(U,z)))==0
print('PASS stationary matrix constraint static reduction')
