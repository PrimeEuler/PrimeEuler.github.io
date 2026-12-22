# Cone Derivation Ledger v15.2730 — Gravity: proper radial supports, reciprocal clock and support obstruction (G2821–2825)

2026-12-22. Additive continuation after Round 813, v15.2729 (c3eeeda884fa20e951c5aba59a6a52bc580adfdb). Round 813 independently re-executed all thirteen G2808–2820 scripts and verified all 26 files, identities and quoted results; no mathematical/provenance errors found. New gates below await independent audit. Preserve all prior certified objects.

Scope: explicit stationary, weak, local GR comparator; no new source law, G derivation, material realization, apparatus sensitivity, K4 coupling or novelty claim. Earlier raw-detector uniqueness and source-characteristic transport issues still open. All geometry is selected specular faces and ideal optical timing; no finite aperture, blocking, wave diffraction or polarization.

## G2821 — Spatial proper radial support convention and gauge-consistent endpoint response

Use the G2816 static weak metric with dimensionless potential phi = (X·H X)/2 + F·X in isotropic coordinates, trace-free H with Hxx=A, Hxy=B, Hyy=C, Hzz=−A−C. Work in symmetry plane with F=(U,V,0), c=1. Lengths dimensional if desired; A,B,C length^-2, U,V length^-1. The central observer may be uniformly accelerated. Spatial normal coordinates X of the static observer's orthogonal spatial metric are defined by geodesic proper radial length and initial orthonormal direction at origin. At first perturbative order, original isotropic coordinate x=X+xi(X), where
xi = X(F·X)−|X|²F/2 + [2X(X·H X)−|X|²HX]/6.
Derive by integrating the spatial Christoffel geodesic equation along sX. Verify directly the linearized equation, metric transformation h'_ij = −2phi δij + ∂i xi_j + ∂j xi_i, Gauss lemma h'X=0, and zero spatial curvature perturbation from uniform gradient in this chart. Time coordinate unchanged and is proper at origin in chosen potential normalization. In plane,
dℓ²=dX²+dY²−(A+C)(Y dX−X dY)²/3.
This is the spatial normal chart of the static slicing (also the local proper reference construction here); not an assertion that all pairwise hardware distances can be fixed in curved space. Support prescription fixes radial proper distances and directions of each face/target point, not a freely falling array or ordinary proper-rigid elastic solid. It is an explicit stationary worldtube comparator.

Equal focal lengths f=g=h, D signed, p=h(D²−1), y=2hD, r=h(1+D²), P=(p,y), Q=−P, launch S=(L,y), receiver nominal E=−S. L>|p|, |D|>1 selected faces. Flat ray directions u=(−1,0), v=−P/r, u; nominal one-way length T0=2L+4h. For support surfaces specified in spatial normal coordinates, their coordinates in original isotropic chart move by xi. Time variation by direct integration is
T_N = ∫[-phi + k·h'k/2] ds
    = T_iso/2 − (A+C)y²(L−p)/3,
where T_iso is G2816 fixed-isotropic-coordinate tidal variation. Uniform gradient integral cancels by inversion. Along the middle P→−P radial segment the spatial curvature term vanishes; it is nonzero on horizontal segments. A coordinate transform of same physical worldtubes gives independently
T_N = T_iso + u·[xi(E)−xi(S)] + (u−v)·[xi(P)−xi(Q)].
Verified equality symbolically as well as exact direct metric integral. Tangential changes in the impact points do not contribute by Fermat stationarity. Note the two supported worldtube conventions are physically different, not just gauge-related descriptions of the same fixed coordinate mirrors.

Single launch clock: ideal stationary local retroreflection at actual hit on downstream supported plane, direction reversed exactly, retrace null path/specular reflections by static reciprocity. Clock at S records emission/return on same worldline. Ideal zero-delay reversal, no distant-clock synchronization. For half measured proper roundtrip excess in length units,
T_P = c delta τ_round/2 = T_N + T0 phi(S)
at first order (δ times zero-field baseline subtracted). The lapse sqrt(1+2phi(S)) converts static time to proper clock, and no time-dependent source/clock motion considered. The uniform-gradient contribution is T0(U L+V y). Flat alignment delay still G2812, since mixed curvature×alignment terms are second order. Clock can be moved between ray heights in a stationary field or an equivalently common-calibrated clock used; separate unknown rates at each height not canceled. Central clock defines geometry; actual relay clock sits at launch, not origin. No model of retroreflector finite geometry/latency.

## G2822 — Proper-clock finite stencil and calibration change

Same q=D², E(q)=(1+q)[T_P(D)+T_P(−D)]/2, O(q)=(1+q)[T_P(D)−T_P(−D)]/(2D). Use q=2,3,4,5, eight signed launch rays, q² and q³ coefficients e2,e3,o2,o3 using G2820 stencil. All ten flat mirror/input variations, common clock bias and both uniform-gradient terms are annihilated. A common rate error acts on constant nominal T0 and is also canceled to first order. For normal-supported proper half-trip,
e2 = 2h²(h−2L) A/3 + 4h²(4h−L) C/3,
e3 = 2h³ A/3 + 4h³ C,
o2 = −10h³ B/3, o3 = 2h³ B/3.
Even determinant −8h^5(5L+h)/9, nonzero at all h,L>0 (physical path also requires sufficient L). For comparison, normal-coordinate time without proper clock factor even determinant 8h^5(5h−2L)/9 (zero at L=2.5h, outside the q=2..5 admissible L>4h set). Original isotropic fixed-coordinate determinant −32h^5 L/3.

Dimensionless proper-clock inverse:
h²A = −9 e2/[2(5L+h)] + 3(4h−L)e3/[2h(5L+h)];
h²B = 3 o3/(2h);
h²C = 3 e2/[4(5L+h)] + 3(2L−h)e3/[4h(5L+h)].
Internal model identity o2=−5o3 persists. Exact injection/recovery for h=1/2,L=5, (A,B,C)=(1/7,−2/11,3/13) with ten simultaneous alignments, two gradients and clock bias gives (1/28,−1/22,3/52)=h²(A,B,C), exact rational test coefficients only, not weak-field finite strengths. Applying old G2820 estimator naively to new proper data is incorrect: at h=1/2,L=5 its cross-talk matrix on true dimensionless (A,B,C) is [[1/10,0,−14/5],[0,1/2,0],[3/20,0,1/20]]. Calibration is support and clock protocol dependent. No G inserted.

## G2823 — Nonlinear reciprocal ray verification with transformed faces

Independent finite numerical forward trace in original isotropic metric (finite scalar index merely derivative control, not exact finite vacuum), mapping normal support faces by x=X+xi(X). Use inverse fixed-point coordinate map, transformed surface normals J_map^{-T} n, exact local specular reflection, solve_ivp arclength direction and optical time, selected roots near nominal intercept. Launch direction mapped by J_map. Output event at X=−L; independently reverse and integrate all three legs again to X=+L. Proper clock factor at actual launch. This tests both endpoints and normal-coordinate support transform rather than reusing symbolic flight integral. 48 deterministic normalized five-parameter directional controls over h=1/4,1/2, D=±1.2,±1.8,±2.5, L=5. Max baseline 3.552713678800501e-15. Max centered derivative error 4.622464189196762e-8 (epsilon=1e-6) and 1.1569968094704564e-8 (epsilon=5e-7); approximately factor four. Max independently reversed return endpoint error 1.700961677820668e-14 and forward/return coordinate time difference 1.0658141036401503e-14. Normalized units; not physical sensitivity. Finite-coordinate map approximates exact normal chart to first order, consistent with derivative test purpose.

## G2824 — Exact cubic support-deformation obstruction (negative)

Specified radial geometry holds only if the supports enforce it. Add independent small cubic face-shift modes at first mirror δP=(a1 p³+a2 p y²+a3 p² y, a4 p³) and opposite shift δQ=−δP at second, launch/receiver fixed. These are allowed smooth shape perturbations, not derived elastic modes. Flat first variation applies separately from curvature: δT=2(u−v)·δP. In high coefficient coordinates (e2,e3,o2,o3),
K_sag = h³ [[12,−16,0,0],[−4,0,0,0],[0,0,−8,−12],[0,0,0,4]]
has det=2048h^12, exact rank four. All three proper-clock curvature columns can be reproduced by sag, including the redundant o2=−5o3 identity. Reproducer gives exact coefficients and proves the remaining mismatch at every D is a linear combination of {1,D,1/(1+D²),D/(1+D²)}, already flat alignment nuisance. Thus *timing-only* curvature quotient rank is zero when these independent shape modes are admitted, globally in D at first order; adding more signed heights cannot fix this ambiguity. No claim ordinary physical material generates those cubic modes, only that without support constraints/calibration timing is insufficient. Other channels not tested against sag here.

## G2825 — Independent central focus radar reference (conditional closure)

Central proper clock launches a separate ideal radial roundtrip to a target at fixed known spatial radial coordinate W=(x,y,0) and its antipode. No mirror relay in these calibration paths; endpoints held at known proper radial distances rho=|W|. Adjustable launch aiming to selected target; ideal local reversal, zero latency. At first order along radial path h'kk=0 by Gauss lemma, flat endpoint Fermat stationarity, so half roundtrip proper excess at center is
R(W)=−rho[(W·H W)/6+(F·W)/2].
Antipodal averaging and normalization by known rho, with common fractional clock gain kappa, gives
Z(x,y)= [R(W)+R(−W)]/(2rho)+kappa
      = kappa−(A x²+2Bxy+C y²)/6.
For two axial magnitudes x1≠x2>0 and transverse magnitudes y1≠y2>0, separate even Z_e(x,y) and odd Z_o(x,y) in y.
A=−6[Z_e(x2,y1)−Z_e(x1,y1)]/(x2²−x1²);
C=−6[Z_e(x1,y2)−Z_e(x1,y1)]/(y2²−y1²);
B=−3 Z_o(x1,y1)/(x1 y1).
All uniform gradients and common gain cancel. Exact combined linear quotient of sagged relay + four independent antipodal radar samples (x,y)=(1,2),(1,−2),(1,3),(2,2) has rank increment 3 after four cubic sag modes and common radar clock gain. This restores curvature identifiability through independent calibrated geometry, not uniquely through mirror relay. The calibration is a standard radar vs spacelike proper-distance GR comparator. If each target has independent unknown radial displacement, normalized radar offsets span its observation space and joint curvature increment again zero. No absolute rigidity inferred from radar. Path reachability/optical steering, absolute latency, support target errors, independent clock drifts unmodeled. Use an independent reference geometry or specified constitutive law before assigning a measured signal to gravity.

## Status / next gate

Exact normal-coordinate and worldtube consistency, proper-clock inversion, numerical reciprocal closure, negative all-height timing obstruction, conditional independent radial metrology closure. New Audit pending. Next: choose and solve a concrete elastic/support model (e.g. radial struts with specified stiffness, tidal body-force load and calibrated displacements, or full 2D elastic boundary-value problem); derive its allowable perturbation subspace, add focal and exterior angular/position observables to the sag quotient, test frequency dependence and clock/shape calibration error. Do not promote a prescribed support convention to physical material response. Earlier K4 source/held-comoving raw uniqueness remain separate.

## Reproducers
Run Python/SymPy/NumPy/SciPy from research-notes beside G2812, G2816. Scripts import earlier gates so logs repeat prior checks by design. SHA-256:
8a2d6a85fbbd7338fba66684f1e8663265d8a269e20702d43a6398de6f59744b  cone2821_proper_radial_support.py
5a0f8f2b1aea69deec92bb7926b7f02f61e6850c5608a893829b3782904a9239  cone2821_proper_radial_support_results.txt
362c257df60c84cb719d2c9d9a7fd824f06149d134dcd719463c4e2970d25a09  cone2822_proper_clock_stencil.py
d60e1754d2f5f2254b898202ec56521051af6607205b1d67f4d303ad01219d0f  cone2822_proper_clock_stencil_results.txt
f002cb86c80cbf245742a8be5b5e9489061c765360b9488638ff8bf99ce16cc6  cone2823_roundtrip_trace.py
aba5b3124833d4fd97b21f5a4dcad14e3701cf162d2aa63a15a7a66d5ef1578f  cone2823_roundtrip_trace_results.txt
3fdeb1f95c1dd1e22c131af62c56f346a7c611c3a864c294205bc629042f4b40  cone2824_support_deformation.py
ef0dc1d3a8c6dcabf6e548deb635b85b4ae6072c1c62773f97c8e6be69cd3f92  cone2824_support_deformation_results.txt
1a348ee2c2daf153105c251a559b047624fc762e08869d74413502da612fd4b6  cone2825_central_radar_reference.py
038518b908641086546d1e19a123119572e2849a7c87292ee93a954ac14bcf56  cone2825_central_radar_reference_results.txt
