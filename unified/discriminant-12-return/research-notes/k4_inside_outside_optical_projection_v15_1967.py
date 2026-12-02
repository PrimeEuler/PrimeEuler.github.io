import sympy as s
import numpy as np
from scipy.integrate import quad
x,p,t,R=s.symbols('x phi t R',real=True)
N=1/s.cosh(x); B=s.tanh(x)
H=s.Matrix([R*s.cosh(x),R*s.sinh(x)*s.cos(p),R*s.sinh(x)*s.sin(p)])
J=H.jacobian([x,p]); g=s.diag(-1,1,1)
assert s.simplify(J.T*g*J-s.diag(R**2,R**2*s.sinh(x)**2))==s.zeros(2)
V=H.diff(x)
assert s.simplify((V.T*g*V)[0]-R**2)==0
assert s.simplify((H.T*g*V)[0])==0
n=s.Matrix([N,B*s.cos(p),B*s.sin(p)])
assert s.simplify((n.T*n)[0]-1)==0
assert s.simplify(R**2*n.jacobian([x,p]).T*n.jacobian([x,p])-N**2*J.T*g*J)==s.zeros(2)
# boost sphere in its first coordinate into one extra time dimension
Z=s.Matrix([R*N*s.sinh(t),R*N*s.cosh(t),R*B*s.cos(p),R*B*s.sin(p)])
G=s.diag(-1,1,1,1); K=Z.jacobian([t,x,p]); metric=s.simplify(K.T*G*K)
assert s.simplify((Z.T*G*Z)[0]-R**2)==0
assert s.simplify(metric-R**2*N**2*s.diag(-1,1,s.sinh(x)**2))==s.zeros(3)
# derivative map is NOT conformal: its angular metric is cosh² rather than sinh²
assert s.simplify(V.jacobian([x,p]).T*g*V.jacobian([x,p])-R**2*s.diag(-1,s.cosh(x)**2))==s.zeros(2)
# general n spatial dimensions, radial null and angular radius in dS static patch
err=0
for r in [.25,.5,1,2,4]:
 for chi in [.05,.25541281188299536,.5493061443340548,1,2]:
  for phi in [0,.4,1.3]:
   n0=1/np.cosh(chi); beta=np.tanh(chi)
   # independent finite differences of Euclidean projected sphere
   def proj(x,p): return r*np.array([1/np.cosh(x),np.tanh(x)*np.cos(p),np.tanh(x)*np.sin(p)])
   eps=1e-5
   jj=np.column_stack(((proj(chi+eps,phi)-proj(chi-eps,phi))/(2*eps),(proj(chi,phi+eps)-proj(chi,phi-eps))/(2*eps)))
   exact=r*r*n0*n0*np.diag([1,np.sinh(chi)**2]); e=np.max(np.abs(jj.T@jj-exact))/r**2;err=max(err,e);assert e<1e-8
print('PASS 8 symbolic assertions; 75 finite-difference projection checks; max normalized error',err)
# spherical 4D static metric with areal coordinate x: f=1-x²/R², standard curvature components
r=s.symbols('r',positive=True); f=1-r*r/R**2
ric=s.simplify(-s.diff(f,r,2)-4*s.diff(f,r)/r+2*(1-f)/r**2)
assert s.simplify(ric-12/R**2)==0
# mixed Einstein tensor components for spherical static gauge
Gt=s.simplify((r*s.diff(f,r)+f-1)/r**2); Ga=s.simplify(s.diff(f,r,2)/2+s.diff(f,r)/r)
assert s.simplify(Gt+3/R**2)==0 and s.simplify(Ga-Gt)==0
print('PASS 4D spherical de Sitter Ricci and Einstein tensor checks:',ric,Gt,Ga)
for beta in [.25,.5,.75,.9]:
 chi=np.arctanh(beta); n0=np.sqrt(1-beta**2)
 ell=quad(lambda x:1/np.cosh(x),0,chi)[0]; assert abs(ell-np.arcsin(beta))<1e-12
 print('beta',beta,'H distance/R',chi,'dS proper/R',ell,'dS radar/R',chi,'local ratio',n0)
print('PASS 4 proper-distance quadratures')
