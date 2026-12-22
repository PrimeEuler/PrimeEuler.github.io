"""First-order out-of-plane transfer for exact vacuum pp-wave.
F=-X^T E(u) X, start t=z=0, launch k_z=0, extruded faces.
Readouts at focal x=0 and exterior plane X=-L; independent of planar
motion to first order. Complex amplitudes at launch phase.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from cone2833_disk_modes import R,L,h
Eplus=np.diag([1.,-1.]);Ecross=np.array([[0.,1.],[1.,0.]])
gn,gw=leggauss(32)
def geom(D):
    p=h*(D*D-1);r=h*(D*D+1);a=L-p
    S=np.array([L,2*h*D]);P=np.array([p,2*h*D]);U=np.array([-1.,0.]);V=-P/r
    return S,P,U,V,a,r
def nominal(D,focal=False):
    S,P,U,V,a,r=geom(D)
    return [(S,U,a,0.),(P,V,r if focal else 2*r,a)]+([] if focal else [(-P,U,a,a+2*r)])
def read(D,w,E,focal=False):
    seg=nominal(D,focal);S=seg[0][0];T=sum(z[2] for z in seg)
    F0=-S@E@S
    F1=0j;J=0j;Jt=0j
    for O,n,ll,off in seg:
        ss=ll*(1+gn)/2;tt=off+ss;X=O+ss[:,None]*n
        F=-np.einsum('ij,jk,ik->i',X,E,X)*np.exp(-1j*w*tt)
        J+=ll/2*(gw@F);Jt+=ll/2*(gw@((T-tt)*F))
        xx=O+ll*n;F1=-(xx@E@xx)*np.exp(-1j*w*(off+ll))
    return J-T*F0+.5j*w*Jt,F1-F0+.5j*w*J
def column(D,w,E):
    f,pf=read(D,w,E,True);e,pe=read(D,w,E)
    return np.array([f,e,pe,pf])
def timing(D,w,E,W=lambda X,t:np.zeros(2,dtype=complex)):
    # Nominal reciprocal half-return proper time with active closure.
    # w(t) of support is arbitrary; z motion first-order invisible to timing.
    seg=nominal(D);S,P,U,V,a,r=geom(D);T=2*a+2*r
    # first variation from vertex endpoint displacement, at actual nominal times
    # reflection point sequence: S,P,-P,-S(turn),-P,P,S.
    tau=((-U)@W(S,0)+(-U)@W(S,2*T) # launch U inward; final -U outward
         )/2
    tau+=((U-V)@W(P,a)+(V-U)@W(-P,a+2*r)+(U-(-U))@W(-S,T)
          +((-U)-(-V))@W(-P,T+a)+((-V)-(-U))@W(P,T+a+2*r))/2
    # each segment coordinate time variation = F/2 along unperturbed ray
    J=0j
    for O,n,ll,off in seg:
        ss=ll*(1+gn)/2;tt=off+ss;X=O+ss[:,None]*n
        f=-np.einsum('ij,jk,ik->i',X,E,X)
        J+=ll/2*(gw@(f*(np.exp(-1j*w*tt)+np.exp(-1j*w*(2*T-tt)))))
    # clock lapse correction -F(S)/2, then half return.
    F0=-S@E@S;clock=-F0*T/2*np.exp(-1j*w*T)*np.sinc(w*T/np.pi)
    return tau+J/4+clock
if __name__=='__main__':
    for D in (1.5,1.8,2.2,-2.2):
        for E in (Eplus,Ecross):
            f,e,pe,pf=column(D,0,E)
            assert abs(e-2*f)<1e-11 and abs(pe)<1e-11 and abs(timing(D,0,E)-e/2)<1e-11
    print('Static focal = half exit = direct half-return clock; exit axial angle zero (both polarizations)')
    for w in (0.,.002,.02,.1,.4):
        ds=(np.sqrt(2),np.sqrt(3),2.,np.sqrt(5),np.sqrt(6),np.sqrt(7))
        M=np.vstack([np.column_stack([column(d,w,Eplus),column(d,w,Ecross)]) for d in ds+tuple(-d for d in ds)])
        scale=np.linalg.norm(M,axis=0);s=np.linalg.svd(M/scale,compute_uv=False)
        # parity +/- D separates plus and cross for all w and channels.
        assert abs(np.vdot(M[:,0],M[:,1]))/(scale.prod())<1e-14
        print('omega',w,'column norms',scale,'normalized singular values',s,'D=2 cross [focus,exit,exit angle,focus angle]',column(2,w,Ecross))
    # low-frequency dynamic exit slope. F1=F0 exp(-iwT).
    D=2.;f,e,pe,pf=column(D,0,Ecross);S,P,U,V,a,r=geom(D);T=2*a+2*r
    F0=-S@Ecross@S
    expected=(e-T*F0)/2 # coefficient of i*w
    for w in (.0001,.00005):
        est=column(D,w,Ecross)[2].imag/w
        print('exit angle imag/omega',w,est,'expected',expected)
        assert abs(est-expected)<1e-4
