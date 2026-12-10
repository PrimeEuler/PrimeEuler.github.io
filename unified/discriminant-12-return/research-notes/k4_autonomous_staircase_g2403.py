import numpy as np
from scipy.integrate import solve_ivp
X=np.array([-5,-3,-2,0,2,3,5]); q=1+2*abs(X); w=1/q; w/=w.sum()
r=np.array([1,2,3,4,5,7,11.]); I=4.; b=.1; eta=.5; alpha=np.pi/5
n=np.arange(1,81); sigma=.04
def run(weights,paired,tol):
 S=np.cos(np.outer(n,alpha*X/5))@weights
 c=(S-(-1.)**n if not paired else S*(1-(-1.)**n))/(1j*np.pi*n)*np.exp(-.5*(n*sigma)**2)
 def f(phi):
  z=c*np.exp(1j*n*phi); return 2*z.real.sum(),2*(1j*n*z).real.sum()
 def rhs(t,y):
  x,p=y[:7],y[7:14]; phi,P=y[-2:]; a=1+eta*(P/8-1); F,dF=f(phi); Q=np.dot(r*x,r*x); k=a*a*(1+b*F)
  return np.r_[p,-r*r*k*x,P/I+a*eta/8*(1+b*F)*Q,-.5*b*a*a*dF*Q]
 y0=np.r_[.1/(np.sqrt(7)*r),np.zeros(7),0.,8.]
 sol=solve_ivp(rhs,(0,80),y0,rtol=tol,atol=tol*.01,max_step=.08,method='DOP853',dense_output=True); assert sol.success
 y=sol.sol(np.linspace(0,80,8001)); x,p=y[:7],y[7:14]; phi,P=y[-2:]; a=1+eta*(P/8-1); F=np.array([f(v)[0] for v in phi]); E=.5*(p*p+(r[:,None]*a*x)**2*(1+b*F)); total=E.sum(0); j=total.argmax(); err=max(abs(total+P*P/8-8.005)); assert err< (1e-6 if tol>1e-10 else 1e-7) and min(a)>0
 return np.r_[total[j],j*.01,E[:,j],err]
if __name__=='__main__':
 for label,weights in [('V4',w),('uniform',np.ones(7)/7),('generic',np.r_[np.repeat((1-w[3])/6,3),w[3],np.repeat((1-w[3])/6,3)])]:
  for paired in [False,True]:
   a=run(weights,paired,2e-9); z=run(weights,paired,2e-11); assert abs(a[0]-z[0])<2e-5; print(label,paired,z,flush=True)
 print('PASS')
