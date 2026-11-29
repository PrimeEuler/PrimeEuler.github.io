import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import minimize_scalar,brentq
c=.4281716740068322;k=.6621036032049725;b=.003;ref=.004684587174002347
def phase(t,M,d):
    if t>.5:return np.pi-phase(1-t,M,d)
    a=np.pi/2+4*k*(d-.5); start=d-a/M
    if t<start:return 0.
    if t<d:return M*(t-start)
    return np.pi/2+4*k*(t-.5)
def coeff(M,d):
    a=np.pi/2+4*k*(d-.5);start=d-a/M
    edges=sorted(set([0,start,d,.5,1-d,1-start,1]))
    def rhs(t,y):
        e=np.cos(phase(t,M,d));return [t*t*e,t*(1-t)*(1-2*t)*e/12,(1-t)**2*e*y[0]]
    Y=np.zeros(3)
    for l,r in zip(edges,edges[1:]):
        if r>l:Y=solve_ivp(rhs,(l,r),Y,rtol=2e-12,atol=2e-14).y[:,-1]
    J,h=Y[1:];h0=1/180
    zz=[0,1,.5,h/(h+h0),np.clip((b-h)/(h0-h),0,1)]
    def val(z):return 2*np.sqrt(z*(1-z))*J*min(1,b/(z*h0+(1-z)*h))
    z=max(zz,key=val);s2=min(1,b/(z*h0+(1-z)*h));return val(z),z,s2,start,J,h
def sig(t):
    p=t*(1-t);return k*(1-2*t)*(1+2*p)/(12*p*p)
def phi(t):return np.arccos(sig(t))
def build(M):
    dmax=brentq(lambda d:d-phi(d)/M-c,c,.5)
    def gap(d):
        l=d-phi(d)/M
        return np.sin(phi(d))/M-(c-l)-quad(sig,c,d,epsabs=1e-14)[0]
    d=brentq(gap,c,dmax,xtol=1e-15);l=d-phi(d)/M
    def sigma(t):
        if t>.5:return -sigma(1-t)
        if t<l:return 1.
        if t<d:return np.cos(M*(t-l))
        return sig(t)
    edges=[0,l,c,d,.5,1-d,1-c,1-l,1]
    def rhs(t,y):
        e=sigma(t);return [t*t*e,t*(1-t)*(1-2*t)*e/12,(1-t)**2*e*y[0]]
    Y=np.zeros(3)
    for a,r in zip(edges,edges[1:]):Y=solve_ivp(rhs,(a,r),Y,rtol=3e-13,atol=3e-15).y[:,-1]
    J,h=Y[1:];z=(b-h)/(1/180-h);P=2*np.sqrt(z*(1-z))*J
    print(M,l,d,gap(d),z,P,ref-P,(ref-P)*M**3)
if __name__=='__main__':
    for M in [4,8,16,32,64,128,256,512]:
        lower=(np.pi/2-2*k)/(M-4*k)
        rr=minimize_scalar(lambda d:-coeff(M,d)[0],bounds=(max(0,lower),.5),method='bounded',options={'xatol':1e-12})
        candidates=[max(0,lower),rr.x,.5];d=max(candidates,key=lambda d:coeff(M,d)[0]);P,z,s2,start,J,h=coeff(M,d)
        print(M,d,start,P,z,s2,1-P/ref,flush=True)
    for M in [32,64,128,256,512]:build(M)
