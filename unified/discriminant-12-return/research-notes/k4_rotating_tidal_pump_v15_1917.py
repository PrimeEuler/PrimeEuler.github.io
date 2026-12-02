import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
l,O,w,h=s.symbols('l O w h', real=True)
J=s.Matrix([[0,-1],[1,0]]); D=s.diag(1,-1)
M=(l*l+w*w-O*O)*s.eye(2)+2*O*l*J+h*D
assert s.expand(M.det()-(l**4+2*(w*w+O*O)*l*l+(w*w-O*O)**2-h*h))==0
err=0; count=0
for O in [.5,.9,1.,1.05,1.5]:
 for h in [.025,.1,.3]:
  for sign in [-1,1]:
   a=sign*O; T=np.pi/O
   def rhs(t,y):
    c=np.cos(2*a*t); z=np.sin(2*a*t)
    K=np.eye(2)+h*np.array([[c,z],[z,-c]])
    G=np.block([[np.zeros((2,2)),np.eye(2)],[-K,np.zeros((2,2))]])
    return (G@y.reshape(4,4)).ravel()
   F=solve_ivp(rhs,[0,T],np.eye(4).ravel(),rtol=1e-11,atol=1e-12).y[:,-1].reshape(4,4)
   rate=np.log(abs(eigvals(F))).max()/T
   pred=np.sqrt(complex(-1-O*O+np.sqrt(4*O*O+h*h))).real
   err=max(err,abs(rate-pred)); assert abs(rate-pred)<1e-8
   assert abs(np.linalg.det(F)-1)<1e-8; count+=1
print('PASS symbolic characteristic polynomial; lab Floquet comparisons',count,'max error',err)
O=1.; h=.025
for sign in [-1,1]:
 def rhs(t,y):
  q=y[:2]; v=y[2:4]; a=sign*O
  c=np.cos(2*a*t); z=np.sin(2*a*t)
  K=np.eye(2)+h*np.array([[c,z],[z,-c]])
  Kdot=2*a*h*np.array([[-z,c],[c,z]])
  f=-K@q; torque=q[0]*f[1]-q[1]*f[0]; power=.5*q@Kdot@q
  assert abs(power-a*torque)<1e-12
  return np.r_[v,f,power,torque]
 for direction in [-1,1]:
  y0=np.array([1.,0.,0.,float(direction),0.,0.]); t=40*np.pi
  sol=solve_ivp(rhs,[0,t],y0,rtol=1e-10,atol=1e-12).y[:,-1]
  q=sol[:2]; v=sol[2:4]; K=np.eye(2)+h*np.diag([1.,-1.])
  E=.5*(v@v+q@K@q); E0=1+h/2
  L=q[0]*v[1]-q[1]*v[0]
  assert abs(E-E0-sol[4])<1e-6; assert abs(L-direction-sol[5])<1e-6
  print('pump',sign,'initial rotation',direction,'energy ratio',E/E0,'work',sol[4],'torque integral',sol[5])
print('PASS exact torque-work balance, four trajectories')
for alpha in [.0001,.001,.01]:
 k=h/2
 print('chirp angular detuning slope',alpha,'local integrated growth',np.pi*k*k/(2*alpha))
print('selected separation',.57**-1.5,'phase',2*221%360)
