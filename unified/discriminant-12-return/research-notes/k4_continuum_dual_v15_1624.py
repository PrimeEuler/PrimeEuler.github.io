import numpy as np
from fractions import Fraction as F
from scipy.linalg import cholesky
from k4_critical_budget_v15_1623 import critical
from k4_budget_sweep_v15_1622 import solve
from scipy.interpolate import CubicSpline

def kernels(t):
 s=t[:,None];r=t[None,:];m=np.maximum(s,r);l=np.minimum(s,r)
 return l*(m-l)*(1-m)/2*np.sign(r-s),l*l*(1-m)**2/2

def certify(N,s,b=F(371406646,10**11)):
 t=np.arange(N+1)/N; w=np.ones(N+1)/N; w[[0,-1]]/=2
 spl=CubicSpline(np.linspace(0,.5,len(s)+1),np.r_[-np.pi/2,s[:-1],0.]); z=np.exp(1j*np.where(t<=.5,spl(np.minimum(t,1-t)),-spl(np.minimum(t,1-t))))
 K,H=kernels(t); ld=10**8; ln=round(s[-1]*ld); lam=ln/ld
 mu=np.maximum(0,(z.conj()*((-1j*K-lam*H)@(w*z))).real)
 md=10**9; mi=np.ceil(mu*md).astype(np.int64); mu=mi/md
 W=np.sqrt(w); S=np.diag(mu)+W[:,None]*(lam*H+1j*K)*W[None,:]
 mine=np.linalg.eigvalsh(S)[0]; di=int(np.ceil(max(0,-mine)*md))+100
 delta=di/md
 M=w[:,None]*(lam*H+1j*K)*w[None,:]+np.diag(w*(mu+delta))
 L=cholesky(M,lower=True); q=10**12
 X=np.rint(L.real*q).astype(np.int64).astype(object); Y=np.rint(L.imag*q).astype(np.int64).astype(object)
 import math
 den=math.lcm(8*N**6*ld,2*N*md,8*N**5,q*q)
 i=np.arange(N+1,dtype=object); lo=np.minimum(i[:,None],i[None,:]); hi=np.maximum(i[:,None],i[None,:]); ww=np.full(N+1,2,dtype=object);ww[[0,-1]]=1
 wr=ww[:,None]*ww[None,:]
 RR=wr*lo**2*(N-hi)**2*ln*(den//(8*N**6*ld)); II=wr*lo*(hi-lo)*(N-hi)*np.sign(i[None,:]-i[:,None])*(den//(8*N**5))
 for j in range(N+1):RR[j,j]+=int(ww[j])*(int(mi[j])+di)*(den//(2*N*md))
 RR-=(X@X.T+Y@Y.T)*(den//(q*q)); II-=(Y@X.T-X@Y.T)*(den//(q*q))
 row=max(sum(abs(a)+abs(b) for a,b in zip(rr,ii)) for rr,ii in zip(RR,II)); residual=F(int(row),den)
 extra=2*N*residual
 err=F(1,4*N*N)+F(ln,ld)*F(5,16*N*N)
 dual=F(ln,ld)*b+sum(F(int(wi)*int(m),2*N*md) for wi,m in zip(ww,mi))+F(di,md)+extra
 print('CERT',N,'eig',mine,'shift',delta,'exact residual',float(residual),'extra',float(extra),'dual',float(dual),'kernel error',float(err),'upper',float(dual+err),flush=True)
 n=N; tt=(np.arange(n)+.5)/n; zz=np.exp(1j*np.where(tt<=.5,spl(np.minimum(tt,1-tt)),-spl(np.minimum(tt,1-tt))))
 qz=10**8; scale=.9999
 u=np.rint(zz.real*scale*qz).astype(np.int64); v=np.rint(zz.imag*scale*qz).astype(np.int64)
 assert max(int(a)**2+int(b)**2 for a,b in zip(u,v))<=qz*qz
 P=F(0); Hval=F(0)
 def mom(i,k):return F((i+1)**(k+1)-i**(k+1),(k+1)*n**(k+1))
 mm=[[mom(i,k) for k in range(6)] for i in range(n)]
 for i in range(n):
  a=F(i,n); row=mm[i]; Hval+=F(int(u[i])**2+int(v[i])**2,qz*qz)*sum(co*(row[k+3]-a**3*row[k])/3 for k,co in enumerate([1,-2,1]))
  for j in range(i+1,n):
   si=mm[i];rj=mm[j]; k=(si[1]*(rj[1]-rj[2])-si[2]*(rj[0]-rj[1]))/2; h=si[2]*(rj[0]-2*rj[1]+rj[2])/2
   P+=2*k*F(int(u[i])*int(v[j])-int(v[i])*int(u[j]),qz*qz); Hval+=2*h*F(int(u[i])*int(u[j])+int(v[i])*int(v[j]),qz*qz)
 assert Hval<=b
 print('WITNESS',N,float(P),float(Hval),'gap',float(dual+err-P),flush=True)
if __name__=='__main__':
 s=solve(12,budget=.003);s=solve(12,s,budget=.0035);s=solve(12,s,budget=.0037);s=np.r_[s[:-4],s[-1]]
 for n in (12,24,48):s=critical(n,s)
 for N in (64,128,256):certify(N,s)
