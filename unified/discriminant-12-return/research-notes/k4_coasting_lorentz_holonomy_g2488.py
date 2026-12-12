import sympy as s
import numpy as np
from scipy.linalg import expm
# orthogonal spatial boosts, spin lift in SL(2,R)
a,b=s.symbols('a b',real=True)
A=s.diag(s.exp(a/2),s.exp(-a/2))
B=s.Matrix([[s.cosh(b/2),s.sinh(b/2)],[s.sinh(b/2),s.cosh(b/2)]])
W=A*B*A.inv()*B.inv()
t=s.trace(W)
assert s.simplify(s.expand_trig(t-(2-4*s.sinh(a/2)**2*s.sinh(b/2)**2)).rewrite(s.exp))==0
Kx=np.array([[0,1,0],[1,0,0],[0,0,0.]])
Ky=np.array([[0,0,1],[0,0,0],[1,0,0.]])
eta=np.diag([-1.,1.,1.]); n=0; err=0
for x in (.01,.1,.25,.5,1,2,3):
 for y in (.01,.1,.25,.5,1,2,3):
  U=expm(x*Kx)@expm(y*Ky)@expm(-x*Kx)@expm(-y*Ky)
  z=np.sinh(x/2)**2*np.sinh(y/2)**2
  expected=(2-4*z)**2-1
  assert np.allclose(U.T@eta@U,eta,atol=1e-7)
  err=max(err,abs(np.trace(U)-expected)); assert np.isclose(np.trace(U),expected,atol=1e-7)
  n+=1
print('PASS',n,'Lorentz loop controls; max trace residual',err)
for x in (.25,.5,1):
 z=np.sinh(x/2)**4
 print(x,z,2*np.arccos(1-2*z))
