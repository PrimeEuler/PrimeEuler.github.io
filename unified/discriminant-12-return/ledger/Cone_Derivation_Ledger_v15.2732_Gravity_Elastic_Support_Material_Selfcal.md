# Cone Derivation Ledger v15.2732 — Gravity: elastic support equilibrium and conditional material self-calibration (G2826–2831)

2026-12-22. Additive continuation after v15.2731 (Round 814, 251cbae014a991ab0bf98abbcaa50e746bcb5047). Audit independently re-executed all five G2821–2825 scripts, verified all ten files and exact identities, and found no mathematical/provenance error. New gates await independent audit. Preserve prior certified objects. The earlier raw detector uniqueness and source-specific K4 transport remain separate open work.

Scope: explicitly chosen static weak-field local GR and ideal 2D small-strain isotropic elastic support plus geometrical optics comparator. No new gravitational source law, G derivation, constitutive identification of Cone grids, empirical apparatus, K4 coupling, sensitivity forecast or novelty over existing gradiometry. No optical blocking, diffraction, polarization or retroreflector geometry/latency model.

## G2826 — Concrete clamped elastic disk with metric strain

Choose circular ideal 2D elastic sheet of reference radius R_d, effective 2D Lamé coefficients lambda, mu (mu>0, lambda+mu>0), surface mass density rho_m, m=rho_m c²>0. Clamped outer circumference in central observer's static spatial normal chart. Mirror launch/receiving mounts follow sheet displacement via ideal kinematic coupling; optical vacuum paths separate from mechanical material. Central focal detector and geometry reference held at origin independently. This is a specified boundary-value comparator, not realistic solid hardware or free-fall support. Ignore self-gravity, prestress, out-of-plane mechanics, mass of optical elements, fixture flexibility and dynamical loading. Small curvature, gradient and displacement gradients assumed uniformly; elastic ratios are parameters, not inferred physical materials.

In plane X=(X,Y), H=[[A,B],[B,C]], trace t=A+C, H_dev=H−t I/2, F=(U,V). Potential phi=X·H X/2+F·X, static body load −m(HX+F). In normal chart G2821, the in-plane metric prestrain relative to Euclidean reference is
e_g=−t (|X|² I−XX^T)/6.
Total material strain e= sym grad w+e_g. Stress sigma=2mu e+lambda tr(e)I; linearized equilibrium div sigma−m(HX+F)=0 (connection×stress second order around unloaded flat reference). Direct differentiation gives div sigma_g=(mu−lambda)t X/3. Set
d=m/[4(lambda+3mu)],
b=[m/2+(lambda−mu)/3]/[8(lambda+2mu)],
j=m/[2(lambda+3mu)]=2d.
Then exact clamped solution
w(X)=−(R_d²−|X|²)[d H_dev X+b t X+j F].
Verified polynomial equilibrium and boundary, and independently solved six-parameter affine-vector times (R_d²−r²) ansatz. Positive elastic energy under mu>0, lambda+mu>0 and Dirichlet boundary (no homogeneous rigid mode) gives uniqueness in linear energy problem. The metric strain term matters; this is not a purely Newtonian sag imposed in coordinate space.

## G2827 — Elastic proper-clock timing and material-independent off-diagonal observable

Equal confocal h, P=(p,y), Q=−P, S=(L,y), E=−S; p=h(D²−1), y=2hD, r=h(1+D²), u=(−1,0), v=−P/r, T0=2L+4h. All supported contact points inside R_d and L>|p|. Launch and receiver material planes and fiducial points move with sheet. G2822 same-clock half roundtrip (ideal reciprocal reversal) T_P plus elastic correction
T_el = u·[w(E)−w(S)] + (u−v)·[w(P)−w(Q)].
First-order endpoint and reflected direction variations tangent to fixed surfaces cancel by Fermat. Clock lapse at moved S differs from nominal lapse only at second order in curvature/gradient × w. Uniform-gradient displacement is inversion-even, cancels from T_el; uniform proper-clock gradient terms remain low-degree nuisances. Using q=D², E(q),O(q) and high coefficients e2,e3,o2,o3 of G2822, exact total curvature matrix columns A,B,C:
e2 row = (2h²/3)[12Lb+6Ld−2L+18bh−15dh+h, 0, 12Lb−6Ld−2L+18bh+15dh+8h]
e3 row = (2h³/3)[6b−9d+1, 0, 3(2b+3d+2)]
o2 row = (2h³/3)[0,18d−5,0]
o3 row = (2h³/3)[0,6d+1,0].
Independent of disk radius in these high coefficients; low coefficients depend on radius. Same flat ten mirror/input nuisances, common clock bias/gain and unknown uniform gradient canceled. Crucially
h²B=3(3o3−o2)/(16h)
EXACT independent of d,b in this model. Not independent of arbitrary extra shell/face sag or arbitrary geometry. If B≠0, d=[3o3/(2h³B)−1]/6 follows. Timing even determinant =
8h^5(144Lbd+30Lb+3Ld−5L+72bdh+24bh−12dh−h)/9.
Known-material timing ranks three in six checked examples. Not universal: lambda/mu=1,L/h=10,m/mu=−2+2 sqrt(3297)/21≈3.4685 gives mathematical singularity, outside ordinary slow-sound material regime; no physical singular claim. Independent elastic-product nuisance (d(A−C),dB,b(A+C) as free linear variables) timing quotient has rank 1 at sampled geometry, with B surviving. Linear test coefficients and dimensionless material ratios chosen for reproducible algebra, not a finite weak-field experiment.

## G2828 — Shape-response Jacobian, joint readouts including focus

Original isotropic coordinate ray model G2816/G2818 plus physical worldtube map x=X+xi(X)+w(X), xi=G2821 normal chart shift. For arbitrary smooth planar displacement W(X), first face nominal tangent t=(D,1), shifts dp=W(P), dq=W(Q), source/receiver ds=W(S), de=W(E). Launch orientation follows material X tangent alpha=(grad W)_yx(S); output angle relative material X tangent, position relative de fiducial in receiver plane. Independent fixed central perpendicular-to-v focal screen. For face-only added sag ds=de=alpha=out-axis rotation=0. Derive py=ds_y+(p−L)alpha, pnormal=dp_x−D dp_y, qnormal=dq_x−D dq_y, p_hit=(D py+pnormal,py).
psi1=−(py−dp_y)/(2r)+(D dp'_y−dp'_x)/(1+D²), dp'=(grad W)(P)t; omega=2psi1−alpha;
miss=Jv·p_hit+r omega;
qy=miss+r omega−eta qnormal;
psi2=(qy−dq_y)/(2r)+(D dq'_y−dq'_x)/(1+D²), dq'=(grad W)(Q)t;
beta=2psi2−omega, pos=qy+(-L−Q_x)beta−de_y, output angle=beta−(grad W)_yx(E).
Time correction as G2827 with endpoints/mirrors. Verify rigid co-motion cancels outer channels, arbitrary common rigid shift/rotation with fixed mounts matches G2812, and full curvature/elastic timing agrees G2827. The normal map is a change of chart for same worldtubes while w changes physical supports. Output position and angle are first-order local relative material readouts, not global absolute coordinate measurements.

Exact quotients for h=1/2,L=5,R_d=8,D=±3/2,±2,±5/2,±3, all within disk and selected face conditions. Baseline nuisance: ten flat align/source variables, constant clock bias, two unknown gradients. Known material lambda/mu=1,m/mu=10 (d=5/8,b=5/24,j=5/4) ranks:
channel | known elastic | independent elastic products | prescribed radial + independent cubic sag | independent elastic products + cubic sag
focus | 2 | 0 | 0 | 0
angle+position | 3 | 1 | 0 | 0
timing | 3 | 1 | 0 | 0
focus+time | 3 | 1 | 0 | 0
all exterior | 3 | 2 | 1 | 0
all channels | 3 | 2 | 2 | 0
Independent elastic products here are conservative separate columns d(A−C),dB,b(A+C),jU,jV with no shared-coefficient relation. Sag per G2824 four additional free cubic face-shift modes (endpoints not sagged), imposed on prescribed normal-frame comparator or together with independent elastic products. "Sag" only column means prescribed radial mounts plus sag, not an assertion for all known material+sag combinations. At stated geometry unobservable curvature directions for all channels: independent elastic product case (−58/35,0,1); sag-only (−23/5,0,1); combined all three. Focal readout recovers some combinations in sag-only case beyond exterior channels but does not close curvature by itself. This is a negative for those unrestricted nuisance sets, not a conclusion that an actual supported system is blind.

## G2829 — All-height rank certificates and local unknown-material calibration

Clear common polynomial denominators per channel from exact rational functions at h=1/2,L=5,R_d=8 and stack monomial coefficients over D. All-height symbolic ranks agree exactly with finite examples: timing and all-channel quotient increments independent elastic products (1,2), sag-only (0,2), combined (0,0). Increasing number of sampled ray heights alone cannot rescue these unrestricted models at this geometry.

In actual clamped disk the material products share d,b and j=2d. Local unknown d,b derivative columns at nonzero static field H0,F0 are Ed H0+2Eg F0 and Et H0 (Ed,Et,Eg are deformation derivatives for d,b,j). Test exact all-height rank at d=5/8,b=5/24:
- generic (A,B,C)=(1/7,−2/11,3/13), F=(2/17,−3/19) or zero: timing-only curvature increment 2, material increment 1; external and all channels curvature increment 3 and material increment 2. Focus-only increment 0.
- diagonal B=0, A=1/7,C=3/13, F=0: timing curvature increment 1 and external/all curvature increment 2; material increment 1 external/all. Cannot simply assume generic identifiability without rotation or auxiliary calibration.
- trace-free example A=1/7,C=−1/7,B=−2/11 and pure-cross example: timing and all exterior increment 3, material increment 1 (trace factor vanishes).
These are local tangent results, not global inversion and not evidence of calibration in a real materials system. G2831 gives constructive inversion for this model.

## G2830 — Independent numerical controls

Independent 2D Dirichlet Galerkin weak-form solve, 20 basis functions ((1−r²/R_d²) × monomials degree≤3 × coordinate vectors), Gaussian radial-squared and uniform angular quadrature. Solve stiffness system incorporating body force and metric prestrain, not a reuse of symbolic polynomial solution. At lambda=mu=1,m=10,R_d=8, 8 seeded load directions, max relative displacement discrepancy 1.197605810293633e-14 across independent interior sample points; minimum discrete energy eigenvalue 0.09295916617867198. This validates the specified linear continuum problem, not optical hardware.

Independent nonlinear ray integration in original isotropic metric with inverse mapped supported surfaces (normal shift+elastic displacement+arbitrary cubic sag), material launch direction and output local relative readouts. Scales h=1/4,1/2, D=±1.2,±1.8,±2.5, L=5,R_d=8, known normalized material, 36 seeded 9-parameter directions (five potential coefficients plus four sag coefficients), double precision. Baseline max 3.552713678800501e-15. Centered derivative maxima 1.0827217863607075e-5 and 2.7058317186856584e-6 absolute at epsilon 1e-6,5e-7; relative 7.446252154898247e-8,1.8643851235707945e-8 (factor ~4). Nonlinear finite metric and finite map are derivative controls only, not nonlinear elasticity/vacuum model. Roundtrip reciprocal time obtained from one-way time and proper lapse (independent reverse already G2823); no sensor hardware modeled.

## G2831 — Constructive self-calibration for constrained elastic model

If B≠0, recover B from odd coefficient invariant G2827 then d from o3, independent of material stiffness. Now known d, treat b(A+C) as one unknown linear nuisance, and even allow optical and elastic uniform-gradient columns independently. At h=1/2,L=5,R_d=8, eight signed heights above, joint external angle+position+timing has 24 rows, nuisance rank 11. In rational left-nullspace quotient of nuisance (including b trace product), curvature matrix affine in d has explicit nonzero 3×3 minor 477064(558d+67)(2746d+287)/14730115 for the printed basis/row order; positive for all d>=0. Same witness in full-channel quotient. This proves conditional exact curvature recovery for all physical nonnegative d at this chosen geometry, not just local rank at a single material choice. Unknown b trace product column also independently identifiable relative baseline nuisance. Exact linear-model injected inverse from simultaneous arbitrary nuisance, curvature (1/7,−2/11,3/13), material d=5/8,b=5/24 recovers all three curvature and both material response coefficients without radial calibration; b from trace product divided by A+C when nonzero. Synthetic coefficients not asserted valid finite weak gravity. No extra free sag here; G2829 obstruction remains with free cubic sag.

If B=0 but A≠C, rotate the known apparatus frame 45 degrees in same static planar field, B_45=(C−A)/2; unchanged d,b under isotropic same support/clamp model permits the same inversion. If both B and B_45 vanish, in-plane H isotropic; Ed zero on that direction and exact sampled quotient on K0,A+K0,C after independent gradient and b trace nuisance has rank 1 even timing alone. Recover isotropic curvature amplitude at this known restriction; absolute material d need not be identified. B→0 or trace→0 makes associated calibration ratios ill-conditioned (no noisy robustness claim), motivates rotation and calibration. Parameters d,b are response ratios, not absolute mechanical moduli. For l=lambda/mu, n=m/mu, d=n/[4(l+3)], b=[2d(l+3)+(l−1)/3]/[8(l+2)]. Derivative of b in l at fixed d=(1−2d)/[8(l+2)^2], singular at d=1/2; do not claim unique l,n there or independent absolute density/moduli.

## Status / next

Audit pending. Exact conditional support BVP, dimensionless material-independent off-diagonal timing, exact sampled and rational all-height obstruction for unconstrained product/sag nuisances, constructive self-calibration for stated clamped isotropic linear sheet with constrained unknown d,b, independent numerical controls passed. Mechanical geometry assumptions remain major: no freely falling support, real boundary compliance, arbitrary manufacturing errors, support mass/backreaction, thermal or suspension noise, time-varying motional optical delays, wave optics or physical implementation. Exact rank does not imply feasible measurement sensitivity. User's original focus is a useful separate channel; in this ideal known-material/constructive calibration external readouts already sufficient, and adding focus alone is not a general remedy for arbitrary shape uncertainty. Next derive elastodynamic response of specified clamped support (frequency-dependent Navier operator including damping), determine how odd stiffness-independent combination changes away from quasistatic limit and whether dynamic calibration can separate actual elastic eigenmodes from tidal signal; examine independent displacement metrology and conditioning. No gravitational constant identified.

## Reproducers

Run Python/SymPy/NumPy/SciPy from research-notes beside G2812–2825. Imports intentionally repeat existing checks in logs; new numerical solves independent as described. SHA-256:
55dd52676084cdc217d6f85fac7da7bec3f9eb36fc3522fa4c127c061d39fd45  cone2826_elastic_disk.py
f9967bbe44af354bc4ae36aa07e4c0eb846514db3e9ce83550457f95592cf41e  cone2826_elastic_disk_results.txt
c88eba6f132ae06c50312cf9f5bcf1753a98e44f0cd84859434ac9b74e0e42d6  cone2827_elastic_timing.py
1722d1c43f1e26352af54d8117d3a886afaecbacd1e944838b4c48a5a67078ee  cone2827_elastic_timing_results.txt
13cb629548a11a0ec3b03b621ade10f366e6450769e9ab5cfac154f13a954124  cone2828_elastic_spatial.py
2f624e82f5580465ac9bcd23af5f98712757bd9a81e15e8dd7e7444029e42ee9  cone2828_elastic_spatial_results.txt
2f7eb2b5f23e60ba826ab30d5872a2c7ddcefca4de12587891f71b8c7e1e323b  cone2829_elastic_identifiability.py
3d10054b9511ff900e43db85ffc70e8d9a86ef09ca1f7d10a48bede6e0344fb4  cone2829_elastic_identifiability_results.txt
0bc97907132f6a3ab378591d3e2d63738f3a887b2b097bf1d86e96f0503121ca  cone2830_elastic_controls.py
6259528782279f561ce90c27e88f9bab2f01635121f20d0c1a4750f68fb455ae  cone2830_elastic_controls_results.txt
e56ad760d1438be15f1bc4cdd26f5d0b2ad3a396b4e1b4aa63f2b180ee7eac36  cone2831_material_selfcal.py
9ac9d3dbd3bea2a8547a5ee36c89df2f037db6f03cc4ffe584837a48795e9fa1  cone2831_material_selfcal_results.txt
