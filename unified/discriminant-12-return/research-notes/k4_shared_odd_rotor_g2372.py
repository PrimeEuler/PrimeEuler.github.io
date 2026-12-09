import numpy as np
from scipy.integrate import solve_ivp
from math import pi
# Shared finite rotor, independent odd receiving modes, no geometry-derived coupling claimed.
def run(rs,B,eta,tol):
 r=np.array(rs,dtype=float); n=len(r); I=4.; P0=8.; b=.05
 # Equal initial action per mode; total initial action fixed across configurations.
 x0=np.sqrt(.01/(n*r)); y0=np.r_[x0,np.zeros(n),0.,P0]
 def rhs(t,y):
  x=y[:n]; p=y[n:2*n]; phi,P=y[-2:]; w=1+eta*(P/P0-1); f=np.tanh(B*np.sin(phi))/np.tanh(B); df=B*np.cos(phi)*(1-np.tanh(B*np.sin(phi))**2)/np.tanh(B)
  Q=np.sum((r*x)**2); k=w*w*(1+b*f)
  return np.r_[p,-r*r*k*x,P/I+w*eta/P0*(1+b*f)*Q,-.5*b*w*w*df*Q]
 sol=solve_ivp(rhs,(0,160),y0,method='DOP853',rtol=tol,atol=tol*.01,max_step=.04,dense_output=True); assert sol.success
 y=sol.sol(np.linspace(0,160,8001)); x=y[:n]; p=y[n:2*n]; phi,P=y[-2:]; w=1+eta*(P/P0-1); f=np.tanh(B*np.sin(phi))/np.tanh(B); E=.5*(p*p+r[:,None]**2*x*x*w*w*(1+b*f)); total=E.sum(axis=0); H=total+P*P/(2*I); i=np.argmax(total); err=max(abs(H-H[0])); assert err<1e-6 and min(w)>0
 return np.r_[total[i],(total[i]-total[0])/8,P[i],err,E[:,i]/total[i]]
if __name__=='__main__':
 for rs in [(1,),(1,3,5,7,11)]:
  for B in [2,8,32]:
   for eta in [0,.5]:
    a=run(rs,B,eta,2e-9); z=run(rs,B,eta,2e-11); assert abs(a[0]-z[0])<2e-5
    print(rs,B,eta, np.array2string(z,precision=9),flush=True)
 print('PASS')
