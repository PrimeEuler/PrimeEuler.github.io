import sympy as s
import numpy as np
from scipy.linalg import expm
x,y,mu=s.symbols('x y mu',real=True); P=x*x+y*y
T=mu*(1+P)/(1-P); U=2*mu*x/(1-P); V=2*mu*y/(1-P)
assert s.factor(T*T-U*U-V*V)==mu*mu
assert s.cancel((U+s.I*V)/(T+mu))==x+s.I*y
R,X=s.symbols('R X',real=True)
assert s.simplify(1-((R-1)**2+X**2)/((R+1)**2+X**2)-4*R/((R+1)**2+X**2))==0
err=0.; n=0
for r in [0,.01,.1,.5,1,2]:
 for phi in [0,.3,1.2,3.]:
  g=np.exp(1j*phi); K=np.array([[0,g],[g.conjugate(),0]])
  B=expm(r*K); A=np.array([[np.cosh(r),g*np.sinh(r)],[g.conjugate()*np.sinh(r),np.cosh(r)]])
  J=np.diag([1,-1]); err=max(err,np.max(abs(B-A)),np.max(abs(B.conj().T@J@B-J)))
  assert np.max(abs(B-A))<1e-12
  assert np.max(abs(B.conj().T@J@B-J))<1e-12
  assert abs(abs(B[0,0])**2-abs(B[0,1])**2-1)<1e-12
  n+=1
print('PASS signed Cayley shell, impedance sign,',n,'Bogoliubov matrix checks; max error',err)
for r in [.1,.5,1,2]:
 G=np.cosh(r)**2; P=G; m=.5
 print('r',r,'gain',G,'idler',G-1,'active T',m*(1+P)/(1-P),'passive squeeze disk',np.tanh(r)**2)
a=.834; w=.551; oh=a/(2*(1+np.sqrt(1-a*a)))
print('user Kerr threshold',2*oh,'signed energy',w*(w-2*oh))
