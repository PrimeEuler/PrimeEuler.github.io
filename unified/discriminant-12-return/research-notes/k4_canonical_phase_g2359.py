import numpy as np
from scipy.integrate import solve_ivp
I=4.; P0=8.; B=8.
def run(a,b,tol=2e-10):
 def rhs(t,y):
  x,p,phi,P=y; w=1+a*(P/P0-1); f=np.tanh(B*np.sin(phi)); df=B*np.cos(phi)*(1-f*f)
  return [p,-w*w*(1+b*f)*x,P/I+w*a/P0*(1+b*f)*x*x,-.5*b*w*w*df*x*x]
 t=np.linspace(0,300,30001); sol=solve_ivp(rhs,[0,300],[.1,0,0,P0],t_eval=t,method='DOP853',rtol=tol,atol=tol*.01,max_step=.06); assert sol.success
 x,p,phi,P=sol.y; w=1+a*(P/P0-1); assert min(w)>0
 J=(p*p+w*w*x*x)/(2*w); theta=np.unwrap(np.arctan2(-p,w*x)); A=J*a/P0/(2*w)*np.sin(2*theta); psi=phi-A-2*theta
 E=.5*(p*p+w*w*(1+b*np.tanh(B*np.sin(phi)))*x*x); H=E+P*P/(2*I); assert np.max(abs(H-H[0]))<1e-7
 i=np.argmax(E); ids=np.where(E>=.1)[0]; j=ids[0] if len(ids) else 0
 # first growth interval to sampled global peak, not a permanent lock criterion
 sl=slice(j,i+1); span=np.ptp(psi[sl]) if i>=j else float('nan'); R=abs(np.mean(np.exp(1j*psi[sl]))) if i>=j else float('nan')
 return np.array([E[i],t[i],span,R,np.max(abs(A)),np.max(abs(H-H[0])),np.ptp(psi)])
if __name__=='__main__':
 for b in [1/11,1/23]:
  for a in [0,.35,.4,.45,.475,.5,.525,.55,.6,.65,1]:
   v=run(a,b); print(f'{b:.8f} {a:.3f}',*['%.8g'%q for q in v],flush=True)
  v=run(.5,b); z=run(.5,b,2e-12); assert abs(v[0]-z[0])<2e-5
 print('PASS')
