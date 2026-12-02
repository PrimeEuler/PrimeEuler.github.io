import numpy as np
import sympy as S
from scipy.linalg import eigh
from importlib.util import spec_from_file_location, module_from_spec
from pathlib import Path
p0=Path(__file__).with_name('k4_maxwell_horizon_flux_v15_1957.py')
spec=spec_from_file_location('maxwell_control',p0); mod=module_from_spec(spec); spec.loader.exec_module(mod); scatter=mod.scatter

def eig(s,c,l=2,m=2,N=30):
 L=np.arange(max(abs(s),abs(m)),max(abs(s),abs(m))+N+1,dtype=float)
 q=np.sqrt((L[1:]**2-m*m)*(L[1:]**2-s*s)/(L[1:]**2*(4*L[1:]**2-1)))
 X=np.diag(-m*s/(L*(L+1)))+np.diag(q,1)+np.diag(q,-1)
 A=np.diag(L*(L+1)-s*(s+1))+2*c*s*X-c*c*X@X
 return eigh(A[:-1,:-1],eigvals_only=True)[l-int(L[0])]
s=S.symbols('s',real=True)
b=-s*s/9-(9-s*s)/63*(1+2*s*s/3)
print('second order', [b.subs(s,j) for j in range(3)], 'residual',S.simplify(b.subs(s,2)-4*b.subs(s,1)+3*b.subs(s,0)),flush=True)
for j in [0,1,2]:
 h=.0002; v=(eig(-j,h)+eig(-j,-h)-2*eig(-j,0))/(2*h*h)
 assert abs(v-float(b.subs(s,j)))<1e-5
for c in [.001,.01,.1,.396,.792,1.]:
 shifts=[eig(-j,c)-eig(-j,0) for j in range(3)]
 d=shifts[2]-4*shifts[1]+3*shifts[0]
 print('angular',c,'shifts',shifts,'ratio',(shifts[2]-shifts[0])/(shifts[1]-shifts[0]),'defect',d,flush=True)
r,a,w,m,x=S.symbols('r a w m x',real=True); D=r*r-2*r+a*a; K=w*(r*r+a*a)-a*m; c=a*w
u=S.Function('u')(r)
p=-s*S.diff(D,r)/(2*D)
rad=D*(S.diff(u,r,2)+2*p*S.diff(u,r)+(S.diff(p,r)+p*p)*u)+(s+1)*S.diff(D,r)*(S.diff(u,r)+p*u)+(K*K/D-2*S.I*s*(r-1)*K/D+4*S.I*s*w*r)*u
rad0=D*S.diff(u,r,2)+S.diff(D,r)*S.diff(u,r)+K*K/D*u
assert S.simplify(rad-rad0-(-s-s*s*(r-1)**2/D+S.I*s*(4*w*r-2*(r-1)*K/D))*u)==0
F=-s-s*s*(r-1)**2/D+S.I*s*(4*w*r-2*(r-1)*K/D)-((m+s*x)**2-m*m)/(1-x*x)+s-2*c*s*x
Q=(r-1)**2/D+x*x/(1-x*x)
assert S.simplify((F+F.subs(s,-s))/2+s*s*Q)==0
assert S.simplify(Q-(1/(1-x*x)+(1-a*a)/D))==0
print('PASS symbolic full expression even spin coefficient Q',flush=True)
for w in [.4,.8]:
 for outer in [100,160]:
  z,h,e=scatter(.99,w,l=2,m=2,outer=outer,eps=2e-8,tol=5e-13)
  print('EM matched',w,outer,z,h,e,flush=True);assert abs(e)<2e-6
