# Cone Derivation Ledger v15.2736 — Gravity: vacuum plane-wave axial readouts and mirror-tilt quotient (G2837–2841)

2026-12-22. Additive continuation after v15.2735 External Audit Round 816 (0024ffd55e59d1f96cf5086a1bb8761a031172c7). Audit hash-verified all ten artifacts and independently reran G2832–2836. Correct the single G2833 v15.2734 prose typo additively: snapshot relative bias at m/mu=1e6, Omega=.01 is **4.232334371190305e-06**, not 4.23224e-6. No prior files modified; all five prior gates computationally confirmed. New gates below await external audit.

**Scope:** exact vacuum pp-wave comparator with wave propagation along the normal to the selected mirror plane, two trace-free polarizations, weak-curvature first variations and finite-amplitude ray-tracing controls. This is a GR response, not a new coupling, source-specific K4 metric, apparatus sensitivity, or detector feasibility result. Geometry and held worldtubes explicitly chosen, clamped plane xy with ideal extruded mirrors, fixed calibrated readout planes and launch/reception clocks. Out-of-plane support flexure/offsets of readout frames are NOT solved. Arbitrary 3D incidence, independent Weyl components, self gravity, stress backreaction, physical diffraction/aperture, noise and material constraints remain open. Constant E at omega=0 is a static-profile pp-wave comparator, not the limit of a finite fixed-strain radiation source. The magnetic part here is locked to the electric part (type N), not independently inferred. No prior raw held-comoving uniqueness or K4 transport claim modified.

## G2837 — Exact vacuum geometry, electric and magnetic curvature

Set c=1, u=t-z, v=(t+z)/2, X=(x,y). Exact line element
ds² = -2 du dv + dX·dX + F(u,X) du²,
F=-X^T E(u) X, E=[[A,B],[B,-A]].
Compute full Christoffel, Riemann and Ricci in SymPy, convention
R^i_{jkl}=partial_k Gamma^i_{lj}-partial_l Gamma^i_{kj}+Gamma^i_{km}Gamma^m_{lj}-Gamma^i_{lm}Gamma^m_{kj}.
All Ricci components identically zero for arbitrary smooth A,B. R_{i u j u}=E_ij for i,j transverse, all other independent components zero in u,v,X chart. Central X=0 frame is orthonormal in t,x,y,z. Electric R_{itjt}=E (extend by zero), magnetic H_ij=epsilon_i^kl R_{kljt}/2=[[−B,A,0],[A,B,0],[0,0,0]]; explicit coordinate tensor transform verified. Null-wave propagation along +z; no multiplicative G inserted. E has dimension inverse length squared; geometric scale arbitrary, not a prediction of E. A and B are independent waveform amplitudes, unlike independently specified E and H. This comparator fixes the nonvacuum dynamic-scalar limitation in G2832–2836 only for the chosen wave class.

Nominal selected pair: h=.5, L=5, D signed, 1<|D|, p=h(D²−1), y=2hD, r=h(1+D²), a=L−p>0. S=(L,y), P=(p,y), U=(-1,0), V=−P/r. Forward path S -> P -> −P -> −S, segment lengths a,2r,a, T=2(a+r)=2L+4h. At s_f=a+r the unperturbed ray crosses X=0. All chosen points inside disk R=8. Physical mirrors are selected open branches, extruded along z, not the full parabola or complete cloaking structure. Rays reach focal and exterior planes approximately; geometric-optics controls use active two-axis return closure where needed.

## G2838 — First-order axial channel and proper half-return time

For a null geodesic, u is affine; normalize du/dlambda=1 separately on each segment, p=dX/du. Exact equations X'=p, p'=grad_X F/2, z'=(p·p+F−1)/2, t=u+z (prime per u). Thus at nominal plane ray unit tangent n on flat segment,
z'' = n·grad_X F + (partial_u F)/2 + O(E²)
= dF(X(s),s)/ds − (partial_u F)/2 + O(E²).
Assume source launches locally in plane, z(0)=z'(0)=0, prescribed in-plane support motion and extruded worldtube normals covectors (n_t,n_x,n_y,0). In t,x,y,z coordinates inverse metric g^{zt}=−F, g^{zx}=g^{zy}=0. Reflection k_out=k_in−2(k·N)N with unit spacelike N; hence out-of-plane coordinate component jump is O(E*deformation) for purely in-plane perturbation, and zero at first order. Normalizing k^u alters first-order z' only at second order. All shifts of nominal sample point/event time multiply O(E) slopes: also second order. Therefore first-order axial readout at a calibrated cross section independent of arbitrary first-order in-plane displacement/velocity/rotations (not only polynomial elasticity). Measured local axial slope relative calibrated in-plane reference equals z' at first order; all metric/frame normalization changes multiply the small axial component. No general independence from bending in z.

For pure waveform E(u)=E0 exp(-i omega u) and complex launch reference, let f(s)=F(X_nom(s),s), f0=f(0), J(s)=integral_0^s f(l)dl, J1(s)=integral_0^s(s-l)f(l)dl. Incident phase via Re(exp(i phase)*amplitude).
z'(s)=f(s)−f0+(i omega/2)J(s),
z(s)=J(s)−s f0+(i omega/2)J1(s).
Use Gauss-Legendre independent segment quadrature; no material parameters enter. For omega=0 inversion symmetry F(-X)=F(X) yields z_e=2 z_f, z'_e=0, z'_f=−F(S).
Static exterior displacement:
A[-20D⁴h³/3−8D²h³/3+4L³/3+4L²h−4h³/3]
+B[4D⁵h³/3−8D³h³+4DL²h+16DLh²+20Dh³/3].
At D=2, h=.5,L=5, per unit cross B: (z_f,z_e,z'_e,z'_f)=(69.5,139,0,20). Static direct half-return proper-clock perturbation (held flat support in xy) is z_e/2=z_f; timing can additionally have arbitrary support response, axial readout not. This is a displacement and angle response, not a physical signal amplitude. Static exit direction restored axially, not a proof of restoration of entire position and angle vector. Nonzero frequency gives nonzero exit slope; at D=2 cross Im(z'_e)/omega -> 189.5 (189.499989133 at omega=5e-5). Both waveforms separate by signed-ray parity (A even D, B odd D) for all omega; 12 signed rays D=±sqrt(2..7), rows (z_f,z_e,z'_e,z'_f); raw complex columns orthogonal to relative <1e-14, normalized singular values both 1 across omega=0,.002,.02,.1,.4. Raw column norm mixes length and angle only as a numerical diagnostic, not a physical noise metric.

Proper timing first variation (steered reciprocal ray, source clock). Endpoint term half sum over all six nominal segments n_i·[W(end,t_end)−W(start,t_start)]; turnaround is at −S (nominal), stationary broken path, steering for closure does not change first-order travel time except endpoint motion. For delay on unperturbed null segment dt=ds+F/2 ds. Half-return metric term J_pair/4, J_pair=sum forward integrals f_spatial(s)[e^{-i omega s}+e^{-i omega(2T−s)}]. Clock correction −F(S,0) T/2 e^{-i omega T}sinc(omega T). No xy chart acceleration because transverse Brinkmann metric delta_AB; prior Newtonian xy comparator does not transfer unchanged. At static q, zero support, direct timing equals z_e/2. 

## G2839 — Independent full pp-wave geodesic/reflection/clock control

Exact finite metric geodesic solver in u, piecewise normalizes k^u, reconstructs k=(1+z',p,z'), covector of moving worldtube (−n·V,n,0), contracts exact inverse metric and specular reflection in instantaneous rest worldtube. Source photon launch from orthonormal projected tetrad, inverse xy worldtube coordinate map, moving-surface intersections via root event. Active two-axis return at exterior plane uses root on transverse errors (y,z); actual source proper lapse sqrt(1−F−V²). Six controls: D=(1.5,1.8,−2.2,2,1.8,−1.5), omega=(0,.02,.1,.4,.04,.03), mixed A/B and phases 0,0,pi/2,.7,.4,1; support cases zero, arbitrary xy polynomial, clamped harmonic xy response rotated between polarizations. For ideal constrained xy disk, reused m=2 Galerkin library K,M,F, solve (K−(Omega²+i Gamma Omega)M)c=m F, Omega=omega R sqrt(m), m=100,Gamma=.08,N=7. This imposed sheet model uses transverse body force −m E X (no in-plane metric strain in Brinkmann), neglects out-of-plane mechanics, not generally a free substrate. 
Central derivative eps=1e−5/max(1,selected norm of planar displacement). Independently compare all four axial readouts and half proper-clock delay to analytic transfers, also repeat forward trace without planar support motion. Max component scaled error (denominator max(1,abs predicted derivative))=1.7537360452735127e−6, largely the static theoretically zero exit slope; max relative axial position sensitivity to planar support changed=4.613993387625798e−8; active closure max norm=2.7191347575985197e−15. Unsteered return misses in both transverse directions as printed. Numerical tested finite weak rays, not all amplitudes/frequencies, not instrument resolution.

## G2840 — Four-readout tilt quotient and exact nuisance kernel

Axial position/angle measurements (z_f,z_e,p_e,p_f) at calibrated focal/exterior planes. p denotes z' to first order. In flat nominal geometry arbitrary small launch axial slope eta, independent axial angular kicks j1,j2 at two reflective surfaces (e.g. physical mirror tilts), and common axial displacement b induce
N=[[a+r,r,0,1],[2a+2r,a+2r,a,1],[1,1,1,0],[1,1,0,0]] acting on (eta,j1,j2,b).
Exact rank 3 for a,r>0. First three rows and slope-kick columns invertible determinant a*r: focal position + exterior position + exterior angle alone can be entirely mimicked by flat alignment errors. With focal angle added, unique (up to scaling) left null W=(-1,1,-a,-r).
C = z_e − z_f − a p_e − r p_f.
W N=0 exactly. Common displacement canceled, arbitrary launch and two independent local mirror kicks canceled; with curvature and nuisances both first order their responses add. This is a piecewise propagation curvature comparator, not a special new force; mirrors or controls that introduce more unknown kicks after focal crossing can obstruct. In particular independent focal/exterior readout offsets or angular frame offsets break immunity.

Independent curvature integral derives by integrating acceleration from focal crossing to second mirror with initial slope p_f, and from second mirror to exit with final slope p_e. With alpha(s)=n·grad F+partial_u F/2 along ray, 
C=integral_0^r (r-v) alpha(s_f+v)dv − integral_0^a v alpha(s_f+r+v)dv.
Exactly eliminates unspecified second mirror kick, as well as earlier disturbances captured by focal readings. 
Static coefficient A: (2D⁴h³−3D²L²h+8D²h³+2L³+3L²h−2h³)/3.
Static coefficient B: 2Dh(D⁴h²−6D²Lh−6D²h²+3L²+6Lh+5h²)/3.
D=2,h=.5,L=5 -> A coefficient 48.4166666667, B coefficient 19.5. At omega=.1, D=2 -> A=19.11104458−44.24940047i, B=3.62948193−20.26792399i. Independent acceleration quadrature agrees with readout combination max absolute 8.589309868000576e−14; seeded arbitrary complex nuisance injection cancellation max absolute 6.759498770648678e−14. 
Using 12 signed rays D=±sqrt(2..7), phase-corrected complex fit of A,B. Illustrative independent equal variance length readouts (z_f,z_e,h p_e,h p_f): row variance factor 2+(a/h)²+(r/h)²; explicitly whiten by square root. No physical noise inferred. SVD at omega=0 gives (17.9193662,6.9887877), at .4 gives (16.95884773,11.30105802); static normalized noise gains (0.05580555,0.14308633), .4=(0.05896627,0.08848729). Orthogonal signed-ray parity retained. Unlike G2835 near-resonant planar timing notch, no inverse elastic transfer or high-order polynomial cancellation needed in these axial channels under stated hypotheses. Calibration of readout frames is critical: arbitrary independent exit z offset enters C with coefficient +1, so full general alignment immunity fails. Three-dimensional support/frames, common tilt of measurement axes, elastic bending and motion must be modeled before physical feasibility.

## G2841 — Nonlinear tilt-trace controls

Independent full pp-wave moving-mirror raytrace based on G2839, but each face tilted as x−sgn(y²/(4h)−h)+eps*kappa_j*z=0 in material coordinates. Reflection exact inverse metric on covector (−n·V,n,eps*kappa_j). Launch also has arbitrary small z direction and common z translation (start t=0, u=−z). Planar polynomial perturbation retained. For normal n=(1,−D) at both nominal hits, first-order kicks j1=−2(U·n)κ1/|n|², j2=−2(V·n)κ2/|n|². Six seeded tests (two flat, four vacuum, signed D± and omega 0 to .4, phases varied), eps=1e−6 central difference. Full four-readout predicted derivatives include N times launch, kicks, translation plus curvature column. Max scaled derivative error 2.6170053782535824e−8; C versus independent acceleration integral max scaled error 3.2527751888012104e−9; flat tilt null max absolute residual 2.8919409940295907e−11. Example D=2 static cross with simultaneous seeded independent nuisances recovers 19.50000006342912 vs 19.500000000000004. These tests establish the ideal four-readout nuisance model at first order, not immunity to arbitrary uncontrolled 3D apparatus motion.

## Decision and next gates

New geometric response is a calibrated local axial curvature quotient in a consistent vacuum wave family. It ties the focal crossing to exterior displacement and angle, and survives prescribed in-plane mechanics plus launch and two mirror-angle nuisances. No universal detector claim: independent detector-frame shifts and rotations, out-of-plane elastic response, finite apertures, arbitrary wave direction, causal source fields and measurement noise remain. Next: derive readout frame transport/central shared reference and explicit 3D nuisance rank; test which reciprocal measurements remove local frame offsets and which cannot; then vary wave incidence and compare to straight-path/standard interferometric baselines at matched size/noise. Do not infer new coupling, amplitude, or gravitational-wave sensitivity from normalized coefficients. Continue independent audit.

## Reproduction artifacts
Run with Python, NumPy, SciPy, SymPy, OPENBLAS_NUM_THREADS=1, alongside G2833. G2840 imports G2838; G2839 imports both G2838 and G2833; G2841 imports G2839/G2840. New files (SHA-256):
df50477b832d7748e16c9447e9bc911c9d0bf5ad5cd7812fb96b7af5b9376d45  cone2837_vacuum_ppwave.py
c42d78930a745987de4d0356a07ced8f63cbc8a71430b27614bdb8de26fa4ebe  cone2838_ppwave_axial.py
f8abd5fbcd7e0d22581bea52edece3f26a75653076551bb4ecec380dde7ffd4b  cone2839_ppwave_trace.py
b85126ef6075da043b644cfa670a1d0e3632ef6d902f698954592ba65aa57263  cone2837_vacuum_ppwave_results.txt
ba039a715b977ae18e2937fa083b01aba659d69c254ff403ff3203bf564ae345  cone2838_ppwave_axial_results.txt
67bba9a870f2582696ed0fe09dcf9890dba84f29a9f7cabb1e9e62b761d08bc5  cone2839_ppwave_trace_results.txt
0d52ed1e4049a98eddde86eac2e2d6a511f33e860adadda565a92e5cdac366b2  cone2840_axial_tilt_null.py
a03fe5ee9b098b2ac55744d74038c9e1473dcf435758c19b277b0866f1a4be1d  cone2841_axial_tilt_trace.py
a462ba26921ba54b16181d7c44f8c0ccc06c34f92670d44a90e826a4f1b181bb  cone2840_axial_tilt_null_results.txt
b448052249fbaa8339ed47bce7eab5b793841381316ed92dddf5162cea38666e  cone2841_axial_tilt_trace_results.txt
