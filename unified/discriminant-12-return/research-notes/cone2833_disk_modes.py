"""Cross-tidal m=2 Dirichlet disk modes and snapshot optical transfer.
Dimensionless Omega=omega*R*sqrt(m/mu), c=1; mu=lambda=1, R=8.
Mass-proportional damping Gamma=gamma*R*sqrt(m/mu), e^{-i omega t}.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss, Legendre
from scipy.linalg import eigh
from scipy.special import jv,jvp
from scipy.optimize import brentq
R=8.;L=5.;h=.5;lam=mu=1.
H=np.array([[0.,1.],[1.,0.]])
I=np.eye(2)
qvals=np.arange(2.,8.)
oldweights=np.array([-3.75,10.5,-9.75,3.,0.,0.])
newweights=np.array([-2147/40,3987/16,-1861/4,3493/8,-1647/8,3119/80])
def basis(x,N):
    s=x/R;z=s@s;q=s@H@s;hs=H@s
    a=[];g=[]
    for typ in (0,1):
        f=hs if typ==0 else s*q
        df=H if typ==0 else I*q+2*np.outer(s,hs)
        for k in range(N):
            P=Legendre.basis(k);v=P(2*z-1);pv=P.deriv()(2*z-1)
            p=(1-z)*v;dp=-v+2*(1-z)*pv
            a.append(p*f);g.append((p*df+2*dp*np.outer(f,s))/R)
    return np.array(a),np.array(g)
def xi(x):
    return (2*x*(x@H@x)-(x@x)*(H@x))/6
def make(N):
    k=np.zeros((2*N,2*N));mass=np.zeros_like(k);F=np.zeros(2*N);chart=F.copy()
    zs,ws=leggauss(max(24,2*N+8))
    for zz,ww in zip(zs,ws):
        r=R*np.sqrt((1+zz)/2);dv=np.pi*R*R*ww/(2*16)
        for th in 2*np.pi*np.arange(16)/16:
            x=r*np.array([np.cos(th),np.sin(th)])
            a,g=basis(x,N);e=(g+g.transpose(0,2,1))/2;tr=np.trace(e,axis1=1,axis2=2)
            k+=dv*(2*mu*np.einsum('aij,bij->ab',e,e)+lam*np.outer(tr,tr))
            mass+=dv*(a@a.T)/(R*R)
            F-=dv*(a@(H@x))
            chart+=dv*(a@xi(x))/(R*R)
    k=(k+k.T)/2;mass=(mass+mass.T)/2
    lamv,V=eigh(k,mass)
    assert np.min(lamv)>0
    # static response per unit m (B=1)
    a0=np.zeros(2*N);a0[0]=-R**3/(4*(lam+3*mu))
    assert np.linalg.norm(k@a0-F)/np.linalg.norm(F)<5e-10
    rows=[]
    for q in qvals:
        D=np.sqrt(q);p=h*(q-1);y=2*h*D
        P=np.array([p,y]);S=np.array([L,y]);u=np.array([-1.,0.]);v=-P/(h*(q+1))
        bP=basis(P,N)[0];bS=basis(S,N)[0]
        dt=2*bP@(u-v)-2*bS@u
        rows.append((1+q)*dt/D)
    O=np.array(rows)
    assert abs(oldweights@O@a0)<1e-7 and abs(newweights@O@a0)<2e-7
    return k,mass,F,chart,lamv,V,a0,O
def roots():
    def det(o):
        a=o/np.sqrt(lam/mu+2);b=o
        return 4*jv(2,a)*jv(2,b)-a*b*jvp(2,a)*jvp(2,b)
    grid=np.linspace(.2,35,4000);rt=[]
    for x,y in zip(grid[:-1],grid[1:]):
        if det(x)*det(y)<0:rt.append(brentq(det,x,y))
    return np.array(rt)
def response(sys,om,m,Gamma=0.):
    k,M,F,C,e,V,a0,O=sys
    z=om*om+1j*Gamma*om
    # solve for departure from exact static result, avoid cancellation at low frequency
    da=np.linalg.solve(k-z*M,z*(M@(m*a0))+om*om*C)
    return 1+oldweights@O@da,1+newweights@O@da
if __name__=='__main__':
    er=roots()
    print('Bessel clamped m=2 eigenfrequencies Omega',er[:5],flush=True)
    for N in (3,5,7,9,11):
        sys=make(N);om=np.sqrt(sys[4])
        print('Galerkin radial degree count',N,'Omega',om[:5],'max first-3 root error',np.max(abs(om[:3]-er[:3])),flush=True)
    assert np.max(abs(om[:3]-er[:3]))<1e-6
    print('stencil noise weights Euclidean norms',np.linalg.norm(oldweights),np.linalg.norm(newweights))
    # snapshot error depends on material ratio, not solely frequency.
    for m in (100.,1e6):
        for w in (.001,.002,.01,.05,.1,.5,1.):
            a,b=response(sys,w,m)
            print('snapshot m/mu',m,'Omega',w,'old error',float(abs(a-1)),'extended error',float(abs(b-1)),flush=True)
        cexact=-115*m/65536-3/512
        est=(response(sys,.001,m)[0].real-1)/1e-6
        assert abs(est-cexact)/abs(cexact)<1e-5
        print('low-frequency coefficient analytic and numerical',cexact,est)
    # Characterize first quadrupole branch with damping, not a source law.
    reson=er[0]
    for om in (.8*reson,.95*reson,reson,1.05*reson,1.2*reson):
        a,b=response(sys,om,1e4,.08)
        print('damped m=1e4 Gamma=.08 Omega',om,'old gain/phase(deg)',abs(a),np.angle(a,deg=True),'extended gain/phase',abs(b),np.angle(b,deg=True),flush=True)
    # off-resonance convergence of optical transfer at modest frequencies
    for w in (.4,2.,.95*reson):
        a=response(make(9),w,1e4,.08)
        b=response(sys,w,1e4,.08)
        rel=max(abs(x-y)/max(1,abs(y)) for x,y in zip(a,b))
        print('response basis convergence Omega',w,rel)
        assert rel<2e-6
