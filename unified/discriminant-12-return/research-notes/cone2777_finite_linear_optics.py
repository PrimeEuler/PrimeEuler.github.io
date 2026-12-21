"""First-order finite-affine optical shear on coasting FLRW; exact bounds,
plus independent scalar-background Jacobi Green quadrature controls.
No finite-amplitude geodesic or mirror-clock claim.
"""
from fractions import Fraction as F
from cone2771_even_envelope import cap as spatial_w
from cone2776_mixed_modulus import center as mixed
from math import sqrt
import numpy as np
from scipy.integrate import solve_ivp,quad
def cert(L):
    r=2*L;ds=L
    eW=F('38.371645')*r*r+spatial_w(r)+F('38.108783')*ds
    eM=mixed(r)
    # t0>=1, background <u,k>=-t0/t. ||W0|| <= 1.486, 1-(t0/t)^2 <=2 ds.
    eOpt=2*eW+2*eM+4*F('1.486')*ds
    # tomography ||error W|| <= sqrt(3)/2 eOpt <= eOpt
    timelike_L=F('0.000001')
    eB=(F('38.108783')+F('7.389919')/2)*timelike_L
    print('optical affine L',float(L),'comoving r<=',float(r),
          'W drift',float(eW),'M drift',float(eM),'per-screen shear error',float(eOpt),
          'W reconstruction err <= per-screen bound',flush=True)
    print('timelike proper L',float(timelike_L),'B Frobenius error',float(eB),flush=True)
    assert eOpt<F('0.0001') and eB<F('0.0001')
    # previous measured S sign margins use epsW,epsB<=1e-4 at center
    for t,w,p,sign in [('1.06','0.02204542522','0.03128913098',1),('1.085','0.02510079460','0.05251660966',-1)]:
        wl,pl=map(F,('0.01829818268','0.03128913096') if sign==1 else ('0.01611800885','0.05251660965'))
        w,p=F(w),F(p)
        epsA=2*eOpt+eB
        err=(epsA+eB)*(w+p/2)+epsA*eB
        bound=wl*wl-p*p/4-err if sign==1 else w*w-pl*pl/4+err
        assert sign*bound>0
        print(t,'finite first-order estimated S',('>' if sign==1 else '<'),float(bound),flush=True)
def controls():
    rng=np.random.default_rng(2777)
    maxerr=0.;maxbg=0.
    for k in range(12):
        t0=rng.uniform(1,1.09)
        t=lambda la:sqrt(t0*t0+2*t0*la)
        b=lambda la:t(la)*np.log(t(la)/t0)
        K=lambda la:t0**2/t(la)**4
        G=lambda la,v:t(la)*t(v)/t0*np.log(t(la)/t(v))
        a,c,d=rng.normal(size=3)
        force=lambda la:a+c*la+d*la*la
        for L in (.01,.05,.1):
            def ode(la,y):
                return y[1],-K(la)*y[0],y[3],-K(la)*y[2]-y[0]*force(la)
            sol=solve_ivp(ode,(0,L),[0,1,0,0],rtol=2.3e-14,atol=1e-16).y[:,-1]
            integ=quad(lambda v:G(L,v)*b(v),0,L,epsabs=1e-15)[0]
            z=quad(lambda v:G(L,v)*b(v)*force(v),0,L,epsabs=1e-15)[0]
            maxbg=max(maxbg,abs(sol[0]-b(L)))
            maxerr=max(maxerr,abs(-sol[2]/integ-z/integ))
            assert integ>0
    print('36 independent first-order optical Green controls max bg/normalized shear discrepancies',maxbg,maxerr)
    assert maxerr<1e-9 and maxbg<1e-12
if __name__=='__main__':
    cert(F('0.0000001'))
    controls()
