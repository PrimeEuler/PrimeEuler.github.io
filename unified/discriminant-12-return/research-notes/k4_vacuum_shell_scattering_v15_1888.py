import numpy as np
from scipy.integrate import solve_ivp
from math import sin, sinh, pi, sqrt
# dimensionless scalar Helmholtz: psi'' + (k² - V) psi = 0
# exterior V=0; slab V=V0, thickness L. Equal exterior flux normalization.
def transmission(k,L,V):
    z=k*k-V
    f=L if abs(z)<1e-12 else sin(sqrt(z)*L)/sqrt(z) if z>0 else sinh(sqrt(-z)*L)/sqrt(-z)
    return 1/(1+V*V*f*f/(4*k*k))
def numerical(k,L,V):
    def ode(x,y): return [y[1],(V-k*k)*y[0],y[3],(V-k*k)*y[2]]
    a,b,c,d=solve_ivp(ode,[0,L],[1,0,0,1],rtol=1e-11,atol=1e-12).y[:,-1]
    M=np.array([[a,c],[b,d]])
    incoming=np.array([1,1j*k]); reflected=np.array([1,-1j*k]); outgoing=incoming*np.exp(1j*k*L)
    rr,tt=np.linalg.solve(np.column_stack([M@reflected,-outgoing]),-M@incoming)
    assert abs(abs(rr)**2+abs(tt)**2-1)<1e-8
    return abs(tt)**2
count=0; err=0
for L in [.25,.65,1,2]:
 for V in [0,1,4,9]:
  for k in [.2,.5,1,2,3,5,9]:
   a=transmission(k,L,V); b=numerical(k,L,V); err=max(err,abs(a-b)); assert abs(a-b)<1e-8; count+=1
print('PASS',count,'analytic/ODE scattering cases; maximum transmission error',err)
L=.65; V=4
for k in [.5,1,2,3,2*pi/.7,10]: print('k',k,'lambda',2*pi/k,'T',transmission(k,L,V))
print('user setting lambda=.7 L=.65: Dirichlet mode index',2*L/.7,'gap threshold lambda',2*pi/sqrt(V))
print('opaque limit',transmission(1,.65,10000))
