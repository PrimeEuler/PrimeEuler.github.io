# Gravity v15.2399 — Maxwell-driven K4 optical response kernel and three-axis screen/redshift control

Gates 2516–2519. Initial/prewrite latest commit 2b02df6dd820b41e67ac056bb0ffa7c1484867ec. Additive only; independent Audit pending. Parents v15.1263–1264, v15.1267 (shared Nyquist correction), v15.2398. Periodic homogeneous sector only, linear in Maxwell energy, kappa=C=1, initial age 1, fixed comoving vertex and reception age, axes diagonal by source symmetries. Not a full local compact-packet optical experiment.

[D] For log age B=ln(t), beta_i''+2 beta_i'+2 beta_i=F_i=9 exp(-2B) Pi_i, zero initial beta and derivative. Here Pi is conformal Maxwell anisotropic pressure; physical stress scales as a^-4. For cyclic screen axes i,j and ray axis k, s_k=(beta_i-beta_j)/2. First-order signed vertex screen ellipticity q_k=s_k(B)-2/B integral_0^B s_k(x)dx. From retarded Green function g(d)=exp(-d)sin(d), q_k=integral_0^B W(B,x)(F_i-F_j)/2 dx with W=g(B-x)-[1-exp(-(B-x))*(cos(B-x)+sin(B-x))]/B. Exact linear functional. q_x+q_y+q_z=0; independent of common isotropic correction. No relation to physical Larmor orientation assumed. At short budget q_k=(F_i(0)-F_j(0))*B²/12+O(B³). Using exact archived initial Pi/rho=diag(4,-14,10)/15, q/(rho B²)->(-6/5,3/10,9/10), normalized shape ratio -4:1:3. This ratio follows source orientation and initial data, not quarter mesh.

[D/C] Including the Hamiltonian-compatible isotropic scale perturbation u=1.5 rho (t-1)/t², a_i=a(1+u+beta_i), vertex distance D_i=a_i(t_f)a_i(t_i)/a_k(t_i) integral a_k/a_i² dt. For screen perpendicular to k, p_k=ln(sqrt(D_i D_j)/(t_f B))=u_f-avg(u)-beta_k,f/2+2 avg(beta_k) to first order, where avg means log-time average. Comoving photon log redshift perturbation Z_k=delta ln(1+z_red)=u_f+beta_k,f, at fixed emission/reception proper ages, initial perturbations zero. Thus q_k=1/2 [Z_i-Z_j-2 avg(Z_i-Z_j)] and q_k/(Z_i-Z_j)->1/6 at B->0 if initial stress difference nonzero. This is a dimensionless matched Einstein-solid optical consistency relation, not new gravity. Redshifts are separate axial rays between specified comoving endpoints at those ages, not a shared fixed-distance laboratory clock comparison. Average over axes p=u_f-avg(u), Z=u_f. No direct proper-time change from screen area. All expressions linearized.

[N] Actual local execution OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2516.py, SHA256 8ed6fbc1e80dad64f1f14f1db6378c5282b8a0860c2ada7c5abdc622e8b00773. Original compact stream f=(1-x²)^3 on |x|<1, f(x)f(y/2)f(z), E=(dy chi,-dx chi,0), B_EM=0 initially, side 4pi. Explicit transverse projection and removal of Nyquist planes (v15.1267). Bin diagonal Parseval energy spectra by exact integer squared mode length, evaluate cos²/sin² free Maxwell histories directly, no spline or guessed pump. Diagonal symmetry inherited from archived source; code checks energy, not off-diagonal stress independently. 4 grids 32,48,64,80, 6 B values .02,.05,.1,ln(1.2),.3,.6, 72 scalar Green quadrature vs augmented ODE comparisons (max abs difference 2.0328790734103208e-19); numerical agreement is not continuum accuracy. At B=ln(1.2), N=80 rho=0.0007792727860205324, beta=(2.25151767e-5,-5.92097756e-5,3.66945989e-5). q=(-7.529931045477025e-6,-8.243075413933435e-7,8.354238586870368e-6), p=(7.844190831654872e-5,5.4287909369664054e-5,8.718023450549956e-5), Z=(0.00018486367376391836,0.00010313872152266758,0.00019904309597624668). N=64 q=(-7.516460393390851e-6,-8.400053596419079e-7,8.356465753032759e-6); weak y direction relatively less converged (about 1.9% difference); not interval or continuum certified. N=80 q(B=.1)=(-5.811820551030917e-6,1.1126688232840686e-6,4.699151727746849e-6), q(.3)=(6.099695328955526e-6,-1.2559075398130945e-5,6.459380069175419e-6), q(.6)=(3.150001705226529e-5,-3.7519846680847304e-5,6.019829628582017e-6). Sign changes x and y across sampled budgets; no unique exact crossing inferred. The extended B=.6 run is a linear homogeneous model, not full nonlinear backreaction.

[O] Matched Einstein+identical solid+Maxwell action, source and initial data produces identical q,p,Z by uniqueness of the linear problem. Uniform geometric half-scale at fixed physical metric/ages/source cannot produce independent contrast. kappa enters original field equations, normalized away here, not predicted. No proof of dynamically selected quarter-grid boundary or calibrated G. Next: test full nonzero-mode source in existing v15.1347 metric apparatus and derive a calibration-free shape/redshift contrast with matched physical emitter/receiver worldlines; or isolate new action term if quarter-grid selector exists. Preserve other lanes.

Reproducer, executed bytes:
```python
import numpy as np
from scipy.integrate import solve_ivp,quad
from math import pi,sqrt
from scipy.optimize import brentq

def spectrum(N):
 L=4*pi;x=(np.arange(N)-N//2)*L/N
 X=x[:,None,None];Y=x[None,:,None];Z=x[None,None,:]
 f=lambda u:np.where(abs(u)<1,(1-u*u)**3,0.)
 fp=lambda u:np.where(abs(u)<1,-6*u*(1-u*u)**2,0.)
 E=np.array(np.broadcast_arrays(.5*f(X)*fp(Y/2)*f(Z),-fp(X)*f(Y/2)*f(Z),np.zeros((N,N,N))))
 h=np.fft.fftn(E,axes=(1,2,3)); j=np.array(np.meshgrid(*([np.fft.fftfreq(N)*N]*3),indexing='ij')); j=np.rint(j).astype(int)
 m=np.sum(j*j,axis=0); k=np.sqrt(m)/2; unit=np.divide(j,np.sqrt(m),out=np.zeros_like(j,dtype=float),where=m>0)
 h-=unit*np.einsum('i...,i...->...',unit,h);h[:,np.any(abs(j)==N//2,axis=0)]=0
 bh=np.cross(unit,h,axis=0)
 a=np.array([np.bincount(m.ravel(),weights=(abs(v)**2/N**6).ravel()) for v in h]);b=np.array([np.bincount(m.ravel(),weights=(abs(v)**2/N**6).ravel()) for v in bh]);
 rho=a.sum()/2;freq=np.sqrt(np.arange(a.shape[1]))*sqrt(3)/2
 def source(B):
  c=np.cos(freq*B)**2; d=1-c
  mom=a@c+b@d
  assert abs(mom.sum()/2-rho)<1e-14
  return 2*rho/3-mom
 return rho,source

def run(N):
 rho,pi0=spectrum(N)
 def src(x):return 9*np.exp(-2*x)*pi0(x)
 def rhs(x,y):return np.r_[y[3:6],src(x)-2*y[3:6]-2*y[:3],y[:3]]
 sol=solve_ivp(rhs,[0,.6],np.zeros(9),dense_output=True,method='DOP853',rtol=2e-11,atol=2e-15,max_step=.005)
 assert sol.success
 err=0; rows=[]
 for B in [.02,.05,.1,np.log(1.2),.3,.6]:
  beta=sol.sol(B)[:3]; avg=sol.sol(B)[6:]/B; resp=beta-2*avg
  q=np.array([(resp[1]-resp[2])/2,(resp[2]-resp[0])/2,(resp[0]-resp[1])/2])
  def W(x):
   d=B-x;return np.exp(-d)*np.sin(d)-(1-np.exp(-d)*(np.cos(d)+np.sin(d)))/B
  integral=np.array([quad(lambda x:W(x)*src(x)[i],0,B,epsabs=1e-14,epsrel=1e-10)[0] for i in range(3)])
  err=max(err,np.max(abs(resp-integral)));assert abs(q.sum())<1e-15
  t=np.exp(B);u=1.5*rho*(t-1)/t**2; uavg=quad(lambda x:1.5*rho*(np.exp(-x)-np.exp(-2*x)),0,B)[0]/B
  p=u-uavg-beta/2+2*avg
  red=u+beta
  rows.append((B,q.tolist(),p.tolist(),red.tolist()))
 print('N',N,'rho',rho,'initial Pi/rho',pi0(0)/rho,'kernel max err',err,'beta@1.2',sol.sol(np.log(1.2))[:3],flush=True)
 print('rows',rows,flush=True)
 assert err<1e-11
 return rho,rows
if __name__=='__main__':
 allrows=[run(N) for N in (32,48,64,80)]
```
