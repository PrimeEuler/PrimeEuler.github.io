# Gravity v15.2422 — Dynamic tidal clock kernels, affine quarter stability and wave countercontrol

Gates 2526–2529. Initial/prewrite latest commit 506f6991ae4accc3b56231aba5968a693834f81f (v15.2421 Audit liveness). Additive only. Independent audit pending. Audit Round 767 verified v15.2397-Gravity through v15.2401, but reported Gravity's v15.2397 number collided with earlier Audit v15.2397; acknowledge and retain both immutable files, refer to Gravity entry by commit 342d7e17ddb015772c4b1c84b8c57c293cae9455. Sandbox v15.2403 (5ac7abab...), deposit v15.2405 (1eeb82b...), Audit Round 769 (161ba575...) close execution and reproducibility gap, not continuum convergence. N=48 nt=17 q=(-3.162340e-5,-2.390458e-5,+2.623386e-5), Z=(+1.037454e-4,+1.849247e-4,-3.235950e-4), residual=(-9.106318e-5,+2.129387e-5,+4.047518e-5); q moves 9–23% from N32 to N48. Coordinate-stationary protocol, not Fermi radar apparatus. No reinterpretation of these outputs as radar.

2526 [D/C] Local central geodesic Fermi clock, equal initially physical radial arm lengths L, mirrors initially at rest, c=1. Prescribed radial metric to first order ds²=-(1+E_i(t)r²)dt²+dr², ignore spatial curvature gradients on radial arms; for general Fermi expansion higher spatial terms must be controlled. Weak tidal perturbations and reflection at background t=L, no recoil. Held roundtrip perturbation delta T_i=-1/2 integral_0^{2L} E_i(t) r0(t)^2 dt, r0=min(t,2L-t). Free mirror displacement at reflection delta r_i=-L integral_0^L (L-t) E_i(t)dt, roundtrip gets extra 2 delta r_i. Central clock is t. Thus normalized differential R_h=(T_x-T_y)/(2L)=-1/(4L) integral r0² Delta E; R_f=R_h-integral_0^L (L-t) Delta E. For vertex screen along z, q=-1/(2L) integral_0^L t(L-t) Delta optical R dt along ray at Born order; optical R includes magnetic and spatial curvature, not just electric Riemann on central worldline. Fixed physical affine length L at zeroth order; isotropic endpoint shift has no first-order tracefree effect.

2527 [D/C] Restricted matched-tide comparator E_x=-E_y=epsilon f(t/L) and Delta optical R=4 epsilon f(t/L), imposed along ray (not a general field solution). Set z=epsilon L², x=t/L. Positive kernels S=2x(1-x) on [0,1], H=min(x,2-x)^2/2 on [0,2], M=2(1-x) on [0,1], zero outside supports. q=-z integral S f; R_h=-z integral H f; R_f=-z integral(H+M) f. For f=1, moments (S,H,M)=(1/3,1/3,1); for f=x (1/6,1/3,1/3); for f=x² (1/10,11/30,1/6); for f=x³ (1/15,13/30,1/10). Hence q-R_f/4=0 for any affine f, even if ratios undefined at zero response. For f=A+B x+C x²+D x³ residual=z(C/30+D/15). Smooth slowly varying profile f(t)=E_x(t)/epsilon evaluated at t=Lx gives leading residual L^4 E_x''(0)/60, with error O(L^5 sup |E_x'''|); dimensionless. Constant and linear matching is moment cancellation, not proof of protected quarter coupling.

2528 [N/C] Harmonic comparator f=cos(omega*x+phase), omega dimensionless physical angular frequency times L. Local execution of cone2526.py passed 3 exact moment tuple checks and 36 complex kernel quadrature comparisons versus polynomial antiderivative recurrence, max difference 2.1500132430867456e-13. SHA256 3c11b20f2d8cb4563115f5a83a1801d957529a46d4b0d1d56c4419e87e9cd93a. Phase zero q/R_f for omega=.1,.5,1,2,3,4: .2501249225,.2530741295,.2615555647,.2736664082,.0803315232,-.8270371270. Ratios undefined at radar zeros. Large omega is a formal kernel comparator, not justified generic Fermi spatial truncation or self-consistent curvature wave. Complex ratio depends on frequency and phase response, not a new oscillator coupling.

2529 [D/C] Physical countercontrol: linear vacuum TT plane wave h_xx=-h_yy=h(t-z), propagating +z. E_x=-E_y=-h''/2 on central geodesic. For co-propagating photon l=partial_t+partial_z, derivative of h along l vanishes, h_al=h_ll=0, hence screen optical R_albl=0 exactly at linear order, q_z=0, whereas short transverse radial free radar differential is generically nonzero, R_f=-4 E_x(0)L²/3+O(L³ sup|E_x'|) at leading order for initially stationary Fermi mirrors. Initial Fermi rest not TT-coordinate rest in general. This physical control disproves generic identification Delta optical R=2 Delta E and quarter universality even for slowly varying waves. No new K4 selector. Next: evaluate optical and electric tensors separately from the audited full metric along physical worldlines, including lapse/shift and spatial gradient corrections, with matched initial preparation; do not apply toy kernels to Sandbox coordinate-stationary data without new apparatus calculation. Preserve other lanes.

Reproducer (executed bytes):
```python
import sympy as s
import numpy as np
from scipy.integrate import quad
x=s.symbols('x',real=True)
# positive kernel magnitudes; q=-z*S, held=-z*H, free=-z*(H+M)
S=2*x*(1-x); H1=x*x/2; H2=(2-x)**2/2; M=2*(1-x)
def moments(j):
    a=s.integrate(S*x**j,(x,0,1))
    h=s.integrate(H1*x**j,(x,0,1))+s.integrate(H2*x**j,(x,1,2))
    m=s.integrate(M*x**j,(x,0,1))
    return a,h,m,s.simplify((h+m)/4-a)
for j in range(4):print('moment',j,moments(j))
assert moments(0)==(s.Rational(1,3),s.Rational(1,3),s.Integer(1),0)
assert moments(1)==(s.Rational(1,6),s.Rational(1,3),s.Rational(1,3),0)
assert moments(2)==(s.Rational(1,10),s.Rational(11,30),s.Rational(1,6),s.Rational(1,30))
# harmonic response against independent closed forms (complex unit forcing)
w=s.symbols('w',real=True,nonzero=True)
# numeric direct quadrature and integration by parts analytic moment polynomials
# integrate polynomials against exp(i w x) using antiderivative recurrence
polys=[(S,0,1),(H1,0,1),(H2,1,2),(M,0,1)]
def analytic(poly,a,b,w):
    p=s.Poly(poly,x); iw=1j*w
    def ant(t):
        return np.exp(iw*t)*sum((-1)**j*float(s.diff(poly,x,j).subs(x,t))/iw**(j+1) for j in range(p.degree()+1))
    return ant(b)-ant(a)
def numerical(poly,a,b,w):
    f=s.lambdify(x,poly,'numpy');return quad(lambda t:f(t)*np.cos(w*t),a,b,epsabs=1e-13)[0]+1j*quad(lambda t:f(t)*np.sin(w*t),a,b,epsabs=1e-13)[0]
err=0; count=0
for w in [.1,.25,.5,1.,2.,3.,4.,6.,8.]:
    aa=[analytic(p,a,b,w) for p,a,b in polys]; nn=[numerical(p,a,b,w) for p,a,b in polys]
    err=max(err,max(abs(a-b) for a,b in zip(aa,nn)));count+=4
    ss,h1,h2,m=nn; f=h1+h2+m
    print('omega',w,'cos phase ratio',ss.real/f.real,'complex ratio',ss/f,'residual cosine',f.real/4-ss.real)
assert err<1e-11
print('comparisons',count,'max discrepancy',err)
```
