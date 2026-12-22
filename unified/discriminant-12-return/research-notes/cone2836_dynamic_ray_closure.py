"""Moving-mirror dynamic closure and timing derivative control.
Manufactured time-dependent isotropic metric, finite coordinate map.
Exact Hamiltonian direction in scalar isotropic metric; boosts to instantaneous
mirror rest frame (normal transformation correct through first order).
Ideal active retro steering for return to source worldline.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from numpy.polynomial.legendre import leggauss,Legendre
from cone2833_disk_modes import make,R,L,h,H,I
from cone2835_frequency_stencil import retarded,T0,delta
N=7;MAT=1000.;GAMMA=.08
sys=make(N)
polys=[Legendre.basis(k) for k in range(N)];derivs=[z.deriv() for z in polys]
gn,gw=leggauss(20)
def bas(x):
    s=x/R;z=s@s;hs=H@s;q=s@hs
    pp=np.array([(1-z)*f(2*z-1) for f in polys])
    pd=np.array([-f(2*z-1)+2*(1-z)*df(2*z-1) for f,df in zip(polys,derivs)])
    aa=[];gg=[]
    for f,df in ((hs,H),(s*q,I*q+2*np.outer(s,hs))):
        aa.append(pp[:,None]*f)
        gg.append((pp[:,None,None]*df+2*pd[:,None,None]*np.outer(f,s))/R)
    return np.concatenate(aa),np.concatenate(gg)
def xi_jac(x):
    Hx=H@x;q=x@Hx;r=x@x
    return (2*x*q-r*Hx)/6,(2*I*q+4*np.outer(x,Hx)-2*np.outer(Hx,x)-r*H)/6
def lorentz(k,V):
    # boost into frame moving with velocity V, unit photon momentum.
    v2=V@V
    if v2<1e-30:return k.copy()
    ga=1/np.sqrt(1-v2);kd=k@V
    p=k+((ga-1)*kd/v2-ga)*V
    p/=ga*(1-kd)
    return p/np.linalg.norm(p)
def rotate(k,a):
    co,si=np.cos(a),np.sin(a)
    return np.array([co*k[0]-si*k[1],si*k[0]+co*k[1]])
class Trace:
    def __init__(self,Om,D,phase,eps):
        self.Om=Om;self.D=D;self.w=Om/(R*np.sqrt(MAT));self.phase=phase;self.eps=eps
        self.c=MAT*sys[-2]+delta(sys,Om,MAT,GAMMA)
        self.q=D*D;self.p=h*(self.q-1);self.y=2*h*D;self.r=h*(1+self.q);self.a=L-self.p
        self.S=np.array([L,self.y])
    def amp(self,t):return self.eps*np.exp(1j*(self.phase-self.w*(t-T0)))
    def phi(self,x,t):return self.amp(t).real*x[0]*x[1]
    def place(self,X,t):
        bs,jb=bas(X);xi,jx=xi_jac(X)
        f=xi+self.c@bs;J=jx+np.einsum('a,aij->ij',self.c,jb)
        z=self.amp(t)
        return X+(z*f).real,I+(z*J).real,(-1j*self.w*z*f).real
    def inv(self,x,t):
        y=x.copy()
        for i in range(8):
            p,j,v=self.place(y,t);dx=np.linalg.solve(j,p-x);y-=dx
            if np.linalg.norm(dx)<1e-12:break
        assert np.linalg.norm(self.place(y,t)[0]-x)<1e-10
        return y
    def speed(self,x,t):p=self.phi(x,t);return np.sqrt((1-2*p)/(1+2*p))
    def propagate(self,z,ll,face):
        def rhs(s,z):
            x=z[:2];th,t=z[2:];p=self.phi(x,t)
            return [np.cos(th),np.sin(th),-2*np.dot([-np.sin(th),np.cos(th)],(H@x)*self.amp(t).real)/(1-4*p*p),self.speed(x,t)]
        margin=min(.15,ll/4)
        sol=solve_ivp(rhs,(0,ll+margin),z,rtol=2e-12,atol=1e-13,dense_output=True)
        assert sol.success
        def fun(s):z=sol.sol(s);return face(self.inv(z[:2],z[3]))
        l=brentq(fun,ll-margin,ll+margin,xtol=5e-15)
        return sol.sol(l)
    def raydir(self,z):return np.array([np.cos(z[2]),np.sin(z[2])])
    def mirror(self,z,ll,sgn):
        z=self.propagate(z,ll,lambda x:x[0]-sgn*(x[1]**2/(4*h)-h))
        X=self.inv(z[:2],z[3]);_,j,v=self.place(X,z[3]);n=np.linalg.solve(j.T,[1.,-sgn*X[1]/(2*h)]);n/=np.linalg.norm(n)
        V=v*self.speed(z[:2],z[3]);k=lorentz(self.raydir(z),V);k-=2*(k@n)*n
        k=lorentz(k,-V);z[2]=np.arctan2(k[1],k[0]);return z
    def forward(self):
        x,j,v=self.place(self.S,0);k=j@[-1.,0.];k/=np.linalg.norm(k)
        k=lorentz(k,-v*self.speed(x,0))
        z=np.array([*x,np.arctan2(k[1],k[0]),0.])
        z=self.mirror(z,self.a,1);z=self.mirror(z,2*self.r,-1)
        return self.propagate(z,self.a,lambda x:x[0]+L)
    def back(self,fwd,kick):
        z=fwd.copy();X=self.inv(z[:2],z[3]);_,_,v=self.place(X,z[3])
        V=v*self.speed(z[:2],z[3]);k=-lorentz(self.raydir(z),V);k=rotate(k,kick);k=lorentz(k,-V)
        z[2]=np.arctan2(k[1],k[0])
        z=self.mirror(z,self.a,-1);z=self.mirror(z,2*self.r,1)
        z=self.propagate(z,self.a,lambda x:x[0]-L)
        return z,self.inv(z[:2],z[3])[1]-self.y
    def read(self):
        fwd=self.forward();un,miss=self.back(fwd,0.)
        kick=brentq(lambda a:self.back(fwd,a)[1],-.001,.001,xtol=1e-14)
        end,err=self.back(fwd,kick)
        times=end[3]*(1+gn)/2
        def lapse(t):
            x,j,v=self.place(self.S,t);p=self.phi(x,t)
            return np.sqrt(1+2*p-(1-2*p)*(v@v))
        tau=end[3]/2*np.dot(gw,[lapse(t) for t in times])
        return tau/2-T0,miss,err,kick
if __name__=='__main__':
    maxerr=0.;maxmiss=0.;maxclose=0.;maxkick=0.;count=0
    for Om,D,phase in [(0.2,1.5,0.),(.2,-1.5,np.pi/2),(2.,1.8,0.),(2.,-1.8,np.pi/2),(4.5,2.2,0.),(4.5,-2.2,np.pi/2)]:
        ref=Trace(Om,D,phase,0);O,t=retarded(N,ref.w,[D*D])
        # retarded function derived for positive D, cross channel odd in D
        want=np.real(np.exp(1j*phase)*(t[0]+O[0]@ref.c))*D/(1+D*D)
        # normalize finite displacement even near resonance
        scale=max(np.linalg.norm(ref.c),1.)
        eps=1e-4/scale
        a=Trace(Om,D,phase,eps).read();b=Trace(Om,D,phase,-eps).read()
        fd=(a[0]-b[0])/(2*eps);err=abs(fd-want)/max(1.,abs(want))
        maxerr=max(maxerr,err);maxmiss=max(maxmiss,abs(a[1]),abs(b[1]));maxclose=max(maxclose,abs(a[2]),abs(b[2]));maxkick=max(maxkick,abs(a[3]),abs(b[3]));count+=1
        print('Omega D phase',Om,D,phase,'timing derivative',fd,'pred',want,'relerr',err,'unsteered miss',a[1],'kick',a[3],flush=True)
    print('dynamic controls',count,'max relative timing error',maxerr,'unsteered return miss',maxmiss,'steered closure',maxclose,'max steering angle',maxkick,flush=True)
    assert maxerr<.002 and maxclose<1e-9 and maxmiss>1e-9
