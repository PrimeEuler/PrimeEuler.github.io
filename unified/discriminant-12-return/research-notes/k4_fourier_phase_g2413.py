import numpy as np
from scipy.integrate import solve_ivp
from k4_even_phase_recovery_g2410 import clocks,w,n,r,b,rhs,f,run

def coeff(name):
 S=np.cos(np.outer(n,clocks[name]))@w
 return 2*(S-(-1.)**n)/(np.pi*n)*np.exp(-.5*(n*.04)**2)

def floquet(C,rr):
 def fun(t,y):
  F,_=f(2*t,C); return (np.array([[0,rr],[-rr*(1+b*F),0]])@y.reshape(2,2)).ravel()
 M=solve_ivp(fun,(0,np.pi),np.eye(2).ravel(),rtol=2e-12,atol=2e-14,method='DOP853',max_step=.02).y[:,-1].reshape(2,2)
 assert abs(np.linalg.det(M)-1)<1e-9
 v,U=np.linalg.eig(M); i=np.argmax(abs(v)); assert abs(v[i])>1
 a=U[:,i].real; return np.arctan2(-a[1],a[0])%np.pi,np.log(abs(v[i]))/np.pi
if __name__=='__main__':
 np.set_printoptions(precision=12)
 for name in clocks:
  C=coeff(name); assert np.all(C[::2]>=-1e-14) and np.all(C[1::2]<=1e-14)
  fl=np.array([floquet(C,rr) for rr in r]); print(name,'Floquet degrees',fl[:,0]*180/np.pi,'mu',fl[:,1],flush=True)
  a=run(name,np.pi/2,.04,2e-10); z=run(name,np.pi/2,.04,2e-12); assert max(abs(a[:7]-z[:7]))<2e-6
  print(name,'90',z,flush=True)
 print('PASS')
