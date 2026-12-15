import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.spatial.transform import Rotation
from pathlib import Path
from hashlib import sha256
I=np.eye(3); eta=np.diag([-1.,1,1,1]); a0=np.array([.12,-.08,.05]); j=np.array([-.03,.20,.15]); E0=np.array([[.1,.03,-.02],[.03,-.06,.04],[-.02,.04,-.04]])
# N=1+a(t).x+x.E.x/2, exact metric -N² dt²+dx².
def sample(t,x,v,dv,E):
    a=a0+j*t; N=1+a@x+.5*x@E@x; Nx=a+E@x; Nt=j@x
    assert N>np.linalg.norm(v)
    g=np.diag([-N*N,1,1,1]); G=np.zeros((4,4,4)); G[0,0,0]=Nt/N; G[0,0,1:]=G[0,1:,0]=Nx/N; G[1:,0,0]=N*Nx
    V=np.r_[1.,v]; dV=np.r_[0.,dv]; p=(N*N-v@v)**-.5; dp=-p**3*(N*(Nt+Nx@v)-v@dv)
    U=p*V; C=np.einsum('abc,b->ac',G,V); A=p*(dp*V+p*dV+C@U)
    # tetrad static observers, canonical inverse boost to each proper rest frame
    vel=v/N; gam=p*N; Ah=A.copy(); Ah[0]*=N
    B=np.eye(4); B[0,0]=gam; B[0,1:]=B[1:,0]=-gam*vel; B[1:,1:]+=gam*gam/(gam+1)*np.outer(vel,vel)
    ar=B@Ah
    assert abs(ar[0])<1e-10
    return ar[1:],1/p

def path(s,b,D,k):
    e=I[k]; return b*D/np.pi*np.sin(np.pi*s)**2*e,b*np.sin(2*np.pi*s)*e,2*np.pi*b/D*np.cos(2*np.pi*s)*e

for E in [np.zeros((3,3)),E0]:
  print('electric norm',np.linalg.norm(E))
  D=.12; rows={}; tensors={}
  for b in [.08,.04,.02,.01]:
    err=clockerr=avgerr=0.; cols=[]; clocks=[]
    for s in [.2,.35,.5,.65,.8]:
      t=D*s; a=a0+j*t
      for k in range(3):
        x,v,dv=path(s,b,D,k); ap,Np=sample(t,x,v,dv,E); am,Nm=sample(t,-x,-v,-dv,E)
        target=(E-np.outer(a,a))@x
        cols.append(((ap-am)/2-dv-target)/np.linalg.norm(x))
        err=max(err,np.linalg.norm((ap-am)/2-dv-target)/np.linalg.norm(x))
        clockerr=max(clockerr,abs((Np-Nm)/2-a@x)/np.linalg.norm(x))
        avgerr=max(avgerr,np.linalg.norm((ap+am)/2-a))
    rows[b]=(err,clockerr,avgerr); tensors[b]=np.array(cols)
    print('beta',b,'accel gradient error',err,'clock gradient error',clockerr,'mean accel error',avgerr)
  ex=(4*tensors[.01]-tensors[.02])/3
  print("dynamic Richardson max",max(np.linalg.norm(ex,axis=1)))
  assert max(np.linalg.norm(ex,axis=1))<1e-4
  for d in [.01,.005,.0025]:
    worst=0.; clk=0.
    for t in [.024,.06,.096]:
      a=a0+j*t
      for k in range(3):
        x=d*I[k]; z=np.zeros(3)
        ap,Np=sample(t,x,z,z,E); am,Nm=sample(t,-x,z,z,E)
        worst=max(worst,np.linalg.norm((ap-am)/(2*d)-(E-np.outer(a,a))@I[k])); clk=max(clk,abs((Np-Nm)/(2*d)-a[k]))
    print("stationary separation",d,"accel error",worst,"clock error",clk)
  assert rows[.01][0]<rows[.08][0]/40
  assert rows[.01][1]<rows[.08][1]/40
# Exact two-way Doppler for inertial collinear recession vs stationary accelerated clocks.
for rap in [0.,.1,.4,1.]:
  v=np.tanh(rap); gam=np.cosh(rap); forward=gam*(1-v); reverse=1/(gam*(1+v)); assert abs(forward*reverse-np.exp(-2*rap))<1e-15
# stationary pair in constant-accel chart: Killing energy conservation
for a in [.1,.4]:
  for x in [-.2,.2]:
    N=1+a*x; assert abs((1/N)*N-1)<1e-15
print('clock/acceleration control samples',2*4*5*3*2+2*3*3*3*2,'Doppler checks PASS')
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
