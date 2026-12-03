import numpy as np
from scipy.integrate import solve_ivp
from scipy.signal import savgol_coeffs
import sympy as s
r,m,q,L=s.symbols('r m q L',positive=True)
W=3*L**2*(m*r-q*q)/r**6; A=L**2*q*q/r**6
H=W+3*A
assert s.simplify(H-3*m*L**2/r**5)==0
assert s.simplify(r*s.diff(H,r)/H+5)==0
print('symbolic 2/2')
rng=np.random.default_rng(1990)
rows=[]
for Q in [0,.5,1]:
 for lam in [0,.003]:
  for ell in [2.,4.,6.]:
   f=lambda x:1-2/x+Q*Q/x**2-lam*x*x/3
   r0=8.; v0=-np.sqrt(1-f(r0)*ell**2/r0**2)
   def rhs(t,y):
    x,v,p,a,ap,b,bp=y
    return [v,ell**2*(x*x-3*x+2*Q*Q)/x**5,ell/x**2,ap,ell**2*(3*x-4*Q*Q)/x**6*a,bp,-ell**2*(3*x-2*Q*Q)/x**6*b]
   sol=solve_ivp(rhs,[0,2],[r0,v0,0,1,0,1,0],rtol=3e-14,atol=3e-16,dense_output=True,method='DOP853'); assert sol.success
   y=sol.sol(1); x,v=y[:2]; alpha=np.arctan2(ell*np.sqrt(f(x))/x,v)
   def recover(h,noise=0):
    ts=np.arange(-5,6)*h; ys=sol.sol(1+ts)[[3,5]].copy(); ys+=rng.normal(0,noise,ys.shape) if noise else 0
    d=[ys@savgol_coeffs(11,6,deriv=j,delta=h,use='dot') for j in [0,1,2,3]]
    K=-d[2]/d[0]; Kp=-d[3]/d[0]+d[2]*d[1]/d[0]**2
    hh=K[0]+2*K[1]; hp=Kp[0]+2*Kp[1]
    phip=sol.sol(1+ts)[2]@savgol_coeffs(11,6,deriv=1,delta=h,use='dot')
    return (np.tan(alpha)*hp/hh/phip/5)**2
   errs=[abs(recover(h)/f(x)-1) for h in [.08,.04,.02]]
   rows.append((Q,lam,ell,*errs))
   assert errs[0]<1e-4
print('18 trajectories; max relative f errors',np.max(np.array(rows)[:,3:],axis=0))
print('neutral max',np.max(np.array(rows)[:6,3:],axis=0))
for noise in [1e-12,1e-10,1e-8,1e-6]:
 for h in [.08,.02]:
  e=np.array([abs(recover(h,noise)/f(x)-1) for i in range(300)])
  print('noise',noise,'h',h,'median',np.median(e),'p95',np.quantile(e,.95))
print('noise control last case Q,lambda,ell,r,alpha',Q,lam,ell,x,alpha)
