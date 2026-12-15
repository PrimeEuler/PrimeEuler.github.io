"""Initial K4 linearized Weyl constraint, source-only and continuum Fourier sum."""
import numpy as np
import sympy as s
import mpmath as mp
from scipy.fft import fftn,ifftn,fftshift,ifftshift
from pathlib import Path
from hashlib import sha256
from math import pi
stf=lambda x:x-np.mean(x)
k,r,Tnn=s.symbols('k r Tnn',positive=True)
phi=((s.Rational(3,2)*(3*Tnn-r)/k**2)-3*r+s.Rational(9,2)*Tnn)/(1+k*k)
psi=-s.Rational(3,2)*r/(1+k*k)
assert s.simplify(s.Rational(9,2)*Tnn-s.Rational(3,2)*r-k*k*(phi+psi)-3*r*k*k/(1+k*k))==0

def sampled(N):
    x=(np.arange(N)-N//2)*4*pi/N; X=x[:,None,None];Y=x[None,:,None];Z=x[None,None,:]
    f=lambda x:np.where(abs(x)<1,(1-x*x)**3,0.)
    fp=lambda x:np.where(abs(x)<1,-6*x*(1-x*x)**2,0.)
    E=.1*np.array(np.broadcast_arrays(.5*f(X)*fp(Y/2)*f(Z),-fp(X)*f(Y/2)*f(Z),np.zeros((N,N,N))))
    j=np.rint(np.fft.fftfreq(N)*N).astype(int); q=np.array(np.meshgrid(j/2,j/2,j/2,indexing='ij')); k2=np.sum(q*q,axis=0); mask=np.all(abs(q)<N/4,axis=0)
    H=fftn(E,axes=(1,2,3)); del E
    dot=np.divide(np.einsum('i...,i...->...',q,H),k2,out=np.zeros_like(H[0]),where=k2>0)
    H-=q*dot; H[:,~mask]=0; del dot
    idx=j%(2*N); phase=(-1.)**(j[:,None,None]+j[None,:,None]+j[None,None,:]); weight=phase*mask
    rho=np.zeros_like(H[0]); local=[]
    for C in H:
        pad=ifftshift(np.pad(fftshift(C),[(N//2,N//2)]*3))*8
        V=ifftn(pad).real; del pad
        coeff=fftn(V*V)/(2*N)**3; del V
        c=coeff[np.ix_(idx,idx,idx)]; del coeff
        local.append(np.sum(c*weight).real); rho+=c/2
    local=np.array(local); T=local.sum()/2-local
    G=np.array([np.sum(rho*weight*q[i]**2/(1+k2)).real for i in range(3)])
    W=4.5*stf(G-T)
    return W,9*np.linalg.norm(stf(T)),4.5*stf(G)
mp.mp.dps=60
x=s.symbols('x'); F=(1-x*x)**6; D=36*x*x*(1-x*x)**4

def coeff(poly,scale,J):
    P=s.Poly(poly,x); deg=P.degree(); deriv=[s.diff(poly,x,n) for n in range(deg+1)]
    end=[mp.mpf(str(v.subs(x,1))) for v in deriv]
    start=[mp.mpf(str(v.subs(x,-1))) for v in deriv]
    out=[]
    for j in range(J+1):
        a=mp.mpf(j)*scale/2
        if j==0: val=mp.mpf(str(s.integrate(poly,(x,-1,1))))
        else:
            val=sum((-1)**n*(end[n]*mp.exp(1j*a)-start[n]*mp.exp(-1j*a))/(1j*a)**(n+1) for n in range(deg+1)).real
        out.append(float(val*scale/(4*mp.pi)))
    return np.r_[out[:0:-1],out]

def tail(poly,scale,J,p):
    P=s.Poly(s.diff(poly,x,p),x)
    integ=sum(abs(c)*s.Rational(2,i[0]+1) for i,c in P.terms())
    return float(integ)*scale**(1-p)*2**p/(2*pi*(p-1)*J**(p-1))

def continuum(J):
    f=coeff(F,1,J); g=coeff(F,2,J); d=coeff(D,1,J); e=coeff(D,2,J)/4
    tails=[tail(F,1,J,6),tail(F,2,J,6),tail(D,1,J,4),tail(D,2,J,4)/4]
    totals=[np.sum(abs(a))+b for a,b in zip([f,g,d,e],tails)]
    def bound(ids):
        return sum(tails[i]*totals[j]*totals[k] for i,j,k in [ids,(ids[1],ids[0],ids[2]),(ids[2],ids[0],ids[1])])
    rho_tail=.005*(bound((0,3,0))+bound((2,1,0)))
    q=(np.arange(-J,J+1)/2)**2; yz=q[:,None]+q[None,:]; acc=np.zeros(3); r0=0.
    for i in range(len(q)):
        rho=.005*(f[i]*e[:,None]+d[i]*g[:,None])*f[None,:]
        base=rho/(1+q[i]+yz)
        acc+=np.array([np.sum(base)*q[i],np.sum(base*q[:,None]),np.sum(base*q[None,:])]); r0+=np.sum(rho)
    W=4.5*stf(acc)
    return W,3*rho_tail,r0
if __name__=='__main__':
    import sys
    for N in map(int,sys.argv[1:]):
        w,st,g=sampled(N); print('sample',N,'W',w,'norm',np.linalg.norm(w),'stress',st,'density-only',g,flush=True)
    for J in [32,64,128,256]:
        w,b,r=continuum(J); print('continuum',J,'W',w,'norm',np.linalg.norm(w),'component-tail-bound',b,'density partial',r,flush=True)
    print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
