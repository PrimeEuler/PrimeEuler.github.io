import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
r=s.symbols('r', positive=True); A=s.Function('A')(r); F=s.Function('F')(r); P=s.diff(A,r)/(2*A)
D=F*P/r-s.diff(F,r)/(2*r)
assert s.simplify(2*D-F/r*(s.diff(A,r)/A-s.diff(F,r)/F))==0
# Independent coordinate Ricci contraction for radial null vector
x=s.symbols('t r theta phi'); t,rr,th,ph=x
AA=A.subs(r,rr); FF=F.subs(r,rr); g=s.diag(-AA,1/FF,rr**2,rr**2*s.sin(th)**2); gi=g.inv(); I=range(4)
G=[[[s.simplify(sum(gi[a,d]*(s.diff(g[d,b],x[c])+s.diff(g[d,c],x[b])-s.diff(g[b,c],x[d]))/2 for d in I)) for c in I] for b in I] for a in I]
def ric(b,c): return s.simplify(sum(s.diff(G[a][b][c],x[a])-s.diff(G[a][b][a],x[c])+sum(G[a][a][d]*G[d][b][c]-G[a][c][d]*G[d][b][a] for d in I) for a in I))
assert s.simplify((ric(0,0)/AA+FF*ric(1,1)).subs(rr,r)-2*D)==0
print('2 symbolic assertions passed')
# Synthetic families: RN, independent lapse deformation, independent radial deformation, both
rng=np.random.default_rng(1995)
for a,b in [(0,0),(.4,0),(0,.6),(.4,.6)]:
 def af(r): return (1-2/r+.25/r**2)*np.exp(a/r)
 def ff(r): return (1-2/r+.25/r**2)*np.exp(b/r)
 for L in [2.,4.,6.]:
  def rhs(t,y):
   r,p=y; return [-np.sqrt(ff(r)*(1/af(r)-L*L/r**2)),L/r**2]
  sol=solve_ivp(rhs,[0,2],[8,0],rtol=1e-12,atol=1e-14,dense_output=True,method='DOP853'); assert sol.success
  def obs(t):
   r,p=sol.sol(t); clock=np.sqrt(af(r)); angle=np.arcsin(L*clock/r); return r,p,clock,angle
  r0,p0,c0,al0=obs(0); r,p,c,al=obs(1); ratio=c/c0*np.sin(al0)/np.sin(al)
  assert abs(ratio-r/r0)<1e-12
  errs=[]
  for h in [.02,.01,.005]:
   _,pp,cp,ap=obs(1+h); _,pm,cm,am=obs(1-h)
   grad=(np.log(cp/np.sin(ap))-np.log(cm/np.sin(am)))/(pp-pm)
   recovered=(np.tan(al)*grad)**2; errs.append(abs(recovered/ff(r)-1))
  print(a,b,L,'ratio error',abs(ratio-r/r0),'F errors',errs,'AB',af(r)/ff(r))
  assert errs[-1]<1e-5
print('12 trajectories / 36 gradient estimates passed finest-window threshold')
# Last trajectory: independent fractional clock noise and absolute angle noise (radians).
for noise in [1e-8,1e-6,1e-4]:
 for h in [.02,.005]:
  _,pp,cp,ap=obs(1+h); _,pm,cm,am=obs(1-h)
  n=rng.normal(0,noise,(2000,5))
  grad=(np.log(cp*(1+n[:,0])/np.sin(ap+n[:,1]))-np.log(cm*(1+n[:,2])/np.sin(am+n[:,3])))/(pp-pm)
  e=np.abs((np.tan(al+n[:,4])*grad)**2/ff(r)-1)
  print('noise',noise,'h',h,'median,p95',np.quantile(e,[.5,.95]))
