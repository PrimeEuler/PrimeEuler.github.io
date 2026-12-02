import numpy as np
from scipy.linalg import eigh
from scipy.integrate import solve_ivp
from scipy.special import obl_cv

def angular(s,m,c,N):
 l=np.arange(max(abs(s),abs(m)),max(abs(s),abs(m))+N+1,dtype=float)
 d=np.divide(-m*s,l*(l+1),out=np.zeros_like(l),where=l>0)
 q=np.sqrt(((l[1:]**2-m*m)*(l[1:]**2-s*s))/(l[1:]**2*(4*l[1:]**2-1)))
 X=np.diag(d)+np.diag(q,1)+np.diag(q,-1)
 A=np.diag(l*(l+1)-s*(s+1))+2*c*s*X-c*c*X@X
 return eigh(A[:-1,:-1],eigvals_only=True)
errs=[]; slopes=[]
for m in [-2,-1,0,1,2]:
 for c in [0,.2,.5,1]:
  a=angular(-1,m,c,20)[:3]; b=angular(1,m,c,28)[:3]
  errs.append(np.max(abs(a-b-2)))
  assert np.max(abs(a-angular(-1,m,c,28)[:3]))<1e-10
  assert np.max(abs(a-angular(-1,-m,-c,28)[:3]))<1e-10
 for i,l in enumerate(range(max(1,abs(m)),max(1,abs(m))+3)):
  d=(angular(-1,m,1e-5,20)[i]-angular(-1,m,-1e-5,20)[i])/2e-5
  slopes.append(abs(d+2*m/(l*(l+1))))
assert max(errs)<1e-10 and max(slopes)<1e-8
print('angular 20 cases x 3 eigenvalues; spin symmetry max',max(errs),'slope max',max(slopes))
for c in [0,.4,.8]: print('m=1 s=-1 c=',c,'A=',angular(-1,1,c,24)[:3])
def scatter(l,w,outer):
 L=l*(l+1); eps=1e-7; match=10.
 def rhs(r,y):
  f=1-2/r; return [y[1]/f,(f*L/r**2-w*w)*y[0]/f]
 def integ(a,b,y):
  z=solve_ivp(rhs,(a,b),y,method='DOP853',rtol=2e-10,atol=2e-11); assert z.success; return z.y[:,-1]
 H=integ(2+eps,match,[1+0j,-1j*w]); v=1+1j*L/(2*w*outer); dv=1j*w*v-(1-2/outer)*1j*L/(2*w*outer**2); norm=np.sqrt(w/np.imag(v.conjugate()*dv)); O=integ(outer,match,[v*norm,dv*norm]); inc,out=np.linalg.solve(np.column_stack([O.conjugate(),O]),H); R=abs(out/inc)**2; T=1/abs(inc)**2; return R,T,abs(R+T-1)
for l in [1,2]:
 for w in [.1,.3,.5]:
  a=scatter(l,w,300); b=scatter(l,w,600); assert b[2]<1e-7 and abs(a[1]-b[1])<1e-5 and 0<b[1]<1
  print('EM',l,w,'R,T,residual',b,'cutoff delta',abs(a[1]-b[1]))
