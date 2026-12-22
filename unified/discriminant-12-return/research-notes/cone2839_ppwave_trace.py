"""Exact pp-wave geodesics, moving extruded parabolic worldtubes,
3D specular reflection using metric-normal covector, active two-axis
return closure. No reuse of analytic axial/timing transfer in tracer.
Prescribed in-plane deformations; not a 3D material model.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq,root
from numpy.polynomial.legendre import leggauss
from cone2838_ppwave_axial import geom,column,timing,Eplus,Ecross
from cone2833_disk_modes import R,L,h,make,basis
I=np.eye(2);gn,gw=leggauss(32)
def gmat(F):
    return np.array([[-1+F,0,0,-F],[0,1,0,0],[0,0,1,0],[-F,0,0,1+F]])
def project(U,e,g):
    e=e+(U@g@e)*U
    return e/np.sqrt(e@g@e)
def normU(V,g):
    U=np.array([1.,*V,0.]);return U/np.sqrt(-U@g@U)
class Trace:
    def __init__(self,D,w,E,phase,eps,shape):
        self.D=D;self.w=w;self.E=E;self.phase=phase;self.eps=eps;self.shape=shape
        self.S,self.P,self.U,self.V,self.a,self.r=geom(D)
    def amp(self,t):return np.exp(1j*(self.phase-self.w*t))
    def field(self,X,u):
        F=-self.eps*self.amp(u).real*(X@self.E@X)
        return F,-self.eps*self.amp(u).real*(self.E@X)
    def place(self,X,t):
        a=self.eps*self.amp(t)
        f,J=self.shape(X)
        return X+(a*f).real,I+(a*J).real,(-1j*self.w*a*f).real
    def inv(self,x,t):
        X=x.copy()
        for _ in range(10):
            q,J,_=self.place(X,t);dx=np.linalg.solve(J,q-x);X-=dx
            if np.linalg.norm(dx)<1e-13:break
        assert np.linalg.norm(self.place(X,t)[0]-x)<1e-10
        return X
    def rhs(self,u,s):
        X=s[:2];p=s[2:4];F,acc=self.field(X,u)
        zp=(p@p+F-1)/2
        return [*p,*acc,zp]
    def ray(self,s,u):
        F,_=self.field(s[:2],u);p=s[2:4];zp=(p@p+F-1)/2
        return np.array([1+zp,*p,zp])
    def reset(self,s,k):
        p=k[1:3]/(k[0]-k[3]);return np.array([*s[:2],*p,s[4]])
    def prop(self,s,u,ll,face):
        margin=min(.12,ll/5)
        sol=solve_ivp(self.rhs,(u,u+ll+margin),s,rtol=2e-12,atol=2e-14,dense_output=True)
        assert sol.success
        def fun(uu):
            o=sol.sol(uu);return face(self.inv(o[:2],uu+o[4]))
        end=brentq(fun,u+ll-margin,u+ll+margin,xtol=5e-15)
        return sol.sol(end),end,sol
    def reflect(self,s,u,sgn):
        t=u+s[4];X=self.inv(s[:2],t);_,J,V=self.place(X,t)
        n=np.linalg.solve(J.T,[1.,-sgn*X[1]/(2*h)])
        cov=np.array([-n@V,*n,0.]);g=gmat(self.field(s[:2],u)[0]);N=np.linalg.solve(g,cov)
        k=self.ray(s,u);kk=k-2*(cov@k)/(cov@N)*N
        assert abs(kk@g@kk)<2e-12
        return self.reset(s,kk)
    def start(self):
        X,J,V=self.place(self.S,0);g=gmat(self.field(X,0)[0]);U=normU(V,g)
        k=U+project(U,np.array([0.,*(J@self.U),0.]),g)
        return self.reset(np.array([*X,0,0,0]),k)
    def forward(self):
        s,u,_=self.prop(self.start(),0,self.a,lambda X:X[0]-(X[1]**2/(4*h)-h))
        s=self.reflect(s,u,1)
        s2,u2,sol=self.prop(s,u,2*self.r,lambda X:X[0]+(X[1]**2/(4*h)-h))
        uf=brentq(lambda uu:self.inv(sol.sol(uu)[:2],uu+sol.sol(uu)[4])[0],u+self.r-.12,u+self.r+.12)
        sf=sol.sol(uf);s=self.reflect(s2,u2,-1)
        e,ue,_=self.prop(s,u2,self.a,lambda X:X[0]+L)
        return sf,uf,e,ue
    def back(self,e,u,kick):
        t=u+e[4];X=self.inv(e[:2],t);_,_,V=self.place(X,t)
        g=gmat(self.field(e[:2],u)[0]);U=normU(V,g);k=self.ray(e,u)
        n=k/(-k@g@U)-U;ey=project(U,np.array([0.,0.,1.,0.]),g)
        ez=project(U,np.array([0.,0.,0.,1.]),g)
        # use orthogonal projections onto n-perp; steering angle chart.
        d=-n+kick[0]*(ey-(ey@g@n)*n)+kick[1]*(ez-(ez@g@n)*n)
        d/=np.sqrt(d@g@d)
        s=self.reset(e,U+d)
        s,u,_=self.prop(s,u,self.a,lambda X:X[0]+(X[1]**2/(4*h)-h))
        s=self.reflect(s,u,-1)
        s,u,_=self.prop(s,u,2*self.r,lambda X:X[0]-(X[1]**2/(4*h)-h))
        s=self.reflect(s,u,1)
        s,u,_=self.prop(s,u,self.a,lambda X:X[0]-L)
        return s,u,np.array([self.inv(s[:2],u+s[4])[1]-self.S[1],s[4]])
    def read(self):
        sf,uf,e,ue=self.forward()
        _,_,miss=self.back(e,ue,[0.,0.])
        rr=root(lambda a:self.back(e,ue,a)[2],np.zeros(2),tol=1e-9)
        s,u,err=self.back(e,ue,rr.x);assert np.linalg.norm(err)<1e-10
        T=u+s[4];tt=T*(1+gn)/2
        def lapse(t):
            X,J,V=self.place(self.S,t)
            F,_=self.field(X,t)
            return np.sqrt(1-F-V@V)
        tau=T/4*(gw@np.array([lapse(t) for t in tt]))
        return np.array([sf[4],e[4],self.ray(e,ue)[3],self.ray(sf,uf)[3],tau-2*(self.a+self.r)]),miss,rr.x,err
def zero(X):return np.zeros(2),np.zeros((2,2))
def poly(X):
    x,y=X;return np.array([.6*x+.09*x*y+.02*y*y,-.33*y+.02*x*x]),np.array([[.6+.09*y,.09*x+.04*y],[.04*x,-.33]])
def disk(E,w,m=100.,Gamma=.08,N=7):
    # rotation maps plus to cross basis. E+ = Q Ecross Q^T for Q rotation -pi/4.
    Q=I if E is Ecross else np.array([[1.,1.],[-1.,1.]])/np.sqrt(2)
    assert np.linalg.norm(Q@Ecross@Q.T-E)<1e-14
    K,M,F,*_=make(N);Om=w*R*np.sqrt(m)
    coeff=np.linalg.solve(K-(Om*Om+1j*Gamma*Om)*M,m*F)
    def shape(X):
        b,g=basis(Q.T@X,N);return Q@(coeff@b),Q@np.einsum('a,aij->ij',coeff,g)@Q.T
    return shape
if __name__=='__main__':
    worst=0.;worstclose=0.;worstz=0.
    controls=[(1.5,0.,Ecross,0.,zero),(1.8,.02,Eplus,0.,poly),(-2.2,.1,Ecross,np.pi/2,poly),(2.,.4,Eplus,.7,poly),(1.8,.04,Ecross,.4,disk(Ecross,.04)),(-1.5,.03,Eplus,1.,disk(Eplus,.03))]
    for D,w,E,ph,shape in controls:
        scale=max(1.,max(np.linalg.norm(shape(X)[0]) for X in (geom(D)[0],geom(D)[1])))
        eps=1e-5/scale
        a=Trace(D,w,E,ph,eps,shape).read();b=Trace(D,w,E,ph,-eps,shape).read()
        fd=(a[0]-b[0])/(2*eps);expected=np.real(np.exp(1j*ph)*np.r_[column(D,w,E),timing(D,w,E,lambda X,t:shape(X)[0]*np.exp(-1j*w*t))])
        error=np.max(abs(fd-expected)/np.maximum(1.,abs(expected)))
        worst=max(worst,error);worstclose=max(worstclose,np.linalg.norm(a[3]),np.linalg.norm(b[3]))
        # same curvature, no planar deformation: axial FD must agree.
        c=Trace(D,w,E,ph,eps,zero).forward();d=Trace(D,w,E,ph,-eps,zero).forward()
        Z0=(np.array([c[0][4],c[2][4]])-np.array([d[0][4],d[2][4]]))/(2*eps)
        zerr=np.max(abs(Z0-fd[:2])/np.maximum(1.,abs(fd[:2])));worstz=max(worstz,zerr)
        print('D omega phase',D,w,ph,'FD',fd,'analytic',expected,'max relerr',error,'axial support independence error',zerr,'unsteered',a[1],'kick',a[2],'closure',np.linalg.norm(a[3]),flush=True)
    print('Max timing + axial derivative error',worst,'axial support-independence',worstz,'active closure',worstclose)
    assert worst<3e-4 and worstz<3e-4 and worstclose<1e-10
