"""Reciprocal Lorentz magnetic slab: passive hyperbolic TE existence tests.
Not a model or fit of the copper sample. Uses frozen cone2690 geometry.
"""
from cone2690_evanescent import *
from scipy.special import roots_legendre

def mu(w,v):
    """Lorentz oscillator chosen by target LOSSLESS relative permeability v at f0=50Hz.
    Bare resonance 25 Hz if v<1, 100 Hz if v>1; F>0, gamma=.005 Omega.
    """
    if v==1:return 1+0j
    w0=2*np.pi*50;om=w0/2 if v<1 else 2*w0
    F=(v-1)*(om**2-w0**2)/om**2
    assert F>0
    return 1+F*om**2/(om**2-w**2-1j*.005*om*w)

def refl(q,w,mt,mz,D,load=False,form='coth'):
    k2=q*q+(w/c)**2
    p=np.sqrt(mt*(k2/mz-(w/c)**2+(p2add(w,'drude') if load else 0.))+0j)
    y=p/mt
    if form=='coth':
        return (q*q-y*y)/(q*q+y*y+2*q*y/np.tanh(p*D))
    r=(q-y)/(q+y);z=np.exp(-2*p*D)
    return r*(1-z)/(1-r*r*z)

def grid(n=48,du=.2,cap=80):
    z,a=roots_legendre(n);N=round(cap/du);du=cap/N
    u=(np.arange(N)[:,None]+.5)*du+du/2*z
    return u.ravel(),np.broadcast_to(du/2*a,u.shape).ravel()

def calc(f,t,n,D,x=.042,h=.042,load=False,form='coth',g=None,detail=False):
    if g is None:g=grid()
    u,ww=g;w=2*np.pi*f;q=u/(2*h);a=np.hypot(u,2*h*w/c)
    mt,mz=mu(w,t),mu(w,n)
    R=refl(q,w,mt,mz,D,load,form)
    assert min(R.imag)>-1e-9
    val=-C/(2*h)**3*1e9*(ww*u*a*j1(a*x/(2*h))*np.exp(-u))*R
    B=np.sum(val)
    if detail:
        return B,dict(mu_t=[mt.real,mt.imag],mu_z=[mz.real,mz.imag],
                      min_ImR=float(min(R.imag)),max_absR=float(max(abs(R))),max_ImR=float(max(R.imag)),
                      k_at_max_ImR=float(a[np.argmax(R.imag)]/(2*h)),
                      positive_lobe_ImB=float(sum(val.imag[j1(a*x/(2*h))>=0])),
                      negative_lobe_ImB=float(sum(val.imag[j1(a*x/(2*h))<0])))
    return B

def adaptive(f,t,n,D,x=.042,h=.042,load=False):
    w=2*np.pi*f;b=2*h*w/c;mt,mz=mu(w,t),mu(w,n)
    def ff(u):
        a=np.hypot(u,b)
        return u*a*j1(a*x/(2*h))*refl(u/(2*h),w,mt,mz,D,load,'multiple')*np.exp(-u)
    pts=np.arange(.1,100,.1)
    v=quad(lambda u:float(ff(u).real),0,100,points=pts,limit=5000,epsabs=1e-11,epsrel=1e-10)[0]+1j*quad(lambda u:float(ff(u).imag),0,100,points=pts,limit=5000,epsabs=1e-11,epsrel=1e-10)[0]
    return -C/(2*h)**3*v*1e9

def main():
    targets=[-10,-4,-2,-1,-.5,1,2,4,10,20]
    ds=[.005,.01,.0175,.025,.0375,.05]
    g=grid();refine=grid(72,.1,100)
    rows=[]
    for t in targets:
        for n in targets:
            if t*n>0:continue
            for d in ds:
                B=calc(50,t,n,d,g=g)
                rows.append((B.real,B.imag,t,n,d))
    both=sorted([r for r in rows if r[0]>0 and r[1]>0],key=lambda r:-r[1])
    print('scan f=50Hz, x=h=.042m: count',len(rows),'both positive',len(both))
    print('top by Im (postscan selection, not fitted)',both[:10])
    # Recheck all claimed positive cases at tighter quadrature.
    diff=0
    for re,im,t,n,d in both:
        z=calc(50,t,n,d,g=refine,form='multiple')
        diff=max(diff,abs(z-complex(re,im)))
        assert z.real>0 and z.imag>0
    print('positive-case GL refine max abs delta nT',diff)
    re,im,t,n,d=both[0];z,details=calc(50,t,n,d,g=refine,detail=True)
    ad=adaptive(50,t,n,d)
    print('counterexample',json.dumps(dict(t=t,n=n,D=d,B=[z.real,z.imag],adaptive=[ad.real,ad.imag],delta=abs(z-ad),**details)))
    assert abs(z-ad)<1e-6 and z.imag>upper(50,.042,.042)
    # Lossless high-k pole of t=-1,n=10 in this slab: qt^2<0.
    m=-t;a=n;b=np.sqrt(m/a);v=1/np.sqrt(m*a)
    kp=2*np.arctan(v)/(b*d)
    print('lossless first pole k',kp,'J1 first sign zero k',ZERO/.042)
    w=2*np.pi*50;k=details['k_at_max_ImR'];q=np.sqrt(k*k-(w/c)**2);rp=refl(q,w,mu(w,t),mu(w,n),d);Y=q*(1-rp)/(1+rp)
    print('peak R and admittance Y',rp,Y);assert Y.real<0 and Y.imag<0
    print('frequency and Cu-loading controls (not copper model)')
    for f in FREQ:
        for load in (False,True):
            B=calc(f,t,n,d,g=refine,load=load)
            print(json.dumps(dict(f=f,load=load,B=[B.real,B.imag],abs=abs(B),phase=np.angle(B,deg=True))))
    # Same thickness as copper and same-sign conventional magnetic controls
    for T,N,D_ in [(t,n,.025),(1,1,d),(1,n,d),(t,1,d),(t,t,d)]:
        B=calc(50,T,N,D_,g=refine)
        print('control',T,N,D_,B)
    # exact acoustic inverse-density angular correspondence and reversal symmetry
    theta=np.arange(721)*np.pi/720
    rho=np.array([1.,-2.]);nn=np.stack([np.cos(theta),np.sin(theta)],axis=1)
    inv=np.einsum('ni,i,ni->n',nn,1/rho,nn)
    assert max(abs(inv-(np.cos(theta)**2-.5*np.sin(theta)**2)))<1e-14
    tc=np.arctan(np.sqrt(2))
    ta=np.arctan(1/np.sqrt(2))
    print('acoustic rho=(1,-2) illustrative asymptote deg',np.degrees(tc),'constrained acceleration quadratic zero deg',np.degrees(ta))
    assert abs(np.cos(ta)**2-2*np.sin(ta)**2)<1e-14
if __name__=='__main__':main()
