import numpy as np
import sympy as S
from scipy.integrate import solve_ivp
q,q0,k,mu=S.symbols('q q0 k mu',positive=True)
r=(q*q+k)/2
F=q*q/(q*q+k)
t=(q**3-q0**3+3*k*(q-q0))/(6*S.sqrt(mu))
T=((q*q+k)**S.Rational(3,2)-(q0*q0+k)**S.Rational(3,2))/(6*S.sqrt(mu))
checks=[S.diff(t,q)*S.sqrt(mu)-r,S.diff(T,q)*S.sqrt(mu)-r*S.sqrt(F),S.diff(r,q)/S.diff(T,q)-S.sqrt(2*mu/r),S.diff(r,q)/S.diff(t,q)-S.sqrt(2*mu*F/r)]
assert all(S.simplify(c)==0 for c in checks)
print('symbolic checks',len(checks))
# independent Cartesian trajectory using interpolated regularized output time as evaluation grid
for b in [0.,.6,1.,1.4,-.6]:
    E=(b*b-1)/2; x0,y0=0.,1.; vx0,vy0=-1.,-b
    # at q=w=1: vx=q*qdot-w*wdot, vy=w*qdot+q*wdot; dt/ds=r=1
    dq0=(vx0+vy0)/2; dw0=(vy0-vx0)/2
    def rhs(s,z):
        q,w,dq,dw,t=z; return [dq,dw,E*q/2,E*w/2,(q*q+w*w)/2]
    z=solve_ivp(rhs,[0,4],[1,1,dq0,dw0,0],t_eval=np.linspace(0,4,1001),rtol=1e-12,atol=1e-14,method='DOP853')
    assert z.success
    Q,W,DQ,DW,t=z.y; R=(Q*Q+W*W)/2; X=(Q*Q-W*W)/2; Y=Q*W; VX=(Q*DQ-W*DW)/R; VY=(W*DQ+Q*DW)/R
    def cart(t,z):
        xy=z[:2]; return np.r_[z[2:],-xy/np.linalg.norm(xy)**3]
    c=solve_ivp(cart,[0,t[-1]],[x0,y0,vx0,vy0],t_eval=t,rtol=1e-12,atol=1e-14,method='DOP853'); assert c.success
    errs=[np.max(np.abs(c.y-np.array([X,Y,VX,VY]))),np.max(np.abs(DQ**2+DW**2-E*R-1)),np.max(np.abs(R-1-b*X))]
    assert max(errs)<1e-8
    print('b',b,'end time',t[-1],'state,constraint,plane errors',*errs)
# zero energy 3 fixed-label outward trajectories with both clock integrals
for k0 in [.5,2.,4.]:
    def rhs(s,z):
        q,t,T=z; r=(q*q+k0)/2; return [1,r,q*np.sqrt(q*q+k0)/2]
    z=solve_ivp(rhs,[0,5],[1,0,0],t_eval=np.linspace(0,5,1001),rtol=1e-12,atol=1e-14,method='DOP853'); assert z.success
    Q,t,T=z.y; te=(Q**3-1+3*k0*(Q-1))/6; Te=((Q*Q+k0)**1.5-(1+k0)**1.5)/6
    err=max(np.max(abs(t-te)),np.max(abs(T-Te))); assert err<1e-8
    print('k',k0,'clock error',err,'final t,T',t[-1],T[-1])
# matched-radius clock for general Kepler E and angular momentum h
R,H,E,M=S.symbols('R H E M',positive=True)
V2=2*(E+M/R); Vrad2=V2-H/R**2
assert S.simplify((Vrad2/V2).subs({E:0,H:M*k})-(1-k/(2*R)))==0
# radial acceleration in matched clock, not the angular orbit's own acceleration
assert S.simplify(S.diff(V2,R)/2+M/R**2)==0
# Jacobi metric: 2 mu/r * 2r(dq²+dw²) = 4 mu(dq²+dw²)
assert S.simplify((2*mu/r)*(2*r)-4*mu)==0
print('3 additional symbolic radial-clock/Jacobi checks passed')
# independent radial Cartesian-free 1D orbit compared with matched clock t0
for k0 in [.5,2.,4.]:
    Q=np.linspace(1,6,1001); R=(Q*Q+k0)/2
    T=((Q*Q+k0)**1.5-(1+k0)**1.5)/6
    rr=solve_ivp(lambda t,z:[z[1],-1/z[0]**2],[0,T[-1]],[R[0],np.sqrt(2/R[0])],t_eval=T,rtol=1e-12,atol=1e-14,method='DOP853'); assert rr.success
    err=np.max(abs(rr.y[0]-R)); assert err<1e-8
    print('radial clock independent orbit k',k0,'radius error',err)
