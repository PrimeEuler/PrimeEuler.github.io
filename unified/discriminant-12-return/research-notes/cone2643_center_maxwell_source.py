import numpy as np
import sympy as s
from scipy.fft import fftn,ifftn,fftshift,ifftshift
from math import sqrt,pi
from pathlib import Path
from hashlib import sha256
# Exact Kirchhoff spherical mean inside compact polynomial support, xi<1.
x,y,z,h=s.symbols('x y z h',real=True)
f=lambda x:(1-x*x)**3
chi=f(x)*f(y/2)*f(z)
curl=-s.Rational(1,10)*(s.diff(chi,x,2)+s.diff(chi,y,2))
mean=0
for (i,j,k),v in s.Poly(curl,x,y,z).terms():
    if any(a%2 for a in (i,j,k)): continue
    df=lambda a:s.factorial2(a-1) if a else 1
    mean+=v*h**(i+j+k)*df(i)*df(j)*df(k)/s.factorial2(i+j+k+1)
Bz=s.expand(-h*mean)
print('continuum Bz(xi)=',Bz)
assert s.diff(Bz,h).subs(h,0)==-s.Rational(3,4)
# Sequential padded FFT stress diagonal; original Nyquist mask, mean retained.
def source(N,t):
    x=(np.arange(N)-N//2)*4*pi/N; X=x[:,None,None]; Y=x[None,:,None]; Z=x[None,None,:]
    f=lambda x:np.where(abs(x)<1,(1-x*x)**3,0.)
    fp=lambda x:np.where(abs(x)<1,-6*x*(1-x*x)**2,0.)
    E0=.1*np.array(np.broadcast_arrays(.5*f(X)*fp(Y/2)*f(Z),-fp(X)*f(Y/2)*f(Z),np.zeros((N,N,N))))
    j=np.rint(np.fft.fftfreq(N)*N).astype(int); q=np.array(np.meshgrid(j/2,j/2,j/2,indexing='ij')); k=np.sqrt(np.sum(q*q,axis=0)); n=np.divide(q,k,out=np.zeros_like(q),where=k>0)
    H=fftn(E0,axes=(1,2,3)); H-=n*np.einsum('i...,i...->...',n,H); mask=np.all(abs(q)<N/4,axis=0); H[:,~mask]=0
    curl=1j*np.cross(q,H,axis=0); xi=sqrt(3)*np.log(t); sn=np.divide(np.sin(k*xi),k,out=np.zeros_like(k),where=k>0)
    phase=(-1.)**(j[:,None,None]+j[None,:,None]+j[None,None,:]); idx=j%(2*N)
    diag=[]; raw=[]; fields=[]
    for a in range(3):
        accum=0.; rawacc=0.; loc=[]
        for C in (H[a]*np.cos(k*xi),-curl[a]*sn):
            val=np.sum(C*phase).real/N**3; loc.append(val); rawacc+=val*val
            pad=ifftshift(np.pad(fftshift(C),[(N//2,N//2)]*3))*8
            V=ifftn(pad).real; del pad
            coeff=fftn(V*V)/(2*N)**3; del V
            accum+=np.sum(coeff[np.ix_(idx,idx,idx)]*mask*phase).real; del coeff
        diag.append(accum); raw.append(rawacc); fields.append(loc)
    fac=9/t**4; diag=np.array(diag); raw=np.array(raw)
    return fac*(diag.sum()/2-diag),fac*(raw.sum()/2-raw),np.array(fields)
stf=lambda x:x-np.mean(x)
archive={24:[.045180749260395205,-.041733374148369626,.040505225914035284],32:[.026021824894084757,-.020758022321582345,.020724593640593925]}
t=1.02; xi=sqrt(3)*np.log(t); bz=float(Bz.subs(h,xi)); exact=9/t**4*bz*bz*np.array([.5,.5,-.5]); print('continuum',xi,bz,exact,'STF norm',np.linalg.norm(stf(exact)))
for N in [16,24,32,48,64,80,96]:
    ret,raw,fields=source(N,t); print('N',N,'retained',ret,'STF norm',np.linalg.norm(stf(ret)),'raw',raw,'Bz',fields[2,1],'ret-error',np.linalg.norm(stf(ret-exact)),flush=True)
    if N in archive: assert np.max(abs(ret-archive[N]))<1e-12
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
