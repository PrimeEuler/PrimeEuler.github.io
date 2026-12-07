import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eig
import sympy as s
# dimensionless omega0=M=I=1. e=epsilon; d=(1-Omega0)/e^2.
# reduced slow Hamiltonian in rotating coordinates: e^2/2[(2d-1)X^2+2d Y^2]+(X^2+Y^2)^2/2
# X,Y physical rotating transverse coordinates (not canonical; bracket 1/2 up to sign).
# scaled q=X/e, r=Y/e, tau=e^2 t, Lz/e^2~q^2+r^2.
# negative stiffness along X, growth e^2 sqrt(d(1/2-d)).
def run(e,d):
 O=1-d*e*e
 J=np.array([[0.,-1,0],[1,0,0],[0,0,0]])
 K=np.eye(3)+O*O*J@J+np.array([[0,0,e],[0,0,0],[e,0,0]])
 B=np.block([[np.zeros((3,3)),np.eye(3)],[-K,-2*O*J]])
 val,V=eig(B); i=val.real.argmax(); rate=val[i].real
 v=V[:,i].real; v*=e*1e-3/np.linalg.norm(v[:2]); x=v[:3]; p=v[3:]+O*J@x
 # integrate autonomous rotating frame with Jtotal fixed; velocities are inertial momentum components in rotating basis
 Jtot=O+np.cross(x,p)[2]
 def rhs(t,v):
  x=v[:3]; p=v[3:]; L=np.cross(x,p)[2]; om=Jtot-L
  return np.r_[p-om*J@x,-x-e*np.array([x[2],0,x[0]])-om*J@p]
 t=np.linspace(0,40/e**2,4001)
 sol=solve_ivp(rhs,[0,t[-1]],np.r_[x,p],t_eval=t,method='DOP853',rtol=2e-10,atol=2e-12,max_step=2)
 assert sol.success
 x,p=sol.y[:3],sol.y[3:]; L=x[0]*p[1]-x[1]*p[0]; P=Jtot-L
 H=(np.sum(x*x+p*p,axis=0)+P*P)/2+e*x[0]*x[2]
 peak=np.max(L-L[0])/e**2
 print(f'e={e} d={d} growth/e2={rate/e**2:.9f} pred={np.sqrt(d*(.5-d)):.9f} peak/e2={peak:.9f} predpeak={1-2*d:.9f} drift={np.max(abs(H-H[0])):.3g}',flush=True)
 assert np.max(abs(H-H[0]))<1e-8
 return peak
if __name__=='__main__':
 for e,d in [(.2,.25),(.1,.25),(.05,.25),(.1,.125),(.1,.375)]: run(e,d)
