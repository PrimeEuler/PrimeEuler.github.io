import sympy as s
K=s.symbols('K',positive=True)
x,y,L,T=s.symbols('x y L T',real=True,nonzero=True)
a=1/K
assert s.simplify(s.diff(a,K)/s.diff(-K/2,K)-2/K**2)==0
f=-L**2/(2*T**2*x)
g=s.diff(f,x)
assert s.simplify(g.subs(x,-L*K/2)-2/(T**2*K**2))==0
Phi=-L**2/(4*T**2)*s.log(x*x+y*y)
field=s.Matrix([s.diff(Phi,q) for q in (x,y)])
J=field.jacobian((x,y))
assert s.simplify(s.trace(J))==0
assert s.simplify(J-J.T)==s.zeros(2)
assert s.simplify(field[0].subs(y,0)-f)==0
assert s.simplify(J.subs(y,0)-s.diag(g,-g))==s.zeros(2)
print('axis gradient',g,'harmonic completion',J.applyfunc(s.factor))
z=s.symbols('z',real=True)
for coords in [(x,y),(x,y,z)]:
 R2=sum(q*q for q in coords)
 V=-L**2/(4*T**2)*s.log(R2)
 print('dimension',len(coords),'divergence',s.simplify(sum(s.diff(V,q,2) for q in coords)))
beta=s.symbols('beta',real=True)
W=Phi+beta*x*y
assert s.simplify(sum(s.diff(W,q,2) for q in (x,y)))==0
Y=s.symbols('Y',real=True)
X=(Y**2/K-K)/2
assert s.simplify(s.diff(1/K,K)/s.diff(X,K)-2/(K*K+Y*Y))==0
import numpy as np
from scipy.integrate import solve_ivp
for k in [1.,.5]:
 q=2/k**2; end=.1
 def rhs(t,z):return np.r_[z[4:],(np.diag([q,-q])@z[:4].reshape(2,2)).ravel()]
 D=solve_ivp(rhs,(0,end),np.r_[np.zeros(4),np.eye(2).ravel()],rtol=1e-12,atol=1e-14).y[:4,-1].reshape(2,2)/end
 z=np.sqrt(q)*end; exact=np.diag([np.sinh(z)/z,np.sin(z)/z]); assert np.max(abs(D-exact))<1e-12
 print('K',k,'normalized deficit',1-np.sqrt(np.linalg.det(D)),'rotation',np.arctan2(D[1,0]-D[0,1],np.trace(D)),'matrix err',np.max(abs(D-exact)))
