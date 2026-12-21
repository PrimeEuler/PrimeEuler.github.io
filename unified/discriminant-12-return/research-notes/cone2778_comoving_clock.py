"""First-order finite photon/held-comoving-mirror/central-clock functional.
No Fermi-fixed/free mirror or nonlinear K4 ray certification.
Small retained-band diagnostic uses unchanged AnalyticSource and Green integration.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.integrate import solve_ivp,quad
from cone2684_screened_weyl import AnalyticSource
from math import sqrt
from sys import argv
def metric(src,s,m):
    t=np.exp(s);k2=src.k2;k=src.k;safe=src.safe;n=src.n
    p=np.zeros_like(src.H[0]);ps=p.copy()
    v=np.zeros_like(src.H);vs=v.copy();h=v.copy();hs=v.copy();sh=np.zeros(3)
    ws=[np.sqrt(1+k2),np.sqrt(1+1.5*k2),np.sqrt(1+3*k2),1.]
    if s>0:
        nodes,w=leggauss(m)
        for u,ww in zip((nodes+1)*s/2,w*s/2):
            r,tn,tp,tt,Pi,_,_=src.src(u);d=s-u;fac=ww*np.exp(-d-2*u)
            for y,ys,omega,force in zip((p,v,h,sh),(ps,vs,hs,None),ws,(9*(3*tn-r)/(2*safe),-18j*tp/np.sqrt(safe),18*tt,9*Pi)):
                g=np.sin(omega*d)/omega
                y+=fac*g*force
                if ys is not None:ys+=fac*(np.cos(omega*d)-g)*force
    r,tn,tp,_,_,_,F=src.src(s,True)
    Fn=np.sum(n*F,axis=0);Fp=F-n*Fn
    pss=-2*ps-(2+k2)*p+9*(3*tn-r)/(2*safe*t*t)
    rs=-1j*sqrt(3)*k*Fn;rss=-3*k2*tn
    phi=((pss+ps)/3-3*r/t**2-3*(rss-rs)/(2*safe*t**2))/(1+k2)
    psi=((k2*p-ps)/3-3*r/(2*t*t)+3*rs/(2*safe*t*t))/(1+k2)
    phi[~src.active]=0;psi[~src.active]=0
    B=(4*vs/sqrt(3)+18*Fp/t**2)/(4+3*k2)
    mean_r=np.sum(abs(src.H/src.N**3)**2)/2
    hom=1.5*mean_r*(t-1)/t**2
    return phi,psi,B,h,sh+hom
def run(N,m,n,t0,X):
    src=AnalyticSource(N);xi0=sqrt(3)*np.log(t0)
    tr=t0*np.exp(2*X/sqrt(3));out=np.zeros(3);clk=0.
    xs,ws=leggauss(n)
    for leg in (0,1):
        sign=1-2*leg
        for u,w in zip((xs+1)*X/2+leg*X,ws*X/2):
            s=(xi0+u)/sqrt(3);r=u if leg==0 else 2*X-u
            phi,psi,B,h,mean=metric(src,s,m)
            clk+=w*np.exp(s)/sqrt(3)*np.sum(phi*src.phase).real
            for i in range(3):
                phase=src.phase*np.exp(1j*src.q[i]*r)
                out[i]+=w*(np.sum((-phi-psi-sign*B[i]+h[i]/2)*phase).real+mean[i])
    val=tr/sqrt(3)*out+clk
    print('N,m,n,t0,X',N,m,n,t0,X,'deltaT',*[format(v,'.12g') for v in val],
          'axis difference x-y',format(val[0]-val[1],'.12g'),flush=True)
    return val
def manufactured():
    # Generic smooth conformal 1+1 perturbation, held comoving endpoints.
    t0=1.06;X=.15;xi0=sqrt(3)*np.log(t0);tr=t0*np.exp(2*X/sqrt(3))
    def fields(xi,x):
        return .2*np.cos(x+xi),.1*np.sin(2*x-xi),.15*np.sin(x)*np.cos(xi),.3*np.cos(x*xi)
    def exact(e):
        xi=xi0
        for leg in (0,1):
            sig=1-2*leg
            def rhs(u,y):
                x=u if leg==0 else X-u
                ph,ps,b,h=fields(y[0],x)
                A=1+2*e*ph;C=1-2*e*ps+e*h
                return [(-e*sig*b+sqrt(e*e*b*b+A*C))/A]
            xi=solve_ivp(rhs,(0,X),[xi],rtol=2.3e-14,atol=1e-15).y[0,-1]
        return quad(lambda z:np.exp(z/sqrt(3))/sqrt(3)*sqrt(1+2*e*fields(z,0)[0]),xi0,xi,epsabs=1e-13)[0]
    def integrand(u):
        sig=1 if u<=X else -1;x=min(u,2*X-u)
        ph,ps,b,h=fields(xi0+u,x)
        return tr/sqrt(3)*(-ph-ps-sig*b+h/2)+np.exp((xi0+u)/sqrt(3))/sqrt(3)*fields(xi0+u,0)[0]
    predicted=quad(integrand,0,2*X,points=[X],epsabs=1e-13)[0]
    errors=[]
    for e in (.01,.005,.0025):
        numerical=(exact(e)-exact(-e))/(2*e)
        errors.append(abs(numerical-predicted))
    assert errors[2]<errors[0]/10 and errors[2]<1e-6
    print('manufactured held-comoving clock first-order formula',predicted,'central differences errors',errors,flush=True)
if __name__=='__main__':
    manufactured()
    if len(argv)>1:run(int(argv[1]),int(argv[2]),int(argv[3]),float(argv[4]),float(argv[5]))
