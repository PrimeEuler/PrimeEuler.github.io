import sympy as S
import numpy as np
from scipy.integrate import solve_ivp
r,m,q,L=S.symbols('r m q L',positive=True)
f=1-2*m/r+q*q/r**2-r*r/L**2
D=lambda g:f*S.diff(g,r)
w=r/S.sqrt(f)
A=1-2*q*q/r**2
# photon condition m=(r²+2q²)/(3r)
sub={m:(r*r+2*q*q)/(3*r)}
assert S.simplify(D(w).subs(sub))==0
assert S.simplify((w*D(D(w))).subs(sub)-A)==0
assert S.simplify((1-D(w)**2).subs(sub)-1)==0
assert S.simplify((f-r*r*S.diff(f,r,2)/2)-A)==0
# independent nonlinear orbit derivative: u''+u=3m u²-2q² u³
err=0; rows=[]
for Q in [0,.25,.5,.75,.9,1]:
 p=(3+np.sqrt(9-8*Q*Q))/2; a=1-2*Q*Q/p**2; k=np.sqrt(a)
 for R in [10,70,1000]:
  F=lambda r:1-2/r+Q*Q/r**2-r*r/R**2
  assert F(p)>0
  for xi in [.25,.5,1.]:
   eps=1e-7; u0=1/p
   sol=solve_ivp(lambda t,y:[y[1],-y[0]+3*y[0]**2-2*Q*Q*y[0]**3],(0,xi),[u0+eps,0],rtol=1e-12,atol=1e-14,method='DOP853')
   e=abs((sol.y[0,-1]-u0)/eps-np.cosh(k*xi));err=max(err,e);assert e<3e-6
 rows.append((Q,p,a,k,np.cosh(k*.5)*np.cos(.5),np.exp(2*np.pi*k)))
print('4 symbolic assertions; 54 nonlinear orbit integrations; max absolute normalized deviation error',err)
for row in rows: print('q/m, r/m, k², k, parallel area at .5, monodromy',*row)
