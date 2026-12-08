import numpy as np
from scipy.integrate import solve_ivp
from math import pi
I=4.; P0=2*I; B=8.
def run(a,b,phase,tol=2e-10,end=300):
 def rhs(t,y):
  x,p,phi,P=y; w=1+a*(P/P0-1); f=np.tanh(B*np.sin(phi)); df=B*np.cos(phi)*(1-f*f); k=w*w*(1+b*f)
  return [p,-k*x,P/I+w*a/P0*(1+b*f)*x*x,-.5*b*w*w*df*x*x]
 y0=[.1,0,phase,P0]
 sol=solve_ivp(rhs,[0,end],y0,rtol=tol,atol=tol*.01,max_step=.04,method='DOP853',dense_output=True); assert sol.success
 x,p,phi,P=sol.sol(np.linspace(0,end,30001)); w=1+a*(P/P0-1); f=np.tanh(B*np.sin(phi)); E=.5*(p*p+w*w*(1+b*f)*x*x); H=E+P*P/(2*I); J=(p*p+w*w*x*x)/(2*w); err=max(abs(H-H[0])); assert err<2e-7 and min(w)>0
 idx=np.argmax(E); return np.array([E[idx],E[-1],P[idx],w[idx],err, max(abs(P+J/2-(P[0]+J[0]/2)))])
if __name__=='__main__':
 for b in [.2,1/11,1/23]:
  for a in [0,.5,1]:
   v=run(a,b,0); z=run(a,b,0,2e-12); assert abs(v[0]-z[0])<2e-5
   print(b,a,*z)
# Exact unmodulated averaged reduction, C=P+J/2, initial J=0 idealization.
from fractions import Fraction as F
for a in [F(0),F(1,2),F(1)]:
 for J in map(F,range(17)):
  P=8-J/2; w=1+a*(P/8-1)
  K=P*P/8+w*J
  assert K-8==(1-2*a)*J*J/32
print('averaged curvature identities PASS')
