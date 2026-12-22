"""Numerical nonlinear vacuum and flat controls for axial tilt-null.
Tilted extrusions face x-sgn*(y²/4h-h)+eps*kappa*z=0.
Launch direction, separate mirror slopes, common displacement perturbed.
Clocks/readout axes remain calibrated; no out-of-plane elastic model.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from cone2839_ppwave_trace import Trace,zero,poly,gmat,normU,project
from cone2838_ppwave_axial import geom,column,Eplus,Ecross
from cone2840_axial_tilt_null import integral
from cone2833_disk_modes import L,h
class Tilt(Trace):
    def __init__(self,D,w,E,ph,eps,shape,nuis):
        super().__init__(D,w,E,ph,eps,shape);self.launch,self.k1,self.k2,self.trans=nuis
    def start3(self):
        z=self.eps*self.trans;u=-z
        X,J,V=self.place(self.S,0);g=gmat(self.field(X,u)[0]);U=normU(V,g)
        k=U+project(U,np.array([0.,*(J@self.U),self.eps*self.launch]),g)
        return self.reset(np.array([*X,0,0,z]),k),u
    def prop3(self,s,u,ll,sgn=0,kappa=0):
        margin=min(.12,ll/5)
        sol=solve_ivp(self.rhs,(u,u+ll+margin),s,rtol=2e-12,atol=2e-14,dense_output=True)
        assert sol.success
        def fun(uu):
            o=sol.sol(uu);X=self.inv(o[:2],uu+o[4])
            if sgn==0:return X[0]+L
            return X[0]-sgn*(X[1]**2/(4*h)-h)+self.eps*kappa*o[4]
        end=brentq(fun,u+ll-margin,u+ll+margin,xtol=5e-15)
        return sol.sol(end),end,sol
    def refl3(self,s,u,sgn,kappa):
        t=u+s[4];X=self.inv(s[:2],t);_,J,V=self.place(X,t)
        n=np.linalg.solve(J.T,[1.,-sgn*X[1]/(2*h)])
        cov=np.array([-n@V,*n,self.eps*kappa]);g=gmat(self.field(s[:2],u)[0])
        N=np.linalg.solve(g,cov);k=self.ray(s,u)
        kk=k-2*(cov@k)/(cov@N)*N
        return self.reset(s,kk)
    def forward3(self):
        s,u=self.start3()
        s,u,_=self.prop3(s,u,self.a,1,self.k1);s=self.refl3(s,u,1,self.k1)
        s2,u2,sol=self.prop3(s,u,2*self.r,-1,self.k2)
        uf=brentq(lambda uu:self.inv(sol.sol(uu)[:2],uu+sol.sol(uu)[4])[0],u+self.r-.12,u+self.r+.12)
        sf=sol.sol(uf);s=self.refl3(s2,u2,-1,self.k2)
        e,ue,_=self.prop3(s,u2,self.a)
        return np.array([sf[4],e[4],self.ray(e,ue)[3],self.ray(sf,uf)[3]])
def nuisance(D,nuis):
    S,P,U,V,a,r=geom(D);l,k1,k2,t=nuis
    # flat unnormalized face normals
    n1=np.array([1.,-D]);n2=np.array([1.,-D]) 
    # second face gradient [1, +Y_Q/(2h)] = [1,-D].
    j1=-2*(U@n1)*k1/(n1@n1)
    j2=-2*(V@n2)*k2/(n2@n2)
    M=np.array([[a+r,r,0,1],[2*a+2*r,a+2*r,a,1],[1,1,1,0],[1,1,0,0]])
    return M@np.array([l,j1,j2,t])
if __name__=='__main__':
    rng=np.random.default_rng(2841);worst=0.;wc=0.;flat=0.
    for i,(D,w,E,ph) in enumerate([(1.5,0.,np.zeros((2,2)),0.),(-2.2,.1,np.zeros((2,2)),.5),(2.,0.,Ecross,0.),(-1.8,.02,Eplus,.7),(2.2,.1,Ecross,1.2),(-1.5,.4,Eplus,2.)]):
        n=rng.normal(size=4)*3;S,P,U,V,a,r=geom(D);W=np.array([-1.,1.,-a,-r]);eps=1e-6
        ap=Tilt(D,w,E,ph,eps,poly,n).forward3();am=Tilt(D,w,E,ph,-eps,poly,n).forward3()
        fd=(ap-am)/(2*eps);cur=(np.exp(1j*ph)*column(D,w,E)).real
        expected=cur+nuisance(D,n)
        err=np.max(abs(fd-expected)/np.maximum(1.,abs(expected)));worst=max(worst,err)
        c=W@fd;ct=(np.exp(1j*ph)*integral(D,w,E)).real
        ce=abs(c-ct)/max(1.,abs(ct));wc=max(wc,ce)
        print('D omega',D,w,'launch/mirror/translation',n,'FD',fd,'expected',expected,'tilt-null',c,'pred',ct,'relerr',ce,flush=True)
        if i<2:flat=max(flat,abs(c))
    print('all-readout relative error',worst,'tilt-null relative error',wc,'flat tilt-null abs error',flat)
    assert worst<3e-5 and wc<3e-5 and flat<1e-5
