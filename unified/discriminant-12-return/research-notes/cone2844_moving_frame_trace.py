"""Finite moving-frame readouts with nonlinear ray traces. Independent
reference pose and normal velocity at the two stations, exact local
metric normalization, arbitrary per-ray mirror/launch nuisances.
Spatial reference graph with finite normalization (rigid to first order).
"""
import numpy as np
from scipy.optimize import brentq
from cone2841_axial_tilt_trace import Tilt,poly,nuisance
from cone2839_ppwave_trace import gmat,project
from cone2838_ppwave_axial import geom,column,Eplus,Ecross
from cone2840_axial_tilt_null import integral
from cone2843_frame_frequency import projector,mat,noise,ds
from cone2833_disk_modes import h,L
class FrameTrace(Tilt):
    def forward_events(self):
        s,u=self.start3()
        s,u,_=self.prop3(s,u,self.a,1,self.k1);s=self.refl3(s,u,1,self.k1)
        s2,u2,sol=self.prop3(s,u,2*self.r,-1,self.k2)
        uf=brentq(lambda uu:self.inv(sol.sol(uu)[:2],uu+sol.sol(uu)[4])[0],u+self.r-.12,u+self.r+.12)
        sf=sol.sol(uf);s=self.refl3(s2,u2,-1,self.k2)
        e,ue,_=self.prop3(s,u2,self.a)
        return sf,uf,e,ue
    def read_frame(self,s,u,frame,tref):
        # b(t)=b0+bd*(t-tref), k(t)=k0+kd*(t-tref).
        b0,kx,ky,bd,kdx,kdy=frame
        X=s[:2];t=u+s[4];dt=t-tref
        kappa=self.eps*np.array([kx+kdx*dt,ky+kdy*dt])
        b=self.eps*(b0+bd*dt);vz=self.eps*(bd+np.array([kdx,kdy])@X)
        # signed spatial coordinate relative to graph, normalized in Euclidean
        # chart; proper graph normal coordinates agree at first variation.
        z=(s[4]-b-kappa@X)/np.sqrt(1+kappa@kappa)
        g=gmat(self.field(X,u)[0]);vel=np.array([1.,0.,0.,vz])
        U=vel/np.sqrt(-vel@g@vel)
        Z=project(U,np.array([0.,-kappa[0],-kappa[1],1.]),g)
        k=self.ray(s,u);sl=(k@g@Z)/(-k@g@U)
        return z,sl
    def read(self,ff,fe):
        sf,uf,e,ue=self.forward_events()
        zf,pf=self.read_frame(sf,uf,ff,self.a+self.r)
        ze,pe=self.read_frame(e,ue,fe,2*(self.a+self.r))
        return np.array([zf,ze,pe,pf])
def ferror(D,ff,fe):
    S,P,U,V,a,r=geom(D);bf,*_=ff;be,*_=fe
    kf=ff[1:3];ke=fe[1:3];vf=ff[3];ve=fe[3]-fe[4:]@S
    return np.array([-bf,-be+ke@S,-ke@U-ve,-kf@V-vf])
if __name__=='__main__':
    rng=np.random.default_rng(2844);worst=0.;esterr=0.
    for omega,phase,E in ((0.,0.,np.zeros((2,2))),(0.,0.,.7*Eplus-.4*Ecross),(.08,.0,.7*Eplus-.4*Ecross),(.4,1.1,.7*Eplus-.4*Ecross)):
        ff=rng.normal(size=6)*2;fe=rng.normal(size=6)*2
        Cs=[]
        for D in ds:
            n=rng.normal(size=4)*3;eps=1e-6
            a=FrameTrace(D,omega,E,phase,eps,poly,n).read(ff,fe)
            b=FrameTrace(D,omega,E,phase,-eps,poly,n).read(ff,fe)
            fd=(a-b)/(2*eps)
            ref=np.real(np.exp(1j*phase)*column(D,omega,E))+nuisance(D,n)+ferror(D,ff,fe)
            err=np.max(abs(fd-ref)/np.maximum(1,abs(ref)));worst=max(worst,err)
            aa,rr=geom(D)[4:];Cs.append(np.array([-1,1,-aa,-rr])@fd)
        # single-phase real data: fit real response for known phase
        Pj=projector(3)
        C=Pj@(np.real(np.exp(1j*phase)*mat(omega))/noise[:,None])
        y=Pj@(np.array(Cs)/noise)
        estimate=np.linalg.lstsq(C,y,rcond=None)[0]
        expected=np.array([E[0,0],E[0,1]])
        err=np.max(abs(estimate-expected));esterr=max(esterr,err)
        print('omega phase',omega,phase,'max raw C',max(abs(np.array(Cs))),'est',estimate,'expected',expected,'error',err,'readout max scaled err',worst,flush=True)
    print('48 signed-ray central difference cases; worst readout error',worst,'worst curvature amplitude error',esterr)
    assert worst<5e-5 and esterr<5e-5
