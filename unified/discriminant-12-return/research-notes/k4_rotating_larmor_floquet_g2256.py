import sympy as s
import numpy as np
from scipy.linalg import eigvals
from scipy.integrate import solve_ivp
x,k,O,q=s.symbols('x k O q',real=True)
J=s.Matrix([[0,-1,0],[1,0,0],[0,0,0]])
Q=s.Matrix([[0,0,q],[0,0,0],[q,0,0]])
M=x*x*s.eye(3)+2*O*x*J+k*s.eye(3)+O**2*J*J+Q
P=(x*x+k)*((x*x+k-O**2)**2+4*O**2*x*x)-q*q*(x*x+k-O**2)
assert s.expand(M.det()-P)==0
assert s.factor(P.subs({k:1,O:2,q:0}))==(x*x+1)**2*(x*x+9)
phi=s.symbols('phi',real=True); R=s.Matrix([[s.cos(phi),-s.sin(phi),0],[s.sin(phi),s.cos(phi),0],[0,0,1]])
T=R*Q*R.T
assert s.trigsimp(s.trace(T*T))==2*q*q and T.det()==0
Z=s.diag(1,1,0); assert Z*T*Z==s.zeros(3)
# Station tensor from v15.2122: rotate about x, not z, with fixed norm only on fixed m.
for m in range(-10,11):
 S=np.array([[0,1,2*m],[1,0,0],[2*m,0,0]],float)/8
 lam=np.sqrt(1+4*m*m)/8
 assert np.max(abs(np.linalg.eigvalsh(S)-[-lam,0,lam]))<1e-12
J=np.array(J,float)
def growth(o,g):
 Q=np.array([[0,0,g],[0,0,0],[g,0,0]])
 B=np.block([[np.zeros((3,3)),np.eye(3)],[-np.eye(3)-o*o*J@J-Q,-2*o*J]])
 return max(eigvals(B).real)
for g in [.01,.025,.05,.1]:
 rate=growth(2,g); print('g',g,'growth',rate,'leading',g/(2*np.sqrt(2)))
# independent inertial-frame monodromy
for o,g in [(2,.05),(0.9,.05),(1.9,.05),(2.1,.05)]:
 period=2*np.pi/o
 def rhs(t,v):
  c=np.cos(o*t); z=np.sin(o*t); Q=g*np.array([[0,0,c],[0,0,z],[c,z,0]])
  B=np.block([[np.zeros((3,3)),np.eye(3)],[-np.eye(3)-Q,np.zeros((3,3))]])
  return (B@v.reshape(6,6)).ravel()
 U=solve_ivp(rhs,[0,period],np.eye(6).ravel(),rtol=1e-11,atol=1e-13).y[:,-1].reshape(6,6)
 rate=np.log(max(abs(eigvals(U))))/period; ref=growth(o,g)
 assert abs(rate-ref)<1e-9
 print('Floquet',o,g,rate,ref,'det',np.linalg.det(U))
