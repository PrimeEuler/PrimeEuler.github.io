import numpy as np
from scipy.integrate import solve_ivp
r=np.array([1,3,5,7,11.]); n=len(r); b=.05; B=32.; I=4.; P0=8.; eta=.5
# A quarter-cycle shift of negative-weight seeds, not an exact symmetry.
def run(g,align,tol):
 g=np.array(g); a=.1/np.sqrt(n); theta=np.where((g<0)&align,np.pi/2,0.); y0=np.r_[a/r*np.cos(theta),-a*np.sin(theta),0.,P0]
 def rhs(t,y):
  x=y[:n]; p=y[n:2*n]; phi,P=y[-2:]; w=1+eta*(P/P0-1); z=np.tanh(B*np.sin(phi)); f=z/np.tanh(B); df=B*np.cos(phi)*(1-z*z)/np.tanh(B); Q=(r*x)**2; k=1+b*g*f
  return np.r_[p,-r*r*w*w*k*x,P/I+w*eta/P0*np.dot(Q,k),-.5*b*w*w*df*np.dot(Q,g)]
 s=solve_ivp(rhs,(0,160),y0,method='DOP853',rtol=tol,atol=tol*.01,max_step=.08,dense_output=True); assert s.success
 y=s.sol(np.linspace(0,160,16001)); x=y[:n]; p=y[n:2*n]; phi,P=y[-2:]; w=1+eta*(P/P0-1); f=np.tanh(B*np.sin(phi))/np.tanh(B); E=.5*(p*p+(r[:,None]*w*x)**2*(1+b*g[:,None]*f)); total=E.sum(0); H=total+P*P/(2*I); i=np.argmax(total); err=np.max(abs(H-H[0])); assert err<1e-7 and abs(total[0]-.005)<1e-13
 return total[i],E[:,i]/total[i],err
if __name__=='__main__':
 import sys
 cases=[('v4 aligned',[1,0,-1,-1,1],True),('v4 unsigned',[1,0,1,1,1],False),('ford5 aligned',[-.2,-.2,.8,-.2,-.2],True),('ford5 unsigned',[.2,.2,.8,.2,.2],False),('generic peak7',[.2,.2,.2,.8,.2],False)]
 name,g,align=cases[int(sys.argv[1])]; a=run(g,align,2e-10); z=run(g,align,2e-12); assert abs(a[0]-z[0])<2e-5; print(name,z,'net%',(z[0]-.005)/8*100,flush=True)
