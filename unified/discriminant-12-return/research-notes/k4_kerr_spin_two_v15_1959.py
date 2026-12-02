import numpy as np
from numpy.polynomial import Polynomial as P
from scipy.linalg import eigh
from scipy.integrate import solve_ivp

def angular(a,w,l,m):
 L=np.arange(max(2,abs(m)),max(2,abs(m))+25,dtype=float); c=a*w
 q=np.sqrt((L[1:]**2-m*m)*(L[1:]**2-4)/(L[1:]**2*(4*L[1:]**2-1)))
 X=np.diag(2*m/(L*(L+1)))+np.diag(q,1)+np.diag(q,-1)
 return eigh((np.diag(L*(L+1)-2)-4*c*X-c*c*X@X)[:-1,:-1],eigvals_only=True)[l-int(L[0])]

def scatter(a,w,l=2,m=2,outer=35,eps=1e-7,N=15,tol=2e-11):
 rp=1+np.sqrt(1-a*a); rm=2-rp; kh=w-m*a/(2*rp); lam=angular(a,w,l,m)+a*a*w*w-2*a*m*w
 x=P([0,1]); D=1-2*x+a*a*x*x; B=1+a*a*x*x; K=w*B-a*m*x*x
 def pol(k,sg):
  return D*D*k*(k-1)*x*x+2j*sg*w*B*D*k*x-1j*sg*w*x*x*(B.deriv()*D-B*D.deriv())-w*w*B*B+K*K+4j*x*(1-x)*K+(-8j*w*x-lam*x*x)*D-2*x*(1-x)*D*k*x-2j*sg*w*x*(1-x)*B
 def seed(sg):
  p=1+2*sg; cs=[1+0j]
  for n in range(1,N+1):
   v=sum(cs[j]*pol(p-j,sg).coef[n+1-j] for j in range(n) if n+1-j<len(pol(p-j,sg).coef))
   cs.append(-v/(-2j*sg*w*n))
  r=outer; A=sum(c*r**(p-j) for j,c in enumerate(cs)); Ap=sum(c*(p-j)*r**(p-j-1) for j,c in enumerate(cs)); return [A,Ap+1j*sg*w*(r*r+a*a)/((r-rp)*(r-rm))*A]
 def rhs(r,y):
  d=(r-rp)*(r-rm); k=w*(r*r+a*a)-a*m
  return [y[1],2*(r-1)/d*y[1]-((k*k+4j*(r-1)*k)/d**2+(-8j*w*r-lam)/d)*y[0]]
 def integ(r0,y):
  sol=solve_ivp(rhs,(r0,10),y,method='DOP853',rtol=tol,atol=tol*.01); assert sol.success; return sol.y[:,-1]
 r=rp+eps; d=(r-rp)*(r-rm); H=integ(r,[d*d,d*(4*(r-1)-1j*kh*(r*r+a*a))])
 C,Dout=np.linalg.solve(np.column_stack([integ(outer,seed(-1)),integ(outer,seed(1))]),H)
 c=a*w; q=m-c
 B2=lam**2*(lam+2)**2+8*c*q*lam*(5*lam+6)+48*c*c*(2*lam+3*q*q)+144*w*w
 Z=B2/(256*w**8)*abs(Dout/C)**2-1
 e=(rp-rm)/(8*rp)
 H=(2*rp)**5*kh*(kh*kh+4*e*e)*(kh*kh+16*e*e)/w**5/abs(C)**2
 return Z,H,Z+H

if __name__=='__main__':
 from importlib.util import spec_from_file_location, module_from_spec
 from pathlib import Path
 p=Path(__file__).with_name('k4_three_spin_rw_v15_1958.py')
 spec=spec_from_file_location('rw_control',p); mod=module_from_spec(spec); spec.loader.exec_module(mod); rw=mod.scatter
 for w in [.2,.335,.5]:
  ref=rw(2,2,w,400,2e-8)
  for outer,N in [(35,15),(60,20),(80,24)]:
   z,h,e=scatter(0,w,outer=outer,N=N,eps=2e-8,tol=2e-13); print('control',w,outer,N,z,h,e,'RW delta',z+ref,flush=True)
 for a,w in [(.834,.4),(.99,.4),(.99,.8),(.99,.9)]:
  for outer,N in [(35,15),(45,18)]:
   z,h,e=scatter(a,w,outer=outer,N=N,eps=2e-8,tol=2e-13); print('rotating',a,w,outer,N,z,h,e,flush=True)
