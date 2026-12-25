"""Independent exact rotated pp-wave ray trace in laboratory time t.
No singular u-parameter when wave and photon co-propagate.
Reflection uses covariant worldtube normal. Axial readout: unit normal
to z=constant in local static observer rest space, not projected e_z.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from cone2848_oblique_transfer import oblique,basis
from cone2838_ppwave_axial import geom
from cone2839_ppwave_trace import poly
from cone2841_axial_tilt_trace import nuisance
eta=np.diag([-1.,1.,1.,1.])
class Trace:
    def __init__(self,D,k,E,w,phase,eps,nuis):
        self.D=D;self.k=k;self.E=E;self.w=w;self.phase=phase;self.eps=eps;self.nuis=nuis
        self.S,self.P,self.U,self.V,self.a,self.r=geom(D)
        self.l=np.r_[1.,-k];self.lup=eta@self.l
    def field(self,X,t):
        u=t-self.k@X
        z=self.eps*np.exp(1j*(self.phase-self.w*u))
        f=-(X@self.E@X);F=z.real*f;Fu=(-1j*self.w*z).real*f
        grad=np.r_[Fu,-2*z.real*(self.E@X)-self.k*Fu]
        return F,grad
    def metric(self,X,t):
        F,g=self.field(X,t);return eta+F*np.outer(self.l,self.l)
    def place(self,X,t):
        amp=self.eps*np.exp(-1j*self.w*t);f,J=poly(X)
        return X+amp.real*f,np.eye(2)+amp.real*J,(-1j*self.w*amp).real*f
    def inv(self,x,t):
        X=x.copy()
        for _ in range(8):
            XX,J,_=self.place(X,t);dx=np.linalg.solve(J,XX-x);X-=dx
            if np.linalg.norm(dx)<1e-13:break
        return X
    def rhs(self,t,Z):
        X,n=Z[:3],Z[3:];v=np.r_[1.,n];F,grad=self.field(X,t)
        sigma=self.l@v
        Q=-sigma*self.lup*(grad@v)+.5*sigma*sigma*(eta@grad)
        return np.r_[n,Q[1:]-n*Q[0]]
    def prop(self,t,Z,length,sgn=0,kappa=0):
        margin=min(.1,length/5)
        sol=solve_ivp(self.rhs,(t,t+length+margin),Z,rtol=2e-12,atol=2e-14,dense_output=True)
        assert sol.success
        def fn(tt):
            z=sol.sol(tt);X=self.inv(z[:2],tt)
            return X[0]+5 if sgn==0 else X[0]-sgn*(X[1]**2/2-.5)+self.eps*kappa*z[2]
        tend=brentq(fn,t+length-margin,t+length+margin,xtol=6e-15)
        z=sol.sol(tend);v=np.r_[1.,z[3:]]
        assert abs(v@self.metric(z[:3],tend)@v)<1e-9
        return tend,z,sol
    def reflect(self,t,Z,sgn,kappa):
        x=Z[:3];X=self.inv(x[:2],t);_,J,V=self.place(X,t)
        n=np.linalg.solve(J.T,[1.,-sgn*X[1]])
        cov=np.r_[-n@V,n,self.eps*kappa];g=self.metric(x,t)
        N=np.linalg.solve(g,cov);v=np.r_[1.,Z[3:]]
        w=v-2*(cov@v)/(cov@N)*N
        return np.r_[x,w[1:]/w[0]]
    def start(self):
        l,k1,k2,b=self.nuis;xy,J,V=self.place(self.S,0.)
        X=np.r_[xy,self.eps*b];g=self.metric(X,0.)
        U=np.r_[1.,V,0.];U/=np.sqrt(-U@g@U)
        n=np.r_[0.,J@self.U,self.eps*l];n=n+(n@g@U)*U;n/=np.sqrt(n@g@n)
        v=U+n;return np.r_[X,v[1:]/v[0]]
    def angle(self,t,z):
        g=self.metric(z[:3],t);U=np.array([1.,0.,0.,0.]);U/=np.sqrt(-U@g@U)
        N=np.linalg.solve(g,[0,0,0,1.]);N/=np.sqrt(N@g@N)
        v=np.r_[1.,z[3:]]
        return v@g@N/(-v@g@U)
    def read(self):
        l,k1,k2,b=self.nuis;Z=self.start()
        t,Z,_=self.prop(0,Z,self.a,1,k1);Z=self.reflect(t,Z,1,k1)
        t2,Z2,sol=self.prop(t,Z,2*self.r,-1,k2)
        tf=brentq(lambda tt:self.inv(sol.sol(tt)[:2],tt)[0],t+self.r-.1,t+self.r+.1)
        Zf=sol.sol(tf);Z=self.reflect(t2,Z2,-1,k2)
        te,Ze,_=self.prop(t2,Z,self.a)
        return np.array([Zf[2],Ze[2],self.angle(te,Ze),self.angle(tf,Zf)])
if __name__=='__main__':
    rng=np.random.default_rng(2850);worst=0.
    for D,th,phi,w,phase,j in [(1.5,0,0,0,0,1),(2,30,0,.02,.4,0),(-2.2,45,45,.1,.7,1),(1.8,90,0,.2,1.1,1),(2,90,90,.1,0,0),(-1.5,170,30,0,.2,0),(2.2,90,180,.1,.3,1),(2,55,33,.4,1.,1)]:
        k,Es=basis(np.deg2rad(th),np.deg2rad(phi));E=Es[j];nuis=rng.normal(size=4)
        eps=1e-6;fd=(Trace(D,k,E,w,phase,eps,nuis).read()-Trace(D,k,E,w,phase,-eps,nuis).read())/(2*eps)
        a,r=geom(D)[4:];W=np.array([-1.,1.,-a,-r]);assert abs(W@nuisance(D,nuis))<1e-12
        want=np.real(np.exp(1j*phase)*oblique(D,w,k,E));est=W@fd
        err=abs(est-want)/max(1,abs(want));worst=max(worst,err)
        print('D theta phi omega phase pol',D,th,phi,w,phase,j,'C trace',est,'analytic',want,'scaled error',err)
    print('maximum independent raytrace scaled error',worst);assert worst<1e-5
