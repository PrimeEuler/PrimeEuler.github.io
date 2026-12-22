# Cone Derivation Ledger v15.2727 — Gravity: confocal mirror response and observability (G2812–2815)

Date: 2026-12-22. Additive continuation of v15.2726 (G2808–2811). Independent Audit pending. This is a 2D selected-branch *geometric-optics comparator*, not a derivation of gravitational dynamics, a physical sensitivity forecast, or an identification of an optical focal length with a gravitational coupling. The raw unaveraged detector-root uniqueness issue in the previous lane remains open. No earlier certified objects are modified.

## G2812 — Exact first variation

Use X axial, Y transverse, focal lengths f,g positive and signed D. Nominal first point P=(f(D²−1),2fD), second Q=−gP/f, common nominal focus F=0. Incident/outgoing direction u=(−1,0), intermediate direction v=(−chi,−eta), where chi=(D²−1)/(D²+1), eta=2D/(D²+1). Define r=f(1+D²), R=g(1+D²). The mirrors have independent focus-pivot rigid shifts (a,b,theta), (A,B,Theta) and focal-scale changes df,dg. Incident line perturbation is intercept z at x=0 and angle alpha (rotation of u). Reference coordinates and detector stay fixed unless specified.

The linearized intersection offsets p,q are found by the implicit parabola equations plus the line constraints, with normal-angle changes psi1,psi2; reflection gives intermediate angular perturbation omega=2psi1−alpha and output angle beta=2psi2−omega. The signed focal-screen miss is the intersection shift projected on Jv, with J the positive quarter-turn (screen perpendicular to the nominal intermediate ray through F):
 
- m = Jv·p + r omega = eta a − chi b + r(theta−alpha).
- beta = Theta + (m−eta A+chi B)/R.
- I = q_y − Q_x beta, extrapolated output intercept at x=0; actual downstream fixed-plane shift at x=X is I+X beta.
- delta ell = (u−v)·(p−q) = 2(df+dg)+2D(f theta+g Theta)−2[(a−A)−D(b−B)]/(1+D²). It is the path-length variation between fixed upstream/downstream axial planes, with timing variation delta ell/c in flat vacuum.

The full matrix M=d(m,beta,I,delta ell)/d(a,b,theta,df,A,B,Theta,dg,z,alpha) is generated symbolically and reflection derivatives checked directly using vector reflection. Scale changes of a confocal face at fixed focus do not move its nominal focal point; an input tilt and first mirror tilt enter m only as a relative angle. At D=±1, chi=0, eta=±1: m=±a+2f(theta−alpha). Pair difference isolates a; pair sum isolates relative tilt. |eta| peaks at unity, so axial coupling is maximal in signed perpendicular distance, not necessarily signal-to-noise. D=±1 is a cusp in the truncated four-face picture: differential formulas there are one-face limiting formulas. Numerics use |D|>1. A single actual physical focal detector need not simultaneously resolve the ray-specific screen directions or ray labels.

## G2813 — Identifiability and exact blind translation

Calibrated input (z=alpha=0): eight mirror variables. At D=±3/2,±2, ranks of m, beta, (beta,I), (beta,I,delta ell), and all four channels are 3,3,6,7,8. External angle+position has common axial shift and a common focal-scale shift as null directions in the equal-scale case; adding total delay leaves only common axial shift. Translating both mirrors along X by epsilon leaves exterior position, direction, and plane-to-plane optical path *exactly* unchanged for admissible selected rays, while focal miss changes by eta epsilon; at unity ±epsilon. Translation of the detector and incident reference with optics is a separate co-motion control, not inertial absolute-motion detection. Opposed tilts of equal f=g=1/2 mirrors at D=2 give (m,beta,I,delta ell)=(5/2,0,13,0)epsilon: angle and timing are blind, position and focus are not. At one signed magnitude alone, external-all rank is 6. With unknown common input offset and angle, using four signed heights all four channels give rank 10. Rank is local noiseless identifiability, not a precision or noise bound.

## G2814 — Independently evaluated nonlinear ray trace

Trace perturbed parabolas by quadratic intersections and exact vector specular reflection, selecting the positive branch near the nominal intersection; fixed exterior planes and local focal screen. Centered finite differences at epsilon=10^-6 compared with G2812 in 120 deterministic seeded directional tests over f,g in {1/4,1/2}, D in {±1.05,±1.5,±2}. Maximum baseline discrepancy 1.11e-15; maximum derivative discrepancy 3.4610083687880433e-9, below 2e-8 threshold. Common axial finite shift 0.003 at four D reproduces signed miss eta*0.003 and cancels all exterior channels to floating-point precision. This is not an aperture, diffraction or finite sensor model.

## G2815 — Signed-ray determinant and inverse-scale four-reflection cascade

Let A(D)=M(D)[:,0:8]. The exact parity-reduced determinant in the agreed row order (m,beta,I,delta ell at D then −D) is

det([A(D); A(−D)]) = −4096 D^10 (f+g)^2/[f g (1+D²)^6].

Nonzero for f,g>0, D≠0: two signed heights with calibrated beam and all four channels suffice for local rank eight. The physical face/branch qualification still applies. 

For the four-reflection relay, the second pair has swapped focal lengths (g,f), nominal coordinate −D, center at global x=−L. Take L=10 for sampled cases, in the same normalized coordinate units. Compose second incoming perturbations (I1−L beta1,beta1) with its independent eight mirror parameters. Output channels (m1,m2,beta2,I2,delta ell1+delta ell2). As exact symbolic functions of D, independent common axial shifts of either pair are invisible to all external channels but visible as +eta and −eta in their respective focal channels.

For (f,g)=(1/2,1/2),(1/2,1/4),(1/4,1/4), sample ±3/2,±2,±3,±5/2. Exact ranks: external angle+position+delay=9/16; including both real-time idealized focal misses=14/16; adding independently measured intermediate relay intercept and intermediate delay=16/16. Six signed heights already attain ranks 9 and 14. The seven- and two-dimensional sampled nullspaces were substituted into the symbolic matrices and vanish identically in D at the three scale choices and L=10, so sampling more heights alone cannot close those nullspaces. At equal scales the remaining two null vectors for rank 14 are opposite focal-scale changes between first faces of the two pairs and between second faces; mixed-scale vectors also involve a tilt, printed in the log. No claim of general L or f,g for these cascade ranks beyond the tested cases. G2815 is a linear composition; only the single relay has been independently nonlinear-traced here.

## Status and next gate

Identity/derived: signed-ray determinant, two-mirror focal/angle/path response, external axial null mode, inverse pair composition, exact rank/nullspace at stated sample geometry. Numerical verification: independent selected-branch G2814 trace. Negative: one focal channel is insufficient for all perturbations; even both focal channels do not alone close the four-face inverse relay; exact co-motion is not observable relative to a co-moving reference. A focal detector is modeled as an ideal ray-label-resolved nonintrusive readout; an absorbing detector would disturb the relay and an actual sampling arrangement must be established. No curvature-to-ray coupling, optical field amplitude or phase noise, diffraction, polarization, 3D mirror degrees of freedom, or gravity scale predicted. 

Next: pull a weak tidal metric perturbation into a *relative* photon–mirror–clock measurement for this selected relay. Compare with the exact flat-space alignment nulls and determine whether a curvature-induced signal survives after removing rigid instrument/beam modes. Keep the earlier raw detector uniqueness problem open until proven. No inference of gravity from an optical invisibility identity alone.

## Reproducers

Run from research-notes with Python, SymPy and NumPy: python cone2812_mirror_response.py; python cone2813_mirror_identifiability.py; python cone2814_mirror_nonlinear_control.py; python cone2815_mirror_cascade.py. Logs are paired. SHA-256:
0fa4380ea69524a3129b70b658321e9a1f4d186628858684552ffdcb3479306c  cone2812_mirror_response.py
ded7486ecb54bae7c9e8b03e65e8f8d90d3871759599fbb3241db69339ef1e99  cone2812_mirror_response_results.txt
871065fb939be167e18907439d2390a889b89815a92db6d70d80f7949ba81060  cone2813_mirror_identifiability.py
940badb33c2d3368d20219466aac97209814d52770ff7d9b3e308155c7997a22  cone2813_mirror_identifiability_results.txt
1f4da83103bd0ed420d28d0fc0fd19359ba751e8604c3720938ea861a64fbabd  cone2814_mirror_nonlinear_control.py
e6dc1efee8ee0605297bbb20738a6863cab4895c8d5880f2570b587a678fbc77  cone2814_mirror_nonlinear_control_results.txt
374ba3b6f42ceb1de31b35b774de402c717ac1d7f9d3ea96c307976c1a312d8f  cone2815_mirror_cascade.py
d624ccda2dd52b917df100f8085802bb6ea1dbbf69aacee8f0ca8069a8d0b3e7  cone2815_mirror_cascade_results.txt
