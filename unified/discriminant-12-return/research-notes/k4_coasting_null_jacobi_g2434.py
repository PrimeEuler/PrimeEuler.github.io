import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
u,t=s.symbols('u t',positive=True)
D=t*s.log(u/t)
L=lambda f:-u/t*s.diff(f,t)
assert s.simplify(L(L(D))+u*u/t**4*D)==0
assert D.subs(t,u)==0 and s.simplify(L(D).subs(t,u)-1)==0
for b in [.25,.5,.7]:
 c=np.arctanh(b); U=np.exp(c); T=np.cosh(c); X=np.sinh(c); lam=(U*U-1)/(2*U)
 for scale in [.3,.6,1.]:
  ell=lam*scale; te=np.sqrt(U*U-2*U*ell)
  sol=solve_ivp(lambda l,y:[y[1],-U*U/(U*U-2*U*l)**2*y[0]],(0,ell),[0,1],rtol=1e-12,atol=1e-14,method='DOP853')
  assert abs(sol.y[0,-1]-te*np.log(U/te))<1e-10
 tt=T+1.2; a=np.sqrt(tt*tt-X*X); J=a*(1+(np.arctanh(X/tt)-c)/b)
 print(b,'DA/X',c/X,'DA/T',c/T,'DL/X',U*U*c/X,'redshift',U-1,'finite deficit',1-J)
print('PASS')
