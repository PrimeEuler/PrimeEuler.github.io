"""Exploratory screened TE family, not a constitutive derivation.
Spatially nonlocal tangential Drude multiplier with two screening ratios
from v15.2570 (dimensionless analogy only); optional positive stiffness.
All frequency dependence in Drude; no fit and no claim of microcausality.
"""
from cone2690_evanescent import *
Z,W=leggauss(256);U=40*(Z+1);W=40*W
H0=.042
def screened_R(q,w,ell,beta):
    k2=q*q+(w/c)**2
    # Two normalized positive filters: (1+l² k²)^-1 and
    # (1+(3/4)l² k²)^-1. No physical length set by 1, 4/3.
    g=.5*(1/(1+ell*ell*k2)+1/(1+.75*ell*ell*k2))
    add=p2add(w,'drude')*g+beta*beta
    p=np.sqrt(q*q+add+0j)
    return -add/(q*q+p*p+2*p*q/np.tanh(p*D))
def obs(f,x,h,ell,beta):
    w=2*np.pi*f;q=U/(2*h);k=np.hypot(U,2*h*w/c)
    r=screened_R(q,w,ell,beta)
    assert np.max(abs(r))<=1+1e-13 and np.min(r.imag)>=-1e-13
    return -C/(2*h)**3*1e9*np.sum(W*U*k*j1(k*x/(2*h))*r*np.exp(-U))
def bound_tighter(f,x,h):
    # Non-certified numerical estimate of sharp bound for 0<=Im R<=1.
    w=2*np.pi*f;b=2*h*w/c
    def fn(u):
        k=np.hypot(u,b)
        return u*k*max(0.,-j1(k*x/(2*h)))*np.exp(-u)
    zz=jn_zeros(1,20)
    ends=[0.]+[math.sqrt((v*2*h/x)**2-b*b) for v in zz if v*2*h/x<80]+[80.]
    val=sum(quad(fn,a,b_,epsabs=1e-14,epsrel=1e-12)[0] for a,b_ in zip(ends[:-1],ends[1:]))
    return C*1e9/(2*h)**3*val
if __name__=='__main__':
    z=obs(50,H0,H0,0,0)
    assert abs(z-field(50,H0,H0,'drude'))<1e-7
    count=pos=0;big=-np.inf
    for e in [0,.25,1,4]:
        for b in [0,.5,1,2,4]:
            rows=[obs(f,H0,H0,e*H0,b/H0) for f in FREQ]
            count+=len(rows);pos+=sum(z.imag>0 for z in rows);big=max(big,max(z.imag for z in rows))
            print(json.dumps(dict(ell_over_h0=e,beta_h0=b,results=[[f,float(z.real),float(z.imag)] for f,z in zip(FREQ,rows)])))
    print('cases',count,'positive_Im',pos,'most_positive_Im_nT',big)
    for f,emf in zip(FREQ,EMF):
        u=bound_tighter(f,H0,H0)
        mag=emf/(2*np.pi*f*AREA)
        print('sharp bound numerical',f,u,'phase threshold degrees',np.degrees(np.arcsin(u/mag)))
