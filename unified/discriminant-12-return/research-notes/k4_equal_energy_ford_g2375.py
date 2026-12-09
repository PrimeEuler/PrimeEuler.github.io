import numpy as np
from scipy.integrate import solve_ivp

def run(rs,B,eta,tol=2e-10,kind='uniform'):
 r=np.array(rs,dtype=float); n=len(r); I=4.; P0=8.; b=.05
 # Equal initial ENERGY, distributed equally among modes.
 x0=.1/(np.sqrt(n)*r); y0=np.r_[x0,np.zeros(n),0.,P0]
 g=np.ones(n)
 if kind=='v4':g=np.array([{1:1,5:-1,7:-1,11:1}.get(int(k)%12,0) for k in r])
 if kind=='prime':g=np.array([1/k for k in r])
 if kind in ('ford5','ford7'):
  q=int(kind[4:]); g=np.where(r%q==0,(q-1)/q,-1/q)
 def rhs(t,y):
  x=y[:n]; p=y[n:2*n]; phi,P=y[-2:]; w=1+eta*(P/P0-1); f=np.tanh(B*np.sin(phi))/np.tanh(B); df=B*np.cos(phi)*(1-np.tanh(B*np.sin(phi))**2)/np.tanh(B)
  Q=np.sum((r*x)**2*(1+b*g*f)); Qg=np.sum(g*(r*x)**2)
  return np.r_[p,-r*r*w*w*(1+b*g*f)*x,P/I+w*eta/P0*Q,-.5*b*w*w*df*Qg]
 sol=solve_ivp(rhs,(0,160),y0,method='DOP853',rtol=tol,atol=tol*.01,max_step=.08,dense_output=True); assert sol.success
 y=sol.sol(np.linspace(0,160,16001)); x=y[:n]; p=y[n:2*n]; phi,P=y[-2:]; w=1+eta*(P/P0-1); f=np.tanh(B*np.sin(phi))/np.tanh(B); wr=r[:,None]*w
 E=.5*(p*p+wr*wr*x*x*(1+b*g[:,None]*f)); total=E.sum(axis=0); H=total+P*P/(2*I); i=np.argmax(total); err=max(abs(H-H[0])); assert err<1e-7 and min(w)>0 and abs(total[0]-.005)<1e-13
 J=(p*p+wr*wr*x*x)/(2*wr); theta=np.unwrap(np.arctan2(-p,wr*x),axis=1); A=eta/P0/(2*w)*np.sum(J*np.sin(2*theta),axis=0); psi=r[:,None]*(phi-A)-2*theta
 # Common late-growth window: first crossing 20% of net peak gain through peak.
 j=np.where(total>=total[0]+.2*(total[i]-total[0]))[0][0]; z=psi[:,j:i+1]; coh=abs(np.mean(np.exp(1j*z),axis=1)); span=np.ptp(z,axis=1)*180/np.pi
 print('case',rs,B,eta,kind,'peak',total[i],'fraction',(total[i]-.005)/8,'tpeak',i*.01,'err',err,'window',j*.01,flush=True)
 print('coherence',coh,'span_deg',span,'energy_shares',E[:,i]/total[i],flush=True)
 return total[i],err
if __name__=='__main__':
 import sys
 k=int(sys.argv[1]); cases=[((1,),32,.5,'uniform'),((1,3,5,7,11),32,.5,'uniform'),((1,3,5,7,11),32,0.,'uniform'),((1,3,5,7,11),8,.5,'uniform'),((1,3,5,7,11),32,.5,'v4'),((1,3,5,7,11),32,.5,'prime'),((1,3,5,7,11),32,.5,'ford5'),((1,3,5,7,11),32,.5,'ford7')]
 a=run(*cases[k][:3],kind=cases[k][3]); z=run(*cases[k][:3],tol=2e-12,kind=cases[k][3]); assert abs(a[0]-z[0])<2e-5
 print('PASS',k,flush=True)
