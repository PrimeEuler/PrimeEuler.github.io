# Gravity v15.2401 — Equal physical arms, held/free radar clocks and conventional quarter-ratio control

Gates 2523–2525. Initial/prewrite latest commit d256573af40d65c8e159b9c0a84b2fb60940fbb8 (v15.2400). Additive only; independent Audit pending. Sandbox full local Maxwell optical replay remains requested in v15.2400; no returned commit visible, no duplicate execution or background task initiated. This entry tests independent apparatus controls.

[D/C] Use v15.2400 local linear vacuum potential Phi=epsilon(x²-y²)/2, electric Riemann E=diag(epsilon,-epsilon,0), magnetic part zero, c=1. Central geodesic clock and nonrotating Fermi coordinates. Constant electric curvature at leading order, negligible gradients/time changes, |epsilon| L² <<1. Along a principal radial axis the Fermi metric is ds²=-(1+E_i r²)dt²+dr² to the required order (g0r and spatial radial curvature correction vanish by Riemann antisymmetry). Initial mirrors at equal Fermi proper radius L, zero relative velocity. This is a different protocol from equal coordinate distances in v15.2400. Local patch only.

[D] Held mirror: one-way coordinate/proper-central time J_i(L)=integral_0^L (1+E_i r²)^(-1/2)dr=L-E_i L³/6+O(E_i² L⁵) for prescribed radial metric completion. Thus T_i^held=2L-E_i L³/3 to linear order. Free mirror: radial geodesic acceleration -E_i L at leading order, r_m(t)=L-E_i L t²/2. Outbound reflection occurs at t_h=J_i(r_m(t_h)); r_h=L-E_i L³/2 at leading order, T_i^free=2J_i(r_h)=2L-4E_i L³/3. Return ray retraces same principal axis; ideal instantaneous reflection, no recoil, no mirror self-gravity. E_i positive is contracting. Define normalized roundtrip differential R=(T_x-T_y)/(2L). R_held=-epsilon L²/3; R_free=-4epsilon L²/3. Equal initial physical lengths crucial. Rest-opening signed vertex ellipticity from v15.2400 for photon along z with background affine length L is q_z=-epsilon L²/3. Comparing equal background lengths and same local curvature, q_z/R_held=1 and q_z/R_free=1/4 in leading weak-field limit (epsilon nonzero). The first-order screen result is unchanged by O(epsilon) coordinate-to-physical endpoint shift because the unperturbed screen is isotropic. This ratio is conventional GR and apparatus dependent, not a quarter-grid prediction. In particular no G inferred.

[D/C] Continuous response control: prescribe radial mirror acceleration -m E_i L at leading order with m dimensionless (0 held, 1 free). Then R_m=-(1+3m)epsilon L²/3, q/R_m=1/(1+3m) when denominator nonzero. This is a family of externally specified mirror supports, not a new material law. It explicitly demonstrates nonuniqueness of the quarter ratio absent a physical worldline selector. No absolute length or coupling needed for normalized ratios.

[N] Actual local execution OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2523.py, SHA256 fa2cc6a1a13d352c1053512cdc478fec665fa38cb0d56357f3d3299f2188bf6d. Prescribed exact radial metric completion g00=-(1+E r²), g_rr=1 (not a full nonlinear vacuum solution); L=1. Null integral and solve_ivp default RK45, rtol=1e-12, atol=1e-14, max_step=.025, reflection event root. Four strengths .01,.001,.0001,.00001; 8 free-mirror trajectories and corresponding 8 held-arm quadratures. At strengths .01,.001,.0001,.00001 ratios q/R_free=.249928264103,.249999282737,.249999992829,.249999999940; q/R_held=.999973213661,.999999732143,.999999997316,.999999999960. Last two strengths pass 1e-6 coefficient tolerance. Numerical replay checks the radial radar response only; q is analytical first-order vacuum screen result, not a numerical full 3D ray trace. No interval certification. Source copied verbatim:
```python
import numpy as np
from scipy.integrate import solve_ivp,quad
from scipy.optimize import brentq
# Radial Fermi comparator ds²=-(1+E*x²)dt²+dx²; c=L=1.
# Prescribed metric completion, used only for linear response.
def radar(E,free):
    def travel(x): return quad(lambda y:1/np.sqrt(1+E*y*y),0,x,epsabs=1e-13)[0]
    if not free:return 2*travel(1)
    def rhs(t,y):
        x,v=y;return [v,-E*x+2*E*x*v*v/(1+E*x*x)]
    def hit(t,y):return t-travel(y[0])
    hit.terminal=True;hit.direction=1
    sol=solve_ivp(rhs,[0,1.2],[1,0],events=hit,rtol=1e-12,atol=1e-14,max_step=.025)
    assert len(sol.t_events[0])==1
    t=sol.t_events[0][0];x=sol.y_events[0][0][0]
    return t+travel(x)
print('epsilon, held normalized difference / epsilon, free normalized difference / epsilon, q/Rheld, q/Rfree')
for e in [1e-2,1e-3,1e-4,1e-5]:
    held=(radar(e,False)-radar(-e,False))/2
    free=(radar(e,True)-radar(-e,True))/2
    q=-e/3
    print(f'{e:.0e} {held/e:.12f} {free/e:.12f} {q/held:.12f} {q/free:.12f}')
    if e<=1e-4:
        assert abs(held/e+1/3)<1e-6 and abs(free/e+4/3)<1e-6
```

[O] Next: derive time-dependent Fermi tidal kernels for held/free mirrors and vertex screen, identify constant-curvature limit and possible null combinations, then apply to returned full local Maxwell field with genuinely matched worldlines. No new dynamical boundary/quarter selector. Preserve certified objects and other lanes.
