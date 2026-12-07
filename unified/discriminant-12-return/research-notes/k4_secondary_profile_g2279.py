import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from scipy.linalg import eig
from scipy.optimize import minimize_scalar
kx,kz,l,X,Z=s.symbols('kx kz l X Z',positive=True)
V=(kx*X**2+kz*Z**2)/2+l*X*Z
assert s.simplify(V.subs(Z,-l*X/kz)-(kx-l*l/kz)*X*X/2)==0
# Frequency dependent elimination: dynamic axial response, not static Schur complement.
w=s.symbols('w',real=True)
assert s.simplify((kx-w*w)*(kz-w*w)-l*l-(kz-w*w)*(kx-w*w-l*l/(kz-w*w)))==0
J=np.array([[0.,-1,0],[1,0,0],[0,0,0]])
for e,d in [(.2,.25),(.1,.25),(.05,.25),(.1,.125),(.1,.375)]:
 O=1-d*e*e
 K=np.eye(3)+O*O*J@J+np.array([[0,0,e],[0,0,0],[e,0,0]])
 B=np.block([[np.zeros((3,3)),np.eye(3)],[-K,-2*O*J]])
 val,W=eig(B); v=W[:,val.real.argmax()].real; v*=e*1e-3/np.linalg.norm(v[:2]); x=v[:3]; p=v[3:]+O*J@x
 L0=np.cross(x,p)[2]; jt=O+L0
 def rhs(t,v):
  x,p=v[:3],v[3:]; om=jt-np.cross(x,p)[2]
  return np.r_[p-om*J@x,-x-e*np.array([x[2],0,x[0]])-om*J@p]
 sol=solve_ivp(rhs,[0,40/e**2],np.r_[x,p],method='DOP853',rtol=2e-10,atol=2e-12,max_step=2,dense_output=True)
 assert sol.success
 def L(t):
  v=sol.sol(t);return v[0]*v[4]-v[1]*v[3]-L0
 t=np.linspace(0,40/e**2,4001); a=L(t); i=np.argmax(a)
 fit=minimize_scalar(lambda t:-L(t),bounds=(t[i-1],t[i+1]),method='bounded'); A=2*d; C=1-A; b=np.sqrt(A*C); u=np.linspace(-2,2,401); tt=fit.x+u/(b*e*e)
 assert tt.min()>=0 and tt.max()<=t[-1]
 pred=2*A*C/(A-C+np.cosh(u)); obs=L(tt)/e**2
 err=np.sqrt(np.mean((obs-pred)**2))/C
 print(e,d,'peak',-fit.fun/e**2,'profile NRMSE',err,'center',fit.x,flush=True)
