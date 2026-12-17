"""Dhital et al arXiv:2611.25856v2 Eqs 5, 17, 24-27, 30.
Exact vacuum evanescent integral (point dipole), two independent quadratures,
quasistatic comparison, image limit, screened-passive class upper bound.
No fitted parameters. SI units; e^{-i omega t}.
"""
import math
import numpy as np
from scipy.integrate import quad
from scipy.special import j1, jn_zeros
from scipy.constants import c, mu_0
from numpy.polynomial.legendre import leggauss
import json
WP=1.12e16
GAMMA=1.93e13
D=0.025
M=2.98e-3
AREA=0.02490
C=mu_0*M/(4*math.pi)
ZERO=jn_zeros(1,1)[0]
FREQ=[12,15,20,25,50]
EMF=[360,466,686,924,2152]
def p2add(w,kind):
    if kind=='drude':return (WP/c)**2*w/(w+1j*GAMMA)
    if kind=='plasma':return (WP/c)**2
    if kind=='image': return 0
    raise ValueError(kind)
def R(q,w,kind,form='slab'):
    if kind=='image':return -np.ones_like(q)
    a=p2add(w,kind)
    p=np.sqrt(q*q+a+0j)
    if form=='half':return -a/(q+p)**2
    if form=='slab':return -a/(q*q+p*p+2*p*q/np.tanh(p*D))
    if form=='multiple':
        r=-a/(q+p)**2
        z=np.exp(-2*p*D)
        return r*(1-z)/(1-r*r*z)
    raise ValueError(form)
def field(f,x,h,kind,form='slab',method='quad',retarded=True):
    w=2*math.pi*f;k0=w/c if retarded else 0.;b=2*h*k0
    # u=2h alpha; k² dk = alpha k d alpha; factors separated.
    def fn(u):
        k=np.hypot(u,b)
        return u*k*j1(k*x/(2*h))*R(u/(2*h),w,kind,form)*np.exp(-u)
    if method=='quad':
        v=quad(lambda u:float(np.real(fn(u))),0,80,epsabs=2e-13,epsrel=2e-13)[0]+1j*quad(lambda u:float(np.imag(fn(u))),0,80,epsabs=2e-13,epsrel=2e-13)[0]
    else:
        z,a=leggauss(256)
        v=np.sum(a*fn(40*(z+1)))*40
    return -C/(2*h)**3*v*1e9
def upper(f,x,h):
    # For all specular reflection coefficients with 0<=Im Rs<=1,
    # positive Im B_x can only come from kx beyond first zero of J1.
    # k= sqrt(alpha²+k0²)<=alpha+k0, |J1|<=1.
    k0=2*math.pi*f/c
    a=math.sqrt((ZERO/x)**2-k0*k0)
    b=2*h
    return C*1e9*math.exp(-b*a)*(a*a/b+2*a/b**2+2/b**3+k0*(a/b+1/b**2))
def main():
    mqd=mform=mstat=0.; dr=[]; pl=[]
    for f in FREQ:
        for h in np.array([42,46,50,56,62])/1000:
            for x in np.array([42,46,50,54,58,62])/1000:
                z=field(f,x,h,'drude');zz=field(f,x,h,'drude',method='gl')
                zm=field(f,x,h,'drude',form='multiple')
                qs=field(f,x,h,'drude',retarded=False)
                p=field(f,x,h,'plasma')
                mqd=max(mqd,abs(z-zz)); mform=max(mform,abs(z-zm)); mstat=max(mstat,abs(z-qs))
                dr.append(z);pl.append(p)
    print('grid',len(dr),'quad_vs_GL_nT',mqd,'slab_vs_mult_nT',mform,'ret_vs_QS_nT',mstat)
    print('Drude signs real_min, imag_max',min(z.real for z in dr),max(z.imag for z in dr),'plasma max imag',max(abs(z.imag) for z in pl))
    assert min(z.real for z in dr)>0 and max(z.imag for z in dr)<0
    assert mqd<1e-7 and mform<1e-7 and mstat<1e-7
    for f,emf in zip(FREQ,EMF):
        x=h=.042
        z=field(f,x,h,'drude');p=field(f,x,h,'plasma')
        obs=emf/(2*math.pi*f*AREA)
        iz=field(f,x,h,'image',retarded=False)
        exact=C*3*(2*h)*x/((2*h)**2+x*x)**2.5*1e9
        assert abs(iz-exact)<1e-8
        ub=upper(f,x,h)
        # If observed magnitude and angle > this threshold, bounded passive screened class is excluded.
        angle=math.degrees(math.asin(ub/obs))
        print(json.dumps(dict(f=f,obs_abs_nT=obs,drude_re=z.real,drude_im=z.imag,drude_abs=abs(z),drude_phase_deg=np.angle(z,deg=True),drude_rel_err=abs(z)/obs-1,plasma_abs=abs(p),plasma_rel_err=abs(p)/obs-1,ideal_image=exact,positive_Im_bound_nT=ub,threshold_phase_deg=angle)))
    print('first Bessel zero',ZERO)
if __name__=='__main__':main()
