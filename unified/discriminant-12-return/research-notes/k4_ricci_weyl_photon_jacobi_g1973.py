import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
r,m,q,R,z,x=s.symbols('r m q R z x', positive=True)
f=1-2*m/r+q*q/r**2-r*r/R**2
A=s.diff(f,r,2)/2; B=s.diff(f,r)/(2*r); D=(1-f)/r**2
rad=A-B; ang=B+D
checks=[rad+ang-2*q*q/r**4,(ang-rad)/2-3*(m/r**3-q*q/r**4), (r*r*rad).subs(m,(r*r+2*q*q)/(3*r))-(-1+2*q*q/r**2),(r*r*ang).subs(m,(r*r+2*q*q)/(3*r))-1]
for c in checks: assert s.simplify(c)==0
S=s.cosh(s.sqrt(1-2*z)*x)*s.cos(x)
assert s.simplify(s.diff(S,x,2).subs(x,0)+2*z)==0
assert s.simplify(s.diff(S,x,4).subs(x,0)-(-4+8*z+4*z*z))==0
print('symbolic checks: 6/6')
err=0; n=0
for Q in [0,.25,.5,.75,.9,1,-1]:
 p=(3+np.sqrt(9-8*Q*Q))/2; Z=Q*Q/p**2;k=np.sqrt(1-2*Z)
 for t in [.1,.5,1]:
  def rhs(t,y):
   a,b,c,d=y;return [c,d,(1-2*Z)*a,-b]
  sol=solve_ivp(rhs,[0,t],[1,1,0,0],rtol=1e-12,atol=1e-14,method='DOP853')
  assert sol.success
  y=sol.y[:,-1]
  err=max(err,abs(y[0]*y[1]-np.cosh(k*t)*np.cos(t)));n+=1
 print(f'q/m={Q:+.2f}, Ricci={Z:.9f}, Weyl={1-Z:.9f}, ratio={Z/(1-Z):.9f}')
print('ODE cases:',n,'max area error:',err)
