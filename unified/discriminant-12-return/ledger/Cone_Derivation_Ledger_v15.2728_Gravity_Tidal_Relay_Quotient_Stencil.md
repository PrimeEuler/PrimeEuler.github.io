# Cone Derivation Ledger v15.2728 — Gravity: tidal ray response, alignment quotient and dimensionless timing stencil (G2816–2820)

2026-12-22. Additive continuation of v15.2727 (G2812–2815), parent d27d7d7bc7fe61dca2a144a5542082f564485c75. Independent Audit pending. No prior certified objects altered. Scope: an explicitly chosen stationary weak-vacuum metric, supported fixed-coordinate confocal mirror relay, ideal calibrated ray-label-resolved source and receiver, common static timing reference. This is a GR comparator and local inverse problem, not a derivation of G, a new gravity theory, or an implemented gravity detector. Prior raw detector uniqueness and source-specific K4 transport questions remain open.

## G2816 — Exact selected-branch first variation in a tidal metric

Set c=1 in the calculation (time in length units). In static isotropic coordinates take
g00=-(1+2 phi), gij=(1-2 phi)delta_ij, g0i=0, with
phi=(A X²+2B XY+C Y²−(A+C)Z²)/2.
A,B,C have units length^-2 when lengths dimensional. The trace-free Hessian is the specified local electric tidal tensor with our sign convention. G2820 verifies the linearized Ricci tensor is zero and R_0i0j=H_ij by direct differentiation of h_mu_nu. Local phi and grad phi vanish at origin; curvature need not. Supported surfaces and detector reference coordinates are fixed, launch directions and positions are held at their nominal coordinates. This is a choice of worldtubes, not Fermi-frame proper-rigid support mechanics. Work in symmetry plane Z=0. Assume weak field throughout every sampled segment. The stationary optical index n=sqrt((1−2phi)/(1+2phi))=1−2phi+O(phi²) follows from the null metric. Specular angle law is Euclidean for static observers because the spatial metric is conformally Euclidean. Reference clock at focus has dτ=dt in the chosen potential normalization; use ideal synchronized static timing referred to its rate, not yet a single-clock return link model.

Use P=(f(D²−1),2fD), Q=−gP/f, r=f(1+D²), R=g(1+D²), v=−P/r, u=(−1,0), J=positive quarter-turn. Fixed planes x=+L and −L, with L>max(|P_x|,|Q_x|). For nominal segment from o in unit direction k, with Euclidean length l, angular perturbation obeys δθ'(s)=−2 Jk·H(o+s k). Linear kick K=c0 l+c1 l²/2 and transverse drift S=c0 l²/2+c1 l³/6, where c0=−2 Jk·H o, c1=−2 Jk·H k. Optical time-length perturbation T=−[o·Ho l+o·Hk l²+k·Hk l³/3]. Geometrical distance first variation is zero for fixed faces and fixed X planes: (u−v)·(p−q)=0 because p,q tangent to the respective nominal faces and reflection is stationary.

First input kick/drift k1,s1, first mirror displacement p_y=−s1, reflected angular perturbation omega=−p_y/r−k1. At origin perpendicular-to-v screen, miss m=p_y+r omega+sF (sF integrated P→focus). At second mirror q_y=p_y+(r+R)omega+s2, angle after mirror b=q_y/R−omega−k2. With final segment kick k3, drift s3: beta=b+k3, δy=q_y−l3 b−s3, extrapolated I=δy+L beta. The equivalent exterior intercept is an algebraic combination of angle and actual position at x=−L, not a claim the exterior gravitationally deflected ray remains straight. Clock response δell=cδt=t1+t2+t3. Reproducer produces all four derivative rows of tidal matrix K for any admissible f,g,D,L; equal-scale closed formulas verified and parity exact. For equal f=g=h, m=(r/2)beta, I=2hD² beta for curvature alone. This redundancy does not hold for unrestricted mirror perturbations. At selected unity limit, pure A gives zero focal/angle response but nonzero timing response. Edge/cusp remains a selected-face limiting calculation, not a physical aperture claim.

For equal h put p=h(D²−1), y=2hD. Timing row explicitly
T_A=−2L³/3−4h p²/3;
T_B=−2y[L²−p²+2r p/3];
T_C=−2y²[L−p+r/3].
The linear response is A T_A+B T_B+C T_C. Derive directly by integrating along the two horizontal portions and central straight chord. Odd/even parity: timing A,C even and B odd; focal/angle/intercept A,C odd and B even. The transverse reflection flips the sign of oriented normal readouts.

## G2817 — Timing quotient closes all three tidal components against rigid alignments

Use G2812's eight mirror variables and two common source line changes (offset, angle) plus constant clock offset (also covers common first-order clock gain on constant nominal time). In flat comparator the timing nuisance has basis {1,D,1/(1+D²),D/(1+D²)}; all other nuisance columns vanish or are combinations of these. Given full timing displacement t(D)=c delta τ (length units), set q=D² and
E(q)=(1+q)[t(D)+t(−D)]/2,
O(q)=(1+q)[t(D)−t(−D)]/(2D).
Every flat nuisance is a polynomial of degree at most one in q in E or O; equal-scale tidal contribution has degree at most three. Let e_j,o_j be coefficients of q^j.
e2=4h³A/3−(8h²L+16h³/3)C,
e3=−4h³ A/3+16h³ C/3,
o2=−20h³ B/3,
o3=4h³ B/3.
Hence
C=−(e2+e3)/(8h²L),
A=4C−3e3/(4h³),
B=3o3/(4h³),
o2=−5o3 (internal model check).
No G inserted. Four unequal positive q values (eight signed rays) determine these coefficients by interpolation. The two-by-two even determinant is −32h^5 L/3, nonzero. Tested simultaneous rational injection (A,B,C)=(1/7,−2/11,3/13) and all 11 nuisance coefficients at symbolic linear-response level: recovered exactly. These values are not valid finite physical weak-field magnitudes and are only linear-algebra test coefficients. Exact sampled quotient ranks (=rank([N K])−rank(N)) tabulated over multiple readouts and heights for f,g=(1/2,1/2),(1/4,1/4),(1/2,1/4), L=5. Timing rank increment three at four signed magnitudes in all three cases before admitting uniform acceleration. In particular, focal-only increment three at three magnitudes before gradient nuisance. Clock biases independent for each ray are NOT removed by this construction.

## G2818 — Focal detector inversion and exact equivalence-principle obstruction

For equal h, define signed miss m(D) and
F_o(q)=(1+q)[m(D)−m(−D)]/(4D),
F_e(q)=[m(D)+m(−D)]/[2h(1+q)].
With 10 flat nuisance variables, F_o=a+(1+q)²[U(q−1)+V], U=2h³(4C−A)/3, V=−2h²LC.
F_e=theta−alpha−b(q−1)/(h(1+q)²)+B[5h²q²−18h²q−3L²+5h²]/3.
At q=2 and q=5, (q−1)/(q+1)²=1/9: same transverse-translation nuisance factor; F_e(5)−F_e(2)=17h² B. For q=2,3,5 let d32=F_o(3)−F_o(2), d52=F_o(5)−F_o(2). Then U=(7d52−27d32)/324, V=(135d32−23d52)/324. Recover C=−V/(2h²L), A=4C−3U/(2h³). Signed magnitudes sqrt(2),sqrt(3),sqrt(5) suffice in the restricted model. D=sqrt(n) is the reciprocal branch of the earlier 1/sqrt(n) overlay, used here to remain beyond the unity cusp.

Critical negative: add static linear potential Ux X+Uy Y, which has zero first-order curvature but changes supported-observer acceleration and photon paths. Compute its full response G separately. Exact identity in equal-scale focal channel: 4K_m,A+K_m,C=2 L G_m,Ux for *all* D. Thus an arbitrary unknown axial uniform field is exactly degenerate with tidal component direction (A,B,C)=(4,0,1) in the focal-only readout. No number of heights can distinguish these without acceleration reference or more channels. Parity-symmetric equal-scale path under spatial inversion cancels both linear potential contributions to time (integral of r(s) ds=0); constant potential/central clock normalization adds only a common nominal-time offset. This makes timing inversion robust to these extra nuisance parameters.

For q=(3/2)^2,4,(5/2)^2,9, after adding both gradient directions to nuisance, exact curvature quotient ranks:
channel | equal half-grid | equal quarter-grid | mixed half-quarter
focal | 2 | 2 | 2
outgoing angle+position | 3 | 3 | 3
timing | 3 | 3 | 2
all external | 3 | 3 | 3
all including focus | 3 | 3 | 3
Equal-scale timing advantage is conditional on symmetric planes/paths. Mixed-scale timing-alone loses one curvature direction under unknown gradient; other channels restore it within this finite nuisance class. No arbitrary surface deformation, independent launch errors by ray, or detector-frame curvature response has been eliminated.

## G2819 — Independent nonlinear null ray control

Integrate stationary optical rays with exact chosen finite index n=sqrt((1−2phi)/(1+2phi)), direction dθ/ds=−2 Jk·grad phi/(1−4phi²), and dt/ds=n, using scipy solve_ivp dense output and root solves near selected specular impact and focal-screen events. No symbolic polynomial trajectory used in nonlinear forward integrator. Fixed coordinate mirrors and planes, local specular law. The finite completion of linearized metric need not be vacuum beyond first order; it is used only to check derivative. 96 seeded normalized 5-parameter (three tidal components and two potential gradients) central-difference controls over f,g=1/4,1/2 and D=±1.2,±1.8,±2.5, L=5. Maximum baseline discrepancy 3.553e-15; maximum derivative discrepancy 6.261015052189123e-6 at epsilon=2e-6, 1.5643275688148606e-6 at epsilon=1e-6; both within 2e-5 tolerance. Approximate quadratic convergence of centered derivative. All branches selected near nominal hits, no blocking/aperture model.

## G2820 — Dimensionless finite timing stencil

Use q=2,3,4,5, i.e. D=±sqrt(2),±sqrt(3),±2,±sqrt(5). For four values of E or O define vectors w3=(-1,3,-3,1)/6, w2=(2,-11/2,5,-3/2). These annihilate constants and linear terms and extract q³ and q² coefficients, respectively, for cubics. Let e_j=w_j·E, o_j=w_j·O. Physical dimensionless curvature estimators:
h²C=−(e2+e3)/(8L),
h²A=4h²C−3e3/(4h),
h²B=3o3/(4h).
Check using exact symbolic sample matrices that map to h² identity on (A,B,C), annihilate all ten alignment/beam columns and common clock offset. Uniform-gradient cancellation follows G2818 inversion symmetry. This is a dimensionless local GR curvature readout (not a dimensionless gravitational coupling constant). The q labels are reciprocal branches of Cone AM–GM ladder; no identified physical mass or frequency ladder derived from them. We have not established that the finite geometric estimator is novel relative to existing optical gradiometers.

## Audit status and next gate

Exact conditional identities, algebraic rank and nullspace checks; independent computational derivative trace passed, independent human/other-lane Audit pending. Significant limitation: coordinate-fixed mirrors imply specified supported worldtubes; proper rigid hardware may change shape/position differently under metric, so a material support model or invariant worldtube/clock-transport construction is necessary. Tidal signal can be imitated by unconstrained surface errors. Ray-specific timing synchronization, finite aperture, diffraction, polarization, photon statistics, thermal noise, stability, calibration and sensitivity are unmodeled. No derivation of a physical source strength, G, K4 coupling or curvature transfer from Cone carriers; no empirical claim. Next gate: invariant photon–mirror–clock realization (closed timing paths or explicit synchronization, transform the worldtubes to a local proper detector frame), compute support deformation response and quotient, compare equal-scale symmetric time stencil to proper reference and test frequency-dependent curvature. Preserve original raw estimator and prior transport questions as separate open problems.

## Reproducers and logs

Python, SymPy, NumPy, SciPy. Run cone2816_tidal_relay.py, cone2817_tidal_quotient.py, cone2818_focal_tidal.py, cone2819_tidal_nonlinear.py, cone2820_tidal_stencil.py from research-notes beside G2812. G2819 imports G2818 (thus log includes G2818 checks). SHA-256:
fbbfb144003a21e89761b1b13b18450915671a915651fdf087c559018ec39e52  cone2816_tidal_relay.py
44bd307d832c82308ebdba39c4692dfc5337696456b763ae93971aaaa790bbfe  cone2816_tidal_relay_results.txt
e0a46d720862038367f7237170cc50db67ead2d7c0594cb3343cf5760e894682  cone2817_tidal_quotient.py
d8f733b5031feb525237e6fa1fab27d9993785a609eed1d4ce518ecc122adec7  cone2817_tidal_quotient_results.txt
0a6b97f4b1a1c2debdb983861d85e8fa1a1e6d4b724b88264f4d9b70ed24e6ba  cone2818_focal_tidal.py
e54f83523819cecf73172bea15789bbb0c6b76f383f81d7e6140f46afdff79a5  cone2818_focal_tidal_results.txt
96fa01bde3c33dd39b89c3d79ad573e8fa8884f6907539ba34c67b723ad2b0b1  cone2819_tidal_nonlinear.py
e66a4cc2ee6e3f6d53ac2b84e08147bd4fb3729081972d927371e12ea7dd7d0d  cone2819_tidal_nonlinear_results.txt
a3a0100218da7f6a896c62aadf5d4bbdacf0d9ac78e1ab0b7c4d960db15d09db  cone2820_tidal_stencil.py
c7004f55c2f8d902a217c90e9bbc8d7f63c20945800876eb82923b2b4f4d913a  cone2820_tidal_stencil_results.txt
