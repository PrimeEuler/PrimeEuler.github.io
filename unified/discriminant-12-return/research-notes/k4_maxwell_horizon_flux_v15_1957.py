import numpy as np
from numpy.polynomial import Polynomial as P
from scipy.linalg import eigh
from scipy.integrate import solve_ivp

def angular(a,w,l,m):
 L=np.arange(max(1,abs(m)),max(1,abs(m))+25,dtype=float); c=a*w
 q=np.sqrt((L[1:]**2-m*m)*(L[1:]**2-1)/(L[1:]**2*(4*L[1:]**2-1)))
 X=np.diag(m/(L*(L+1)))+np.diag(q,1)+np.diag(q,-1)
 return eigh((np.diag(L*(L+1))-2*c*X-c*c*X@X)[:-1,:-1],eigvals_only=True)[l-int(L[0])]
def scatter(a,w,l=1,m=1,outer=100,eps=1e-7,N=9,tol=2e-11):
 rp=1+np.sqrt(1-a*a); rm=2-rp; kh=w-m*a/(2*rp); lam=angular(a,w,l,m)+a*a*w*w-2*a*m*w
 x=P([0,1]); D=1-2*x+a*a*x*x; B=1+a*a*x*x; K=w*B-a*m*x*x
 def pol(k,sg):
  return D*D*k*(k-1)*x*x+2j*sg*w*B*D*k*x-1j*sg*w*x*x*(B.deriv()*D-B*D.deriv())-w*w*B*B+K*K+2j*x*(1-x)*K+(-4j*w*x-lam*x*x)*D
 def seed(sg):
  p=sg; cs=[1+0j]
  for n in range(1,N+1):
   v=sum(cs[j]*pol(p-j,sg).coef[n+1-j] for j in range(n) if n+1-j<len(pol(p-j,sg).coef))
   cs.append(-v/(-2j*sg*w*n))
  r=outer; A=sum(c*r**(p-j) for j,c in enumerate(cs)); Ap=sum(c*(p-j)*r**(p-j-1) for j,c in enumerate(cs)); return [A,Ap+1j*sg*w*(r*r+a*a)/((r-rp)*(r-rm))*A]
 def rhs(r,y):
  d=(r-rp)*(r-rm); k=w*(r*r+a*a)-a*m
  return [y[1],-((k*k+2j*(r-1)*k)/d**2+(-4j*w*r-lam)/d)*y[0]]
 def integ(r0,y):
  sol=solve_ivp(rhs,(r0,10),y,method='DOP853',rtol=tol,atol=tol*.01); assert sol.success; return sol.y[:,-1]
 r=rp+eps; d=(r-rp)*(r-rm); H=integ(r,[d,2*(r-1)-1j*kh*(r*r+a*a)])
 C,Dout=np.linalg.solve(np.column_stack([integ(outer,seed(-1)),integ(outer,seed(1))]),H)
 B2=lam*lam+4*a*m*w-4*a*a*w*w
 Z=B2/(16*w**4)*abs(Dout/C)**2-1
 Hflux=8*rp**3*kh*(kh*kh+((rp-rm)/(4*rp))**2)/w**3/abs(C)**2
 return Z,Hflux,Z+Hflux
if __name__=='__main__':
 for a,w in [(0,.335),(.834,.2),(.99,.335)]:
  for m in [-1,0,1]:
   z,h,e=scatter(a,w,m=m,outer=160,eps=2e-8,tol=5e-13)
   print(a,w,m,z,h,e,flush=True)
   assert abs(e)<2e-6
