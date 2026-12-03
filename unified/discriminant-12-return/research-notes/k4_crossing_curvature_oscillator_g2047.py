import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
n,k,rho,x,p,r=s.symbols('n k rho x p r', positive=True)
D=(n+k)/2; X=(n-k)/2
u=1/k+1/n; v=1/k-1/n
cn=s.sqrt(n)/(n+k)**s.Rational(3,2); ck=s.sqrt(k)/(n+k)**s.Rational(3,2)
checks=[u*u-v*v-4/(n*k),v-2*X/(n*k),(-s.sqrt(n*k)/n)*(s.sqrt(n*k)/k)+1,cn**2+ck**2-1/(4*D**2),4*D**2*cn**2-n/(n+k),4*D**2*ck**2-k/(n+k)]
# Independent curvature formula at crossing
for label,C in [(n,cn),(k,ck)]:
 checks.append(C**2-(1/label**2)/(1+n*k/label**2)**3)
for c in checks: assert s.simplify(c)==0,c
print('symbolic',len(checks))
# dimensionless toy oscillator H=P²/2+X²/rho²; prescribed breathing shell
for eps in [0.,.2,-.2]:
 R=lambda t:1+eps*np.sin(.7*t)
 Rp=lambda t:.7*eps*np.cos(.7*t)
 def rhs(t,y):
  X,P,W=y; rr=R(t)
  return [P,-2*X/rr**2,-2*X*X*Rp(t)/rr**3]
 t=np.linspace(0,30,3001)
 sol=solve_ivp(rhs,[0,30],[.4,.2,0],t_eval=t,rtol=1e-11,atol=1e-13,method='DOP853'); assert sol.success
 X,P,W=sol.y; H=P*P/2+X*X/R(t)**2
 err=np.max(abs(H-H[0]-W)); assert err<1e-8
 print('eps',eps,'H0',H[0],'Hend',H[-1],'max balance residual',err,'H range',H.min(),H.max())
# autonomous shell: arbitrary positive inertia M and confining potential
for M in [.5,2.]:
 def rhs(t,y):
  X,P,R,Q=y
  return [P,-2*X/R**2,Q/M,2*X*X/R**3-4*(R-1)]
 sol=solve_ivp(rhs,[0,30],[.4,.2,1.,0.],t_eval=t,rtol=1e-11,atol=1e-13,method='DOP853'); assert sol.success
 X,P,R,Q=sol.y; Hx=P*P/2+X*X/R**2; Hs=Q*Q/(2*M)+2*(R-1)**2; H=Hx+Hs
 err=np.max(abs(H-H[0])); assert err<1e-8
 print('M',M,'total error',err,'shell range',R.min(),R.max(),'oscillator energy range',Hx.min(),Hx.max())
