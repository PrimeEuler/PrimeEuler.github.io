import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
from math import exp, sinh
B,t=s.symbols('B t', real=True, positive=True)
r=s.exp(B)
M=s.Matrix([[r*(1-B),t*r*B],[-B/(t*r),(1+B)/r]])
assert s.simplify(M.det()-1)==0
x=s.symbols('x',positive=True)
D=x*(s.symbols('A')+s.symbols('C')*s.log(x/t))
assert s.simplify((t/x)*s.diff((t/x)*s.diff(D,x),x)+t**2/x**4*D)==0
assert s.simplify((M[0,1]/(t*(r*r-1)/2)-B/s.sinh(B)).rewrite(s.exp))==0
err=0; count=0
for t0 in (.5,1.,3.):
 for b in (.01,.1,.25,.5,1.,1.5,2.):
  R=exp(b); end=t0*(R*R-1)/2
  exact=np.array([[R*(1-b),t0*R*b],[-b/(t0*R),(1+b)/R]])
  def rhs(l,y):
   tau2=t0*t0+2*t0*l
   return (np.array([[0,1],[-t0*t0/tau2**2,0]])@y.reshape(2,2)).ravel()
  out=solve_ivp(rhs,(0,end),np.eye(2).ravel(),method='DOP853',rtol=1e-12,atol=1e-14).y[:,-1].reshape(2,2)
  err=max(err,np.max(np.abs(out-exact)))
  assert np.allclose(out,exact,rtol=1e-10,atol=1e-10)
  count+=1
print('PASS',count,'full transfer matrices; max absolute error',err)
for b in (.25,.5,1.,1.5): print(b,b/sinh(b),exp(b)*(1-b))
