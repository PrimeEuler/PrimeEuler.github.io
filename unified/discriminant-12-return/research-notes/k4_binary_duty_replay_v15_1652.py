import numpy as np
from fractions import Fraction as F
from scipy.integrate import quad,solve_ivp
from scipy.linalg import expm
from scipy.optimize import brentq
c=.4281716764705712
k=4*c*c*(1-c)/(1-2*c*c)
z0=.31956231999045903
b=F(3,1000)
def sigma(t):
    if t>.5:return -sigma(1-t)
    if t<c:return 1.
    p=t*(1-t);return k*(1-2*t)*(1+2*p)/(12*p*p)
def schedule(n,order):
    # n cells per half; mirrored sequence ensures exact equal exposure
    out=[]
    for j in range(n):
        l=F(j,2*n);r=F(j+1,2*n); h=r-l
        avg=quad(sigma,float(l),float(r),points=[c] if l<c<r else None,epsabs=1e-14)[0]/float(h)
        f=F(round((1+avg)*5e7),10**8);f=max(F(0),min(F(1),f))
        if order=='center': parts=[(h*f/2,1),(h*(1-f),-1),(h*f/2,1)]
        else:parts=[(h*f,1),(h*(1-f),-1)]
        out.extend((d,s) for d,s in parts if d)
    out+= [(d,-s) for d,s in out[::-1]]
    merged=[]
    for d,s in out:
        if merged and merged[-1][1]==s:merged[-1]=(merged[-1][0]+d,s)
        else:merged.append((d,s))
    assert sum(d for d,s in merged)==1 and sum(d*s for d,s in merged)==0
    return merged
def coeff(seq):
    t=F(0); J=F(0); H=F(0); prefix=F(0)
    def V(x):return (x*x/2-x**3+x**4/2)/12
    def B(x):return x-x*x+x**3/3
    def C(x):return (x**4/4-2*x**5/5+x**6/6)/3
    for d,s in seq:
        r=t+d; J+=s*(V(r)-V(t));
        H+=s*prefix*(B(r)-B(t))+(C(r)-C(t))-t**3*(B(r)-B(t))/3
        prefix+=s*(r**3-t**3)/3;t=r
    return J,H
def replay(seq,z,eta,amp=1.):
    Y=np.vstack((np.zeros((2,2)),np.eye(2)))
    for d,s in seq:
        a=-np.sqrt(z)*amp;g=s*np.sqrt(1-z)*amp
        R=np.array([[a,g],[g,-a]])
        M=np.block([[np.zeros((2,2)),np.eye(2)],[-eta*R,np.zeros((2,2))]])
        Y=expm(float(d)*M)@Y
    D=Y[:2];return np.arctan2(D[1,0]-D[0,1],np.trace(D))/eta**2,(1-np.sqrt(np.linalg.det(D)))/eta**2
if __name__=='__main__':
    for order in ['edge','center']:
        for n in [4,8,16,32,64,128,256]:
            seq=schedule(n,order);J,h=coeff(seq);z=(b-h)/(F(1,180)-h)
            assert 0<z<1 and z/180+(1-z)*h==b
            P=2*np.sqrt(float(z*(1-z)))*float(J)
            p,H=replay(seq,float(z),.1)
            amp=1. if H<=float(b) else brentq(lambda a:replay(seq,float(z),.1,a)[1]-float(b),.99,1.,xtol=1e-12)-1e-9
            pp,hh=replay(seq,float(z),.1,amp)
            print(order,n,len(seq),'z',float(z),'weak',P,'H',float(b),'nonlinear',p,H,'amp',amp,'corrected',pp,hh,flush=True)
    def rhs(t,Y):
        e=complex(-np.sqrt(z0),np.sqrt(1-z0)*sigma(t));R=np.array([[e.real,e.imag],[e.imag,-e.real]])
        return np.r_[Y[4:],(-.1*R@Y[:4].reshape(2,2)).ravel()]
    Y=np.r_[np.zeros(4),np.eye(2).ravel()]
    for l,r in zip([0,c,1-c],[c,1-c,1]):Y=solve_ivp(rhs,(l,r),Y,rtol=2e-12,atol=2e-14).y[:,-1]
    D=Y[:4].reshape(2,2);print('relaxed nonlinear',np.arctan2(D[1,0]-D[0,1],np.trace(D))/.01,(1-np.sqrt(np.linalg.det(D)))/.01)
