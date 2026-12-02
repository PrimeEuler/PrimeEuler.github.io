import numpy as np
from scipy.integrate import solve_ivp
kappa=.02; alpha=.0001; t0=-400.; t1=1200.
def run(beta,phase):
 def rhs(t,y):
  b=complex(*y); db=-1j*((beta*abs(b)**2-alpha*t)*b+kappa*b.conjugate()); return [db.real,db.imag]
 ts=np.linspace(t0,t1,1601); b0=.1*np.exp(1j*phase)
 sol=solve_ivp(rhs,(t0,t1),[b0.real,b0.imag],t_eval=ts,rtol=2e-10,atol=2e-12,max_step=1)
 assert sol.success
 I=np.sum(sol.y**2,axis=0); return ts,I,sol.y
for beta in [0,.1,-.1]:
 for phase in [0,np.pi/4,np.pi/2]:
  t,I,y=run(beta,phase); print(beta,phase,'I final',I[-1],'shift',beta*I[-1],'pump detuning',alpha*t[-1], 'mismatch',beta*I[-1]-alpha*t[-1])
for lam in [0,.1,.5]:
 for r in [.1,.5,1,2]:
  w=np.sqrt(1+lam*r*r); L=r*r*w; E=.5*r*r*w*w+.5*r*r+lam*r**4/4
  assert abs(E-(r*r+.75*lam*r**4))<1e-12
print('PASS circular orbit identities')
for beta in [0,.1,-.1]:
 t,I,y=run(beta,0); mask=t>=600; phase=np.unwrap(np.arctan2(y[1],y[0])); print('late',beta,'phase span',np.ptp(phase[mask]),'mean mismatch',np.mean(beta*I[mask]-alpha*t[mask]),'I600',I[mask][0], 'I1200',I[-1])
