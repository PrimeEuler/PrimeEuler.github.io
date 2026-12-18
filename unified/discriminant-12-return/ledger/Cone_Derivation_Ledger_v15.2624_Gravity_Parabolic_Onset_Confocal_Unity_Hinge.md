# Gravity v15.2624 — Parabolic onset, confocal unity hinge, and no-fit crossing tests (2746–2751)

Parent v15.2623, bb8400d1c4112669eabef36913d63188a4f586ce, G2737–2745. User noticed acceleration/reaction parabolas follow inverse-square-root thresholds through unity; requested testing. Live HEAD at entry same; Round 803 remains latest confirmed audit, G2737–2745 pending. Additive only; frozen K4 equations, all previous certificates preserved. One explicitly labeled remote-data control (G2748) is not a change to the baseline experiment or any prior claim. Main: exact apex derivative C_s(0)=-C(0) for D=s²C(s), C(0) in [235.079945958,235.113808456]; exact conditional half-to-quarter confocal hinge map; TWO no-fit constant-curvature hypotheses rejected by directed continuum tests; first 1/3 crossing bracket improved to (1.037,1.0391). Unity existence established earlier, uniqueness still open.

## 2746 [D/N] Exact apex derivative and tightened curvature coefficient

Notation s=log t, W physical screened Weyl center tensor, P physical center STF total stress, D=||P||/(2||W||), Q=P/s² analytic, C=||Q||/(2||W||). G2722 exact Q0=(81/16)(1,1,-2) since V starts degree4 and b(s) odd with b'(0)=-3/4; Q_s(0)=-4Q0 from explicit t^-4 factor (scaled V starts degree2, b/s even). W_loc and its derivative vanish at apex by same local Taylor structure. Full actual-reference dynamic correction and its first derivative vanish at s=0 (G2728,2739 exact initial equality and differentiated kernel including delta r(0)=0, uniform absolute weighted summability); no need for higher all-band derivatives.

Derive W_ref,s(0) exactly, before summation. For q !=0 let L=|q|², H=STF(qq^T), n=q/sqrt L, S0 STF initial stress, r0 initial density, and use G2713 T_U, G_J. Initial conditions U=U_s=J=0, r_s=0, U_ss=-18S0, J_s=3S0 q+r0 q.
From G2724 physical derivative at s=0:
W_ref,s=(3/2)[-12H r0/(1+L)-18 T_U S0+G_J(3S0 q+r0 q)].
Scalar and vector projectors give G_J(3S0 q)=18 T_U S0: scalar Ssc=(3/2)(n^T S0 n) STF(nn^T), vector Sv=STF(n (S0 n)_perp^T+(S0 n)_perp n^T), and G_J(3S0 q) scalar=9L(n^T S0 n)STF(nn^T)/(1+L), vector=18L Sv/(4+3L). G_J(r0 q)=3H r0/(1+L). Hence
W_ref,s(0)=(3/2) sum[-9H r0/(1+L)] = -3 W(0),
since W0=(9/2) sum H r0/(1+L); q=0 contribution zero. Uniform C¹ convergence by G2729/G2739 permits summation, no assumption of C². Thus exact C_s(0)/C0=-4-(-3)=-1, and
D=C0 s²(1-s+o(s)).
This rules out exact D=C0 s² analytically. If u=1-exp(-s)=1-1/t, then u²=s²(1-s+O(s²)) gives D=C0 u²+o(u³). Coordinate u is a candidate removing the cubic term, NOT uniquely determined, and NOT an exact law.

Simplified apex-only directed reference evaluates W0=(9/2) sum H r0/(1+L), using same G2716 interval initial coefficients, octant multiplicities and G2738 tail at s=0 (3/2)*(3/2)*(A+B) outside cube), actual dynamic tail exactly zero. Direct J32 finite-reference and derivative controls agree with W0, -3W0; maximum residual enclosure 6.13e-12. Local exact rational coefficient checks. 
|J|reference tail upper|C0 interval outward|
|---:|---:|---:|
|64|.000030533770|[234.814666937,235.358989147]|
|96|.000006010163|[235.043887287,235.151041374]|
|128|.000001899039|[235.079945958,235.113808456]|
Old C0 [232.14,238.11] G2726. Exact source-based coefficient, no fit to crossing times.

## 2747 [D/N] Predict levels before comparison; both pure parabolas fail

No-fit approximate models D_s=C0 s² and D_u=C0(1-1/t)², same coefficient computed solely at apex. For target 1/sqrt(n), z=n^-1/4/sqrt(C0), predict respectively t=exp(z), t=1/(1-z). Directed predictions using J128 C0 interval:
|n|log-time model t (approx midpoint)|reciprocal-time model t (approx midpoint)|old actual bracket|
|---:|---:|---:|---|
|9|1.0383723|1.0391278|(1.037,1.040)|
|4|1.0471970|1.0483467|(1.045,1.050)|
|3|1.0508044|1.0521398|(1.048,1.055)|
|2|1.0563745|1.0580250|(1.054,1.060)|
|1|1.0673931|1.0697697|(1.064,1.085)|
All full model prediction intervals lie inside earlier wide actual brackets; that consistency is not a discriminating test. Evaluate independent actual directed continuum points using J96, shell J256, same G2738 analytic tails:
|t|actual D interval outward|D_s model interval outward|D_u model interval outward|
|---:|---|---|---|
|1.005|[.005817356,.005829808]|[.005847747,.005848591]|[.005818666,.005819505]|
|1.01|[.023072399,.023162891]|[.023275050,.023278403]|[.023044794,.023048114]|
|1.02|[.091036943,.091905793]|[.092185201,.092198481]|[.090380602,.090393622]|
|1.03|[.202033499,.206770185]|[.205394706,.205424293]|[.199426855,.199455583]|
|1.04|[.351554296,.370292101]|[.361615097,.361667188]|[.347751399,.347801492]|
Strict interval disjointness rejects D_s at first three points, D_u at last four; other points inconclusive. At 1.01 actual above D_u, below D_s. D_u first-derivative correction improves the small-time description but does not make exact. No claim of higher-order differentiability or asymptotic O(u^4).

## 2748 [D/N] Nonlocal initial-data control: local grid alone cannot determine C0

Baseline E0=.1(partial_y chi,-partial_x chi,0), chi=f(x)f(y/2)f(z) on 4pi torus (G2713). Controlled variant add a times translated identical initial transverse E0 centered at x=pi (same B0=0), disjoint x supports [-1,1] and [pi-1,pi+1], same local E0 around origin, same operator and all local jets Q0. No cross products at s=0 due disjoint support, density r0,total=r0+a² r0,shift. Fourier translation phase exp(-i*pi*j_x/2), real diagonal center contribution cos(pi*j_x/2)=1,0,-1,0 periodically. Off-diagonals zero by y,z reflection (xy,yz,xz each odd in at least one reflected coordinate). W0,total=W0+a² W0,shift, same screen, separate tail e and a²e. J96 directed shifted W0 norm [0.000144762462,0.000156782893] nonzero. 
|remote-copy amplitude|C0 interval outward|
|---:|---|
|0|[235.043887287,235.151041374]|
|1|[233.712199723,233.924181017]|
|2|[229.802540400,230.315588533]|
|4|[215.346043483,216.885351339]|
All strictly separated; unit amplitude suffices for negative. This is a genuine nonlocal screen effect, not a fit or failure of the leading parabola. Local data, offset rules, local jet and principal stiffness (AMGM/STF eigenvalues) alone cannot select C0 across admissible initial data. The complete global initial field and Weyl screen matter; baseline unchanged.

## 2749 [D/O] Conditional acceleration/reaction confocal overlay and half/quarter similarity

Standard opposing confocal parabolas with vertices (-h,0),(h,0) and common focus 0:
A: y²=4h(x_A+h), R: y²=4h(h-x_R), h>0. Directrices x=-2h,+2h. At common transverse ordinate y, x_A=y²/(4h)-h=-x_R. Their two intersections are (0,+/-2h). Dilation (x,y,h)->(x/2,y/2,h/2) maps h=1/2 pair exactly to h=1/4, no new scale beyond the stated length offsets. Conditional overlay y=2h D gives
x_A/h=D²-1, x_R/h=1-D², signed separation x_A-x_R=2h(D²-1).
This is an algebraic identity once the identification of y is imposed, not an independent derivation of y from field dynamics. At D=1/sqrt(n): x_A/h=1/n-1.
|n|half-grid x_A|quarter-grid x_A|
|---:|---:|---:|
|9|-4/9|-2/9|
|4|-3/8|-3/16|
|3|-1/3|-1/6|
|2|-1/4|-1/8|
|1|0|0|
At t=1.064 outward directed x_A bounds half-grid [-.198080,-.022426], quarter [-.099040,-.011213]. At t=1.085 half-grid [.004545,1.016198], quarter [.002272,.508099]. Thus conditional overlay truly reverses ordering, no denominator zero. Both scales remain similar all the way through. Neither selects a physical coordinate calibration, integer n, or a special dynamical spectral transition. Many smooth curves cross chosen levels.

Additional obstruction: the G2675/2679 normalized one-sided recentered face restriction has contraction norm <=1, and its squared singular values in d=3 are 1,1/2,1/3. The corresponding speeds/direction cosines remain exact and fixed independent of t. If P/2=R W for any (even time-varying) Hilbert-space contraction R, D<=1. G2738 D(1.085)>1 excludes that proposed global identification. Equality at unity alone cannot prove saturation of the top eigenspace or a change in gauge group. Need noncontractive transport or different physical mapping, not relabeling response norm as speed.

## 2750 [D/N] Direct reciprocal-parabola crossing falsification, 1/3 bracket narrowed

Evaluate just BEFORE each model-root interval at fixed rational test time using actual directed J96/shell256, n9,4,3,2,1 respectively. At t=1.0391, D=[.3367505778761814,.3534939965662894] >1/3, strictly before predicted root interval [1.039126286961953,1.0391292151297271]. Together with prior D(1.037)<1/3 and strict monotonic domain, actual unique 1/3 crossing in (1.037,1.0391), disjoint from no-fit reciprocal prediction. At t=1.0483,1.0521,1.0580,1.0697 directed D intervals still straddle target (other levels unresolved by this test), no false claims of agreement or rejection at these roots. First unity bracket unchanged (1.064,1.085), uniqueness still open.

## 2751 [D] Exact decimal replay and status

Parse directed logs as Fractions, widen decimal endpoints by 1e-10 for decisions (margins safely greater than this rounding cushion), verify C0 enclosure, all five model predictions inside old brackets, disjoint pointwise intervals, strict remote-copy separation, strict 1/3 crossing timing. All new scripts run and compile. This tests the user hypothesis with both positive geometry and explicit negatives. 
Next: derive (or falsify) response-to-transverse-coordinate identification from the actual acceleration/reaction transport rather than an overlay; isolate signed dynamic pair cancellations to prove monotonicity through first unity crossing. Do not infer a physical sector transition, SM gauge, G, or scale calibration from this geometry alone. No higher-order all-band jet assumed. 
Reproduction: run cone2746_apex_parabola.py through cone2751_parabola_replay.py in order from research-notes, capturing corresponding results files (G2747 and G2750 require G2746 output, G2749 uses frozen G2738/2742 point logs). Frozen deps G2715–2717, G2722/2724, G2737–2740. Conditional on same IEEE754 and mpmath.iv arithmetic assumptions as prior certificates. Independent audit requested, especially apex derivative cancellation, remote shift and parity, strict point/root disjointness, scale-similarity versus physical identification. 
SHA-256:
<pre>
2f20df0ed2bf6504e66d14739daf9c54faf74d4fe63f6cce872bee8dc93ae8a6  cone2746_apex_parabola.py
231d78893456a876bbf9888bc82349bab89b1e24de91db6e0a6634aa808956e9  cone2747_parabolic_predictions.py
f1cf2b4270f0cb2db6c94cca5a099ee9502226dac47abfe25f19f56ec6f40190  cone2748_remote_apex_control.py
b062f23fd1ad42a6adf69d0613e4118ca97804cf73fc2cfd55b9a9a0ed31e6bf  cone2749_confocal_overlay.py
fffed27fb64005695e16de148908cc59733b4fa731de19f48d03f91fb56a0d14  cone2746_apex_parabola_results.txt
8107ceaba5648744c25f237f2a881771e81b3bb29fc357b080c2d383a9dc4c8d  cone2747_parabolic_predictions_results.txt
ac4c49c2cbc11b0913b20abf0bb8db98e3a823cc7a1376e09a519cefe9c4cdaa  cone2748_remote_apex_control_results.txt
f427252b15e0767f4e5888f0ab5f6256740e82936f6c48b9e152b134fe58c575  cone2749_confocal_overlay_results.txt
f5f2cf7f48c17474c5cbd3d423d836b0d4b86b06cee6b13e51f774d057dc05e0  cone2750_prediction_crossing_test.py
1e66e0c7fc87857fe575fe5565b77bd5f94da6d2ae02b6eedad89936820f6164  cone2751_parabola_replay.py
6fdc0f0b5c207a388aed024ae2e249aaf19a6a867e213f048b7e7891d5fd8d83  cone2750_prediction_crossing_test_results.txt
79f028fcf0cc79d2cac088f92b848131bc0dd692b62c07b2bf69ee9a310685ce  cone2751_parabola_replay_results.txt
</pre>
