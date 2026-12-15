import numpy as np
from scipy.integrate import solve_ivp, quad
from hashlib import sha256
from pathlib import Path
# Flat spacetime; c=1. Central A, circular B, qB/m magnitude w0.
# A reference clock: stationary Dirac Zeeman splitting w0.
# B: Lorentz-force orbit, proper azimuthal rate w0.
J=np.zeros((4,4)); J[1,2]=-1; J[2,1]=1
metric=np.diag([-1.,1.,1.,1.])
maxgap=maxorbit=maxlink=maxnorm=0.; count=0
for eta in [-2.,-1.2,-.8,-.4,-.1,.1,.4,.8,1.2,2.]:
    gam=np.cosh(eta); N=1/gam; b=np.tanh(eta); sh=np.sinh(eta)
    for w0 in [.3,1.,2.]:
        # Integrate x^mu, U^mu, central reference phase and conditioned phase.
        # Radius |sinh eta|/w0; starting at x=(0,-sh/w0,0).
        y0=np.r_[0.,0.,-sh/w0,0.,gam,sh,0.,0.,0.,0.]
        def rhs(tau,y):
            U=y[4:8]; return np.r_[U,w0*(J@U),w0*U[0],b*b*w0*U[0]]
        end=2*np.pi/w0
        sol=solve_ivp(rhs,[0,end],y0,method='DOP853',rtol=2e-12,atol=2e-14,dense_output=True); assert sol.success
        y=sol.y[:,-1]; maxorbit=max(maxorbit,np.linalg.norm(y[1:8]-y0[1:8])); maxgap=max(maxgap,abs(y[9]/(2*np.pi)-b*b/N),abs(y[8]/(2*np.pi)-gam))
        for tau in np.linspace(0,end,33):
            q=sol.sol(tau); U=q[4:8]; r=q[1:4]; rad=np.linalg.norm(r); n=r/rad
            # Outgoing photon A->B and ingoing B->A: freq = -U.k.
            kout=np.r_[1.,n]; kin=np.r_[1.,-n]
            maxlink=max(maxlink,abs(-U@metric@kout-gam),abs(-U@metric@kin-gam))
            maxnorm=max(maxnorm,abs(U@metric@U+1),abs(rad-abs(sh)/w0))
        count+=1
assert max(maxorbit,maxgap,maxlink,maxnorm)<1e-8
print('constant field controls',count,'orbit',maxorbit,'phase ratio',maxgap,'link',maxlink,'norm/radius',maxnorm)
# A->B one-way propagation at fixed radius r, arbitrary time-varying speed.
# A runs preprogrammed local rate beta(t)^2*w0(t), w0=dphi/dtau_B.
# Delayed uncorrected source is compared against same-time target; no claim of
# uniform magnetic field for prescribed speed variation.
# B(t) has fixed radius r, phi_dot=beta(t)/r; radial velocity zero.
r=.35; duration=8.; amps=[0.,.05,.15,.25]; w=1.3
for amp in amps:
    beta=lambda t:.45+amp*np.sin(w*t)
    N=lambda t:np.sqrt(1-beta(t)**2)
    omega=lambda t:beta(t)/(r*N(t))
    F=lambda t:beta(t)**2/N(t)
    src=lambda t:beta(t)**2*omega(t)
    target=quad(lambda t:F(t)*beta(t)/r,0,duration,epsabs=1e-12)[0]
    delayed=quad(lambda t:src(t-r),0,duration,epsabs=1e-12)[0]
    scheduled=quad(lambda t:src((t-r)+r),0,duration,epsabs=1e-12)[0]
    local=quad(lambda t:beta(t)**2*beta(t)/r,0,duration,epsabs=1e-12)[0]
    assert abs(scheduled-target)<1e-11
    print('variable beta amplitude',amp,'target',target,'delayed',delayed,'scheduled',scheduled,'single clock',local,'delay error',abs(delayed-target))
# Exact fixed-shell operator comparison with common reference per edge.
# A single A clock lapse cannot provide different N_m to simultaneous edges.
for D in [2,3,4,5,8,16,32,64]:
    T=D/2; x=np.arange(1,D)-T; z=x*x/T**2; N=np.sqrt(1-z); mask=z>0
    if np.any(mask):
        a=z[mask]; b=a/N[mask]; scale=a@b/(a@a); err=np.linalg.norm(scale*a-b)/np.linalg.norm(b)
        print('D',D,'distinct active lapse',len(set(N[mask])),'best common clock multiplier',scale,'relative gap error',err)
        if len(set(N[mask]))>1: assert err>1e-8
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
# Reciprocal beat-rate identity: equal local reference frequency w0 at A and B.
# A receives B at N*w0; B receives A at gamma*w0, constant radius transverse links.
beaterr=phaseerr=0.
for eta in np.linspace(-3,3,121):
    gam=np.cosh(eta); N=1/gam; b=np.tanh(eta)
    a_beat=1-N; b_beat=gam-1
    beaterr=max(beaterr,abs(a_beat+b_beat-b*b/N))
    phaseerr=max(phaseerr,abs(2*np.pi*gam*a_beat-2*np.pi*b_beat))
assert max(beaterr,phaseerr)<1e-12
print('121 reciprocal beat controls',beaterr,'matched orbit integrated phase equality',phaseerr)
print('final sha256',sha256(Path(__file__).read_bytes()).hexdigest())
