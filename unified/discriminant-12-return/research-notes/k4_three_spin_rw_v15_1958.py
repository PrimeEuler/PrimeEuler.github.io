import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar

def V(r,s,l):return (1-2/r)*(l*(l+1)/r**2+2*(1-s*s)/r**3)
def scatter(s,l,w,outer=200,eps=1e-7):
 L=l*(l+1)
 def rhs(r,y):
  f=1-2/r;return [y[1]/f,(V(r,s,l)-w*w)*y[0]/f]
 def run(a,y):
  z=solve_ivp(rhs,(a,10),y,method='DOP853',rtol=1e-10,atol=1e-12);assert z.success;return z.y[:,-1]
 H=run(2+eps,[1+0j,-1j*w]);u=1+1j*L/(2*w*outer);v=1j*w*u-(1-2/outer)*1j*L/(2*w*outer**2); n=np.sqrt(w/np.imag(u.conjugate()*v));O=run(outer,[u*n,v*n]);C,D=np.linalg.solve(np.column_stack([O.conjugate(),O]),H);T=1/abs(C)**2;R=abs(D/C)**2;assert abs(T+R-1)<1e-7;return T
if __name__=='__main__':
 for s in range(3):
  p=minimize_scalar(lambda r:-V(r,s,2),bounds=(2,5),method='bounded');print('peak',s,p.x,-p.fun,flush=True)
 for w in [.2,.335,.5]:
  for s in range(3):
   a=scatter(s,2,w);b=scatter(s,2,w,400,2e-8);assert abs(a-b)<2e-5;print('scatter',w,s,b,abs(a-b),flush=True)
 for r in np.linspace(2.01,30,100):
  assert abs((V(r,2,2)-V(r,1,2))-3*(V(r,1,2)-V(r,0,2)))<1e-14
 print('PASS 100 spin-difference identities; 18 matched scattering runs')
