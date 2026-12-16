"""Independent frozen linear K4 mode evolution via log-time Green quadrature.
Only central diagonal curvature and stress; no full metric history or ray solve.
"""
import numpy as np
from scipy.fft import fftn, ifftn, fftshift, ifftshift, rfftn
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp
from math import sqrt,pi
import sys,json,time
stf=lambda x:x-x.mean(axis=0)
class Source:
 def __init__(self,N):
  self.N=N; x=(np.arange(N)-N//2)*4*pi/N;X=x[:,None,None];Y=x[None,:,None];Z=x[None,None,:]
  f=lambda x:np.where(abs(x)<1,(1-x*x)**3,0.)
  fp=lambda x:np.where(abs(x)<1,-6*x*(1-x*x)**2,0.)
  E=.1*np.array(np.broadcast_arrays(.5*f(X)*fp(Y/2)*f(Z),-fp(X)*f(Y/2)*f(Z),np.zeros((N,N,N))))
  j=np.rint(np.fft.fftfreq(N)*N).astype(int);self.j=j;self.idx=j%(2*N)
  q=np.array(np.meshgrid(j/2,j/2,j/2,indexing='ij'));self.q=q;self.k2=k2=np.sum(q*q,axis=0);self.k=k=np.sqrt(k2);self.safe=np.where(k2>0,k2,1);self.n=n=q/np.sqrt(self.safe);self.mask=np.all(abs(q)<N/4,axis=0);self.active=self.mask&(k2>0)
  H=fftn(E,axes=(1,2,3),workers=2);H-=n*np.einsum('i...,i...->...',n,H);H[:,~self.mask]=0; self.H=H;self.curl=1j*np.cross(q,H,axis=0)
  self.phase=(-1.)**(j[:,None,None]+j[None,:,None]+j[None,None,:]);self.phase*=self.mask
 def inv(self,C):
  N=self.N;return ifftn(ifftshift(np.pad(fftshift(C),[(N//2,N//2)]*3))*8,workers=2).real.copy()
 def fft(self,x):
  c=fftn(x,workers=2)/(2*self.N)**3;return c[np.ix_(self.idx,self.idx,self.idx)]*self.mask
 def src(self,s,endpoint=False):
  xi=sqrt(3)*s;sn=np.divide(np.sin(self.k*xi),self.k,out=np.zeros_like(self.k),where=self.k>0)
  E=[self.inv(self.H[i]*np.cos(self.k*xi)) for i in range(3)];B=[self.inv(-self.curl[i]*sn) for i in range(3)]
  # stress from six independent dealiased products (diagonal + offdiag)
  d=np.array([self.fft(E[i]*E[i]+B[i]*B[i]) for i in range(3)]);r=d.sum(axis=0)/2;Td=r-d;Tn=Td*self.n
  for i,j in [(0,1),(0,2),(1,2)]:
   v=-self.fft(E[i]*E[j]+B[i]*B[j]);Tn[i]+=v*self.n[j];Tn[j]+=v*self.n[i]
  Tnn=np.sum(Tn*self.n,axis=0);Tnp=Tn-self.n*Tnn;tt=Td-2*self.n*Tn+self.n**2*Tnn-(1-self.n**2)*(r-Tnn)/2
  Pi=stf(Td[:,0,0,0].real)
  for a in [r,Tnn]:a[~self.active]=0
  for a in [Tnp,tt]:a[:,~self.active]=0
  F=None
  if endpoint:
   F=np.array([self.fft(E[(i+1)%3]*B[(i+2)%3]-E[(i+2)%3]*B[(i+1)%3]) for i in range(3)]);F[:,~self.active]=0
  return r,Tnn,Tnp,tt,Pi,Td,F
 def evaluate(self,t,m):
  s=np.log(t);k2=self.k2;k=self.k;q=self.q;n=self.n;mask=self.active;safe=self.safe
  # linear mode positions and derivatives in s, only diagonal TT needed
  P=np.zeros_like(self.H[0]);Ps=P.copy();v=np.zeros_like(self.H);vs=v.copy();h=v.copy();hs=v.copy();sh=np.zeros(3);shs=sh.copy()
  ws=[np.sqrt(1+k2),np.sqrt(1+1.5*k2),np.sqrt(1+3*k2),1.]
  if s>0:
   nodes,weights=leggauss(m)
   for u,w in zip((nodes+1)*s/2,weights*s/2):
    r,tn,tp,tt,Pi,_,_=self.src(u);d=s-u;fac=w*np.exp(-d-2*u)
    forces=[9*(3*tn-r)/(2*safe),-18j*tp/np.sqrt(safe),18*tt,9*Pi]
    for y,ys,omega,force in zip([P,v,h,sh],[Ps,vs,hs,shs],ws,forces):
     g=np.sin(omega*d)/omega;y+=fac*g*force;ys+=fac*(np.cos(omega*d)-g)*force
  r,tn,tp,tt,Pi,Td,F=self.src(s,True);Fn=np.sum(n*F,axis=0);Fp=F-n*Fn
  Pdd=(-3*Ps-(2+k2)*P+9*(3*tn-r)/(2*safe*t*t))/t**2
  Vdd=(-3*vs-(2+1.5*k2)*v-18j*tp/(np.sqrt(safe)*t*t))/t**2
  Hdd=(-3*hs-(2+3*k2)*h+18*tt/t**2)/t**2
  shdd=(-3*shs-2*sh+9*Pi/t**2)/t**2
  jb=-1j*sqrt(3)*k*Fn/t;jbd=(-3*k2*tn+1j*sqrt(3)*k*Fn)/t**2
  phi=((t*t*Pdd+2*Ps)/3-3*r/t**2-3*jbd/(2*safe))/(1+k2)
  psi=((k2*P-Ps)/3-3*r/(2*t**2)+3*jb/(2*safe*t))/(1+k2)
  phi[~mask]=0;psi[~mask]=0
  Fpd=-1j*sqrt(3)*k*tp/t
  Bvd=(4*(vs/t+t*Vdd)/sqrt(3)+18*(Fpd/t**2-2*Fp/t**3))/(4+3*k2)
  bp=t/sqrt(3)*Bvd;hp=(t*t*Hdd+hs)/3;shp=(t*t*shdd+shs)/3
  def at(a):return np.sum(a*self.phase,axis=(-3,-2,-1)).real
  W=1.5/t**2*stf(at(-q*q*(phi+psi)-hp/2+k2*h/2-1j*q*bp)-shp)
  U=stf(at(-2*q*q*P-2j*q*v-h)-2*sh)
  sol=U/t**2;em=9/t**4*stf(at(Td));Ptot=sol+em
  return dict(W=W.tolist(),Wnorm=float(np.linalg.norm(W)),solid=sol.tolist(),EM=em.tolist(),D=float(np.linalg.norm(Ptot)/(2*np.linalg.norm(W))),Q=(-(np.roll(Ptot,-1)-np.roll(Ptot,-2))/12).tolist())

def curvature_control():
 # Full linearized Riemann contraction in conformal Minkowski space.
 rng=np.random.default_rng(2668); eta=np.diag([-1.,1.,1.,1.]);err=0.
 for _ in range(100):
  q=rng.normal(size=3);k2=q@q;n=q/np.sqrt(k2);P=np.eye(3)-np.outer(n,n)
  M=[];pots=[];vectors=[];tensors=[]
  for d in range(3):
   phi,psi=rng.normal(size=2);B=P@rng.normal(size=3);A=rng.normal(size=(3,3));A=P@(A+A.T)/2@P;A-=P*np.trace(A)/2
   g=np.zeros((4,4),complex);g[0,0]=-2*phi;g[0,1:]=g[1:,0]=-B;g[1:,1:]=-2*psi*np.eye(3)+A
   M.append(g);pots.append(phi+psi);vectors.append(B);tensors.append(A)
  dd=np.empty((4,4,4,4),complex);dd[0,0]=M[2]
  for i in range(3):
   dd[0,i+1]=dd[i+1,0]=1j*q[i]*M[1]
   for j in range(3):dd[i+1,j+1]=-q[i]*q[j]*M[0]
  R=np.empty((4,4,4,4),complex)
  for a,b,c,d in np.ndindex(4,4,4,4):R[a,b,c,d]=(dd[b,c,a,d]+dd[a,d,b,c]-dd[b,d,a,c]-dd[a,c,b,d])/2
  Ric=np.einsum('ac,abcd->bd',eta,R);A=R[1:,0,1:,0]+Ric[1:,1:]/2;actual=A-np.eye(3)*np.trace(A)/3
  B= -np.outer(q,q)*pots[0]/2-(tensors[2]-k2*tensors[0])/4-1j*(np.outer(q,vectors[1])+np.outer(vectors[1],q))/4
  expect=B-np.eye(3)*np.trace(B)/3;err=max(err,np.max(abs(actual-expect)))
 assert err<1e-12;print('100 full curvature contraction controls max',err,flush=True)

def control():
 rng=np.random.default_rng(2667);err=0.
 for _ in range(50):
  lam=rng.uniform(2,300);s=rng.uniform(.001,.08);a,b,c=rng.normal(size=3);f=lambda u:np.exp(-2*u)*(a+b*np.sin(c*u));omega=np.sqrt(lam-1)
  nod,w=leggauss(16);u=(nod+1)*s/2;w=w*s/2;d=s-u;g=np.sin(omega*d)/omega
  Y=np.array([np.sum(w*np.exp(-d)*g*f(u)),np.sum(w*np.exp(-d)*(np.cos(omega*d)-g)*f(u))]);ref=solve_ivp(lambda u,y:[y[1],-2*y[1]-lam*y[0]+f(u)],(0,s),[0.,0.],method='DOP853',rtol=1e-13,atol=1e-15).y[:,-1]
  err=max(err,np.max(abs(Y-ref)))
 assert err<1e-12;print('50 oscillator controls max',err,flush=True)
if __name__=='__main__':
 curvature_control();control();N=int(sys.argv[1]);m=int(sys.argv[2]);src=Source(N)
 for t in map(float,sys.argv[3:] or ['1','1.02','1.04','1.06']):
  start=time.time();r=src.evaluate(t,m);print(json.dumps(dict(N=N,m=m,t=t,**r)),flush=True);print('seconds',time.time()-start,flush=True)
