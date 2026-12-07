import numpy as np
import sympy as s
from scipy.optimize import root, brentq
from scipy.linalg import eigh
x,y,I,d=s.symbols('gs gp I delta',positive=True)
G=x*x+y*y
M=s.Matrix([[d-I*y*y,-I*x*y],[-I*x*y,-I*(x*x+4*y*y)]])
B=s.Matrix([x,y])/s.sqrt(G); D=s.Matrix([y,-x])/s.sqrt(G)
assert s.simplify((B.T*M*D)[0]-x*y*(2*I+d/G))==0
assert s.simplify(M[0,0]-M[1,1]-d-I*(x*x+3*y*y))==0

def full(I,g,h,det,nmax):
 st=[(0,0),(1,0),(0,1)]+[(r,n) for n in range(nmax+1) for r in (0,1) if r+n>=2]; ix={v:i for i,v in enumerate(st)}
 H=np.zeros((len(st),len(st)))
 for i,(r,n) in enumerate(st):
  N=r+n; H[i,i]=N*(N-1)/(2*I)+det*r
  for dest,c in [((1,n),g)]*(r==0)+[((r,n+1),h*(n+1))]*(n<nmax):
   k=ix[dest]; H[i,k]=H[k,i]=c
 return H

def test(I,g,nmax):
 B=np.array([1.,1.])/np.sqrt(2); D=np.array([1.,-1.])/np.sqrt(2)
 def F(E,d):
  H=full(I,g,g,d,nmax); W=H[1:3,3:]; Q=H[3:,3:]
  return H[1:3,1:3]+W@np.linalg.solve(E*np.eye(len(Q))-Q,W.T)
 def eq(v):
  E,d=v; A=F(E,d); return [B@A@D,E-D@A@D]
 # equal amplitudes => diagonal equality iff BD=0, for any symmetric A
 sol=root(eq,[-4*I*g*g,-4*I*g*g],tol=1e-10)
 assert np.linalg.norm(eq(sol.x))<1e-12
 E,d=sol.x; H=full(I,g,g,d,nmax); vals,vec=eigh(H); k=np.argmin(abs(vals-E)); v=vec[:,k]
 assert abs(vals[k]-E)<1e-11 and abs(v[0])<1e-9
 # leading-order setting: eigenvector closest to D
 H0=full(I,g,g,-4*I*g*g,nmax); ev,vs=eigh(H0); k0=np.argmax(abs(D@vs[1:3,:])**2)
 return d,E,abs(v[0])**2,np.sum(v[3:]**2),abs(vs[0,k0])**2
if __name__=='__main__':
 for g in [.04,.02,.01,.005]:
  a=test(2,g,16); b=test(2,g,24); assert np.max(abs(np.array(a)-b))<1e-10
  print(g,'det,E,vac,tail,leading_vac',*a,'relative det correction',a[0]/(-8*g*g)-1)
 print('PASS')
