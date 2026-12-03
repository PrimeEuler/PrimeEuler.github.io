import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
th,a,b,mu=s.symbols('theta a b mu',real=True)
u=(1-b*s.cos(th))/a
h2=mu*a
E=s.factor(h2*(u**2+s.diff(u,th)**2)/2-mu*u)
assert s.simplify(s.diff(u,th,2)+u-1/a)==0
assert s.simplify(E-mu*(b*b-1)/(2*a))==0
assert s.simplify(1+2*E*h2/mu**2-b*b)==0
# Levi-Civita coordinates X=(q²-w²)/2, Y=qw, r=(q²+w²)/2.
q,w,P,Q,energy=s.symbols('q w P Q energy',real=True)
r=(q*q+w*w)/2
K=(P*P+Q*Q)/4-energy*r-mu
# r(H-E) = K; regularized Hamiltonian, dt/ds=r
assert s.simplify(r*((P*P+Q*Q)/(2*(q*q+w*w))-mu/r-energy)-K)==0
assert s.diff(K,q,2)==-energy and s.diff(K,w,2)==-energy
print('5 symbolic assertions passed')
for b0 in [0.,.6,1.,1.4,-.6]:
    a0=mu0=1.; theta0=np.pi/2; r0=a0/(1-b0*np.cos(theta0)); h=np.sqrt(mu0*a0)
    er=np.array([np.cos(theta0),np.sin(theta0)]); et=np.array([-np.sin(theta0),np.cos(theta0)])
    vr=-h*b0*np.sin(theta0)/a0
    y0=np.r_[r0*er,vr*er+h/r0*et]
    def rhs(t,y):
        xy=y[:2]; return np.r_[y[2:],-mu0*xy/np.linalg.norm(xy)**3]
    sol=solve_ivp(rhs,[0,8],y0,t_eval=np.linspace(0,8,1601),rtol=2e-12,atol=2e-14,method='DOP853'); assert sol.success
    x,y,vx,vy=sol.y; rr=np.hypot(x,y); hh=x*vy-y*vx
    en=(vx*vx+vy*vy)/2-mu0/rr
    ax=vy*hh-mu0*x/rr; ay=-vx*hh-mu0*y/rr
    errs=[np.max(abs(rr-a0-b0*x)),np.max(abs(en-mu0*(b0*b0-1)/(2*a0))),np.max(abs(hh-h)),np.max(np.hypot(ax+mu0*b0,ay))]
    assert max(errs)<1e-8
    print('b',b0,'plane, energy, h, RL errors',*[float(v) for v in errs])
