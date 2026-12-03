import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
n,k,mu=s.symbols('n k mu',positive=True)
v=s.symbols('v',real=True)
g=s.diag((n+k)/(4*n),(n+k)/(4*k)); q=[n,k]; gi=g.inv()
G=[[[s.simplify(sum(gi[i,l]*(s.diff(g[l,j],q[m])+s.diff(g[l,m],q[j])-s.diff(g[j,m],q[l]))/2 for l in range(2))) for m in range(2)] for j in range(2)] for i in range(2)]
assert s.simplify(G[1][0][0]+k/(2*n*(n+k)))==0
U=-2*mu/(n+k)
# k acceleration at fixed k vanishes when ndot²=16 mu n/(n+k)²
v2=16*mu*n/(n+k)**2
assert s.simplify(-G[1][0][0]*v2-gi[1,1]*s.diff(U,k))==0
assert s.simplify(g[0,0]*v2/2+U)==0
assert s.simplify(s.diff(v2,n)/2+G[0][0][0]*v2+gi[0,0]*s.diff(U,n))==0
# Cartesian focus radius and angular momentum
X=(n-k)/2; Y=s.sqrt(n*k); R=(n+k)/2
assert s.simplify(X**2+Y**2-R**2)==0
hper=s.simplify(X*s.diff(Y,n)-Y*s.diff(X,n))
assert s.simplify(hper**2*v2-mu*k)==0
# Binet: r=k/(1-cos theta) for column parabola? r-X=k yes
th=s.symbols('theta',real=True); u=(1-s.cos(th))/k
assert s.simplify(s.diff(u,th,2)+u-1/k)==0
print('7 symbolic assertions passed')
# Integrate Cartesian free and Kepler trajectories from same point and tangent, both directions
for k0 in [.5,2.,4.]:
 n0=3.; mu0=1.; r0=(n0+k0)/2
 X0=(n0-k0)/2; Y0=np.sqrt(n0*k0)
 nd=np.sqrt(16*mu0*n0/(n0+k0)**2)
 v0=np.array([nd/2, nd*np.sqrt(k0/n0)/2]); y0=[X0,Y0,*v0]
 for grav in [False,True]:
  def rhs(t,y):
   xy=y[:2]; return [*y[2:],*(-mu0*xy/np.linalg.norm(xy)**3 if grav else np.zeros(2))]
  sol=solve_ivp(rhs,[0,8],y0,t_eval=np.linspace(0,8,801),rtol=1e-12,atol=1e-14,method='DOP853'); assert sol.success
  xx,yy,vx,vy=sol.y; rr=np.hypot(xx,yy); kk=rr-xx
  E=(vx*vx+vy*vy)/2-(mu0/rr if grav else 0); h=xx*vy-yy*vx
  err=np.max(abs(kk-k0)); ee=np.max(abs(E-E[0])); hh=np.max(abs(h-h[0]));
  if grav: assert err<1e-9 and ee<1e-9 and hh<1e-9
  else: assert err>1e-3
  print('k',k0,'Kepler',grav,'max label drift',err,'energy drift',ee,'angular momentum drift',hh)
