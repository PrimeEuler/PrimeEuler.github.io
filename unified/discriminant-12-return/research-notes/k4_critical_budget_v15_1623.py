import numpy as np
from scipy.optimize import root
from scipy.interpolate import CubicSpline
from numpy.polynomial.legendre import leggauss
from k4_budget_sweep_v15_1622 import solve
from k4_switching_v15_1594 import matrices

def saturated(n,budget,seed=None):
 Q,H=matrices(n); m=n//2
 def calc(x):
  z=np.exp(1j*np.r_[x[:-1],-x[:-1][::-1]]); lam=x[-1]; g=(Q-lam*H)@z
  return z,lam,g
 def fun(x):
  z,l,g=calc(x);return np.r_[1000*n*np.imag(z[:m].conj()*g[:m]),1000*(np.vdot(z,H@z).real-budget)]
 x=np.r_[np.linspace(-np.pi/2,0,m),1.21] if seed is None else seed
 r=root(fun,x,tol=1e-10);z,l,g=calc(r.x);mu=(z.conj()*g).real; S=l*H+np.diag(mu)-Q
 print(n,budget,r.success,max(abs(fun(r.x))),l,np.vdot(z,Q@z).real,mu.min(),n*mu[m],np.linalg.eigvalsh(S)[0],flush=True)
 return r.x

def critical(n,seed,q=8):
 u=np.linspace(0,.5,n+1); edges=np.linspace(0,1,2*n+1); xg,wg=leggauss(q)
 lo,hi=edges[:-1],edges[1:]; t=(lo[:,None]+(hi-lo)[:,None]*(xg+1)/2).ravel(); w=((hi-lo)[:,None]*wg/2).ravel()
 def calc(x,detail=False):
  ph=np.r_[-np.pi/2,x[:-1],0.]; lam=x[-1]; spl=CubicSpline(u,ph)
  def E(t):return np.exp(1j*np.where(t<=.5,spl(np.minimum(t,1-t)),-spl(np.minimum(t,1-t))))
  def fields(s):
   S=np.asarray(s)[:,None,None]; cuts=np.sort(np.concatenate([np.broadcast_to(edges,(len(s),len(edges))),np.asarray(s)[:,None]],axis=1),axis=1); l0=cuts[:,:-1,None]; h0=cuts[:,1:,None]; R=l0+(h0-l0)*(xg+1)/2; W=(h0-l0)*wg/2; Z=E(R.ravel()).reshape(R.shape); m=np.maximum(S,R); l=np.minimum(S,R); k=l*(m-l)*(1-m)/2*np.sign(R-S); h=l*l*(1-m)**2/2
   return tuple(np.sum(M*W*Z,axis=(1,2)) for M in (-1j*k-lam*h,h,-1j*k))
  s=u[1:-1]; g=fields(s)[0]; f=fields(np.array([.5]))[0][0]; res=np.r_[np.imag(E(s).conj()*g)/(s*(.5-s)**2),1000*f.real]
  if detail:
   z=E(t); g,h,k=fields(t); B=np.vdot(z,w*h).real; P=np.vdot(z,w*k).real
   mask=t<.5; r=t[mask]; ww=w[mask]; A=8/lam*np.sum(ww*(lam*r*r*z[mask].real-r*z[mask].imag)); mu=(z.conj()*g).real
   S=t[:,None];R=t[None,:];m=np.maximum(S,R);l=np.minimum(S,R);K=l*(m-l)*(1-m)/2*np.sign(R-S);H=l*l*(1-m)**2/2; W=np.sqrt(w); dual=np.diag(mu)+W[:,None]*(lam*H+1j*K)*W[None,:]
   print('critical',n,q,'b',B,'P',P,'lambda',lam,'A',A,'midphaseprime',spl(.5,1),'freephaseprime',4/lam,'res',max(abs(res)),'mu',mu.min(),'dual',np.linalg.eigvalsh(dual)[0],flush=True)
  return res
 x=np.r_[np.interp(u[1:-1],np.linspace(0,.5,len(seed)+1),np.r_[-np.pi/2,seed[:-1],0.]),seed[-1]]
 rr=root(calc,x,tol=1e-10); print('success',rr.success,flush=True);calc(rr.x,True);return rr.x

if __name__=='__main__':
 s=solve(12,budget=.003)
 for b in (.0035,.00355,.0036,.00365,.0037,.00375):
  print('BUDGET',b,flush=True);s=solve(12,s,budget=b)
 for n in (64,128,256):
  s=None
  for b in (.0036,.00365,.0037,.00371,.00372,.00373,.00375,.0038):s=saturated(n,b,s)
 s=None
 for b in (.0036,.00365,.0037,.00371,.00372,.00375,.0038):s=saturated(64,b,s)
 for n in (128,256):
  old=len(s[:-1])*2
  s=np.r_[np.interp((np.arange(n//2)+.5)/n,(np.arange(old//2)+.5)/old,s[:-1]),s[-1]]
  start=saturated(n,.0038,s);s=start
  for b in (.00375,.00373,.00372,.003715,.00371,.003705):s=saturated(n,b,s)
  s=start
 s=solve(12,budget=.003); s=solve(12,s,budget=.0035);s=solve(12,s,budget=.0037)
 s=np.r_[s[:-4],s[-1]]
 for n in (12,24,48,96):s=critical(n,s)
