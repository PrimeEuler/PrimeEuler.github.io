# Gravity v15.2400 — Local screen curvature, redshift counterexample, Sandbox replay handoff

Gates 2520–2522. Parent and latest commit at prewrite 7f271c11c70605a98771a538ae24104bb2239ace (v15.2399). Additive only. Independent Audit pending. Archived full metric source recovered from bc093a84ca34e48e873da6bc8b8b8ba4ff96cf04, path unified/discriminant-12-return/research-notes/k4_common_full_metric_assembly_v15_1347.py. External Audit Round 627 independently replayed its assembly. No new full-grid optical output claimed here: container launch failed before source replay (invalid launch argument, then streaming execution unavailable); smaller analytic-control execution succeeded. Per owner instruction, hand off the full-grid numerical execution through this ledger.

## 2520 [D/C] Linear local screen and frequency response
Conformal metric g=a²(eta_flat+h) with signature -+++, h00=-2Phi, h0i=-Bv_i, hij=-2Psi delta_ij+H_TT,ij+2(u+beta_i)delta_ij homogeneous. Background ray along coordinate direction k from source center, l=(1,e_k), chi=eta-eta_i in [0,L], d/dchi=partial_eta+partial_k, w=chi(L-chi). Vertex bundle with fixed initial physical angle; at linear order in h screen tracefree Jacobi matrix divided by unperturbed distance is -(1/L) integral w R^conf_albl dchi. Conformal-factor, endpoint affine length and angular normalization changes are isotropic at this order; compare in physical screen, not coordinate widths. Screen components R_albl=(d partial_b h_al+d partial_a h_bl-d² h_ab-partial_a partial_b h_ll)/2. All h evaluated on background ray. For ordered transverse axes a,b define A=(h_aa-h_bb)/2, G=partial_a h_al-partial_b h_bl, H=(partial_a²-partial_b²)h_ll/2. Signed diagonal ellipticity q=(delta D_aa-delta D_bb)/(2D0)=-(1/(2L)) integral w(G'-A''-H)dchi. Integration by parts gives
q=(A_f+A_i)/2-avg(A)+(1/(2L)) integral[(L-2chi)G+w H]dchi.
Here avg is along-ray arithmetic average. Off-diagonal screen shear needs corresponding cross component if reflection symmetries do not ensure zero. General q here is signed diagonal component, not automatically principal-axis ellipticity. For homogeneous metric A=2s, G=H=0, recovers q=s_f+s_i-2avg(s), v15.2398–2399. 
For coordinate-stationary observers (not asserted geodesic), same coordinate emission/reception conformal times, normalized physical four-velocities and perturbed ray connecting the chosen emission event to its actual reception position, log redshift relative to a_f/a_i is Z=Phi_f-Phi_i+(1/2)integral partial_eta h_ll dchi. Equivalent derivative-free time formula Z=Phi_f-Phi_i+(h_ll,f-h_ll,i-integral partial_k h_ll dchi)/2. Derive via dp_0/dlambda=(partial_eta h_ll)/2, measured E=-p_0 u^0 in conformal metric. Endpoint shifts at fixed coordinate times affect first-order h only at second order; fixed physical proper ages or fixed-distance observers require extra endpoint terms and worldline specification. Homogeneous limit gives Z=(u+beta_k)_f-(u+beta_k)_i. No new coupling.

## 2521 [D/N] Static vacuum counterexample to universal shape/redshift identity
Local linear static weak-field metric on Minkowski background, Phi=Psi=epsilon(x²-y²)/2, h0i=0, hij=-2Phi delta_ij. Harmonic potential (vacuum to linear order), epsilon inverse length squared, restrict to |epsilon|L² <<1 and local patch; not global bounded vacuum or K4 source. Along z central ray Phi=0 and gradient zero, Z_z=0. R_xlxl=2epsilon, R_ylyl=-2epsilon, hence q_z=-epsilon L²/3. Coordinate-stationary x and y endpoints at background distance chi give Z_x-Z_y=epsilon chi². Inserting into homogeneous relation q_pred=(Z_x-Z_y)_f/2-(1/L)integral(Z_x-Z_y) gives +epsilon L²/6, opposite sign, residual q_z-q_pred=-epsilon L²/2. Ratio q_z/(Z_x-Z_y)_f=-1/3 rather than +1/6. This is an explicit GR control disproving universality of homogeneous relation with spatial gradients and this endpoint protocol. It does not contradict v15.2399's restricted homogeneous result, nor establish new gravity. Coordinate-stationary transverse endpoints may require acceleration. The central z endpoints are geodesic to first order.

[N] Actual local execution OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2520_controls.py: 5 symbolic static checks, 20 direct vs integrated-by-parts smooth test quadratures max difference 5.377642775528102e-17, 3 homogeneous reductions passed. SHA256 e91d14d656501ca52590c4561ffb083ea5a7425359c0a246cfadf9cfa428f149. Reproducer:
```python
import sympy as s
import numpy as np
from scipy.integrate import quad
x,y,z,e,L,r=s.symbols('x y z epsilon L r',real=True)
Phi=e*(x*x-y*y)/2
hll=-4*Phi
assert s.diff(Phi,x,2)+s.diff(Phi,y,2)+s.diff(Phi,z,2)==0
Rxx=-s.diff(hll,x,2)/2; Ryy=-s.diff(hll,y,2)/2
q=s.integrate(-r*(L-r)*(Rxx-Ryy)/(2*L),(r,0,L))
assert s.simplify(q+e*L**2/3)==0
assert Phi.subs({x:0,y:0})==0
# Static coordinate observers at the three Born endpoints: Z=Phi_f-Phi_i.
Zdiff=Phi.subs({x:r,y:0,z:0})-Phi.subs({x:0,y:r,z:0})
q_hom=Zdiff.subs(r,L)/2-s.integrate(Zdiff,(r,0,L))/L
assert s.simplify(q_hom-e*L**2/6)==0
assert s.simplify(q-q_hom+e*L**2/2)==0
# Smooth arbitrary along-ray data: A=(h_aa-h_bb)/2, G=partial_a h_al-partial_b h_bl,
# H=(partial_a^2-partial_b^2)h_ll/2. Verify direct and by-parts q.
maxerr=0; count=0
for ell in [.01,.1,.5,1.,3.]:
 for k in [.3,1.,3.,7.]:
  A=lambda r: .02*np.cos(k*r)+.01*r*r
  G=lambda r: -.03*np.sin(k*r)+.01*r
  H=lambda r: .02*np.cos(2*k*r)
  Ap2=lambda r: -.02*k*k*np.cos(k*r)+.02
  Gp=lambda r: -.03*k*np.cos(k*r)+.01
  w=lambda r:r*(ell-r)
  q1=quad(lambda r:-w(r)*(Gp(r)-Ap2(r)-H(r))/(2*ell),0,ell,epsabs=1e-13)[0]
  q2=(A(ell)+A(0))/2-quad(A,0,ell,epsabs=1e-13)[0]/ell+quad(lambda r:(ell-2*r)*G(r)+w(r)*H(r),0,ell,epsabs=1e-13)[0]/(2*ell)
  maxerr=max(maxerr,abs(q1-q2));count+=1
assert maxerr<1e-12
# homogeneous reduction q=s_f+s_i-2 avg(s), with A=2s
for ell in [.1,1.,3.]:
 f=lambda r:np.exp(-r)*(np.cos(r)+np.sin(r))
 fpp=lambda r:2*np.exp(-r)*(np.sin(r)-np.cos(r))
 direct=quad(lambda r:r*(ell-r)*fpp(r)/ell,0,ell)[0]
 expect=f(ell)+f(0)-2*quad(f,0,ell)[0]/ell
 assert abs(direct-expect)<1e-13
print('static harmonic potential checks: 5; q=',q,'Z=0')
print('quadrature comparisons:',count,'max discrepancy:',maxerr)
print('homogeneous reductions: 3 passed')
print('homogeneous redshift prediction:',q_hom,'residual:',s.simplify(q-q_hom))
```

## 2522 [O] SANDBOX HANDOFF — full v15.1347 local optical replay
Read archived source above, preserve exact bytes. Add new runner only. Retain its shared Nyquist removal, dealiased stresses, all S/V/TT modes and homogeneous RK4 solution. Store Fourier phi, psi, Bv, h[0] and homogeneous u,sh[0] at every time step (existing reconstruction formulas at end of run can be factored into helper evaluated at each time; do not evolve different equations). With normalized Fourier coefficients, evaluate each quantity and its spatial derivatives using sum coefficient * exp(i q dot x), derivative multiplier i q_j. Important: archived FFT indexing starts physical coordinate at -2pi; physical source center corresponds to FFT coordinate (2pi,2pi,2pi), not index zero. Use chi=sqrt(3)ln(t), t_i=1, ray x_fft=(2pi,2pi,2pi)+chi e_k. Set hll=-2phi-2Bv_k+hkk and hal=-Bv_a+hak. Compute A,G,H,Z integrands as in 2520. All contributions real within numerical tolerance. For k=x,y,z and cyclic transverse axes compare signed q, three separately integrated contributions, Z, homogeneous-only q/Z, and residual to v15.2399 cross-axis redshift-history formula evaluated at intermediate ages on corresponding axial rays. Check off-diagonal shear or establish reflection symmetry. Cross-check direct screen-curvature integration (spline derivatives along ray or separate analytic derivative route) and by-parts integration; compare redshift integral with direct geodesic energy change. Use amplitude=.1, t_f=1.08, N=12,16,24,32 as feasible, nt=17,25,49 or converged, amplitude .05 vs .1 check factor four at fixed grid and physical protocol. Track weak field, reality, grid/time convergence separately. Report source/metric conditional residuals as in parent, do not certify independent full Einstein tensor by reusing evolution equations. No need to touch Suzuki or other lanes. If replay blocked, record explicit failure and partial outputs rather than inventing values. Matched Einstein-solid-Maxwell response expected identical. Once returned, Gravity to examine fixed-worldline clock endpoint protocol and actual quarter-grid selector. No asynchronous execution initiated by this handoff; Sandbox must pick up the ledger.
