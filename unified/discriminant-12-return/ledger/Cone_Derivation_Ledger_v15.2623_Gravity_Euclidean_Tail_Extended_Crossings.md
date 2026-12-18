# Gravity v15.2623 — Euclidean all-band tail, extended continuum and level crossings (2737–2745)

Parent gravity v15.2620, 08bcfe41587 (G2728–2736). External Audit Round 803, v15.2621 (88165969ebc294cb7b51806e19b8c4335fcff348), accepted all nine reproduction scripts and independently derived the differentiated kernel/log derivative, no discrepancy. Acknowledged. Live base v15.2622 liveness (a65625bd23abe9a93f341086fdea088f91cf3b1c). All objects additive; exact same frozen K4 continuum model, initial fields, W,P, D=||P||/(2||W||), normalized Q=P/s², s=log t. This is an improved continuum enclosure, not a changed physical model, not an extrapolation of sampled D, not a claim of gravitational calibration.

Main results: D strictly increasing on [1,1.07] (old [1,1.06]); D well-defined, C¹ on [1,1.10] with W nonzero; strictly unique 1/sqrt(2) crossing on [1,1.07] in (1.054,1.060). At least one D=1 crossing in (1.064,1.085); first crossing after 1.064, uniqueness not established. New proof awaits independent audit.

## 2737 [D/N] Euclidean field envelope removes unnecessary componentwise mass

For q=j/2 and initial E transverse as in G2713, B=0, exact initial joint norm
m_j=(1/10) sqrt(q_x²+q_y²) |F_1(q_x) F_2(q_y) F_1(q_z)|.
The free Maxwell joint E,B propagator is norm-preserving on each transverse mode. The pair Frobenius stress/density bounds of G2714 therefore apply to m_p m_k rather than componentwise L1 majorant a_p a_k; m_j<=a_j, and signs preserve the norm. No approximation to dynamic stress is made. Build inclusive cube J in positive octant with multiplicity 2 on each nonzero coordinate, bin by b=ceil(sqrt(j_x²+j_y²+j_z²)), checked with exact integer squares. Positive shell masses H_b are upper bounds using G2713 exact fixedpoint coefficient intervals (K4096, scale 10^16), conversion upward and correctly rounded binary64 sqrt. Every positive product/sum inflated via nextafter; positive bincount with at most N additions inflated by 1+4N epsilon (outward), positive global reductions likewise plus 1e-290 subnormal allowance. Out-of-cube Euclidean field mass <= O=M_L1,upper-L_L1,inside,lower (G2728 field_mass). Omitted ordered pairs <=2H_total O+O². Retain exact G2735 parity averaging (mean squared output <=(b²+c²)/4) and maximum squared output <=(b+c)²/4 for factors not averaged, G2723 exact rational normalized moments, 8 segments. Evaluate each upper polynomial product outward, take minima of upper bounds. Duration s <= x-x²/2+x³/3-x⁴/4+x⁵/5, x=t-1, 0<=x<=.1; physical t^-2 bounded at slab left.

|Shell cube J|Inside Euclidean mass upper|Outside L1 mass upper|Missing pair upper|Physical dynamic W error, t=1.06 upper|
|---:|---:|---:|---:|---:|
|128|.297188599|.000292518|.000173952|.002028525|
|256|.297404222|.000072393|.000043066|.001813070|
|512|.297458016|.000018025|.000010724|.001787031|
Old G2735 J128 cap .002610994861 (rounded below raw? use .002610995 outward). Select J256 for subsequent certificates; no need to resolve all retained dynamic pair terms. Error reduction ~30.6%; independent of any physical time integration.

## 2738 [D/N] Extended points and 1/sqrt(2) closure

Use full G2711 initial reference per-mode estimate ||R_ref|| <= (3+14s)|r0|+111s||S0|| without old time-specialized constants. A,B,C absolute Fourier product coefficients Ex²,Ey²,ExEy as G2717; |r0|<=(A+B)/2, ||S0||<=2(A+B)+2C. Reference tail over omitted cube <= (3/2)[((3+14s)/2+222s)(A+B)+222s C] summed on outside modes using separable exact tails. Degree60 local V polynomial with G2715 same Cauchy cap on unit disk, enlarge evaluation radius r from .06 to .1 (log(1.1)<.1). Remainders B r^61/(1-r), derivative B r^60(61-60r)/(1-r)^2, scaled V/s² B r^59/(1-r) with rational bounds. Use G2716 directed reference J96 plus local W and exact scaled P; combine tail caps with norm triangle/reverse triangle. 

|t|D enclosure (coarsened outward)|
|---:|---:|
|1.060|[.709651337,.854979195]|
|1.070|[.866593952,1.175508787]|
|1.075|[.927290388,1.353261260]|
|1.080|[.973422028,1.541831672]|
|1.085|[1.004535014,1.741377431]|
|1.090|[1.021342930,1.953326660]|
|1.100|[1.018675962,2.430679197]|
In particular D(1.06)>1/sqrt(2); prior strict increase and D(1)=0 now prove crossing. Later unity point requires continuous domain (G2744) before crossing asserted.

## 2739 [D/N] Euclidean/parity differentiated all-band remainder

Use G2728 differentiated kernel including density endpoint. Per shell b,c define Lbar=(b²+c²)/4, Lmax=(b+c)²/4, o²=3 Lmax. For opposite wavevector outputs L, average <=Lbar. In |K_s-2K| bound 4 min(2,(2+c_lambda L)d²/2)+min((2+c_lambda L)d,2+(5/4)sqrt(L)), both summands are concave nondecreasing in L (min of concave functions is concave); average using Lbar and c_lambda<=3/2. Stress variation bound depends only on o; density variation min(4,L o²u⁴/8) is concave, replace L by Lbar. Density derivative kernel bracket still uses Lmax: min(12+2sqrt(Lmax),2+(4+2(1+Lmax))d+3(1+Lmax)d²), no product Jensen assumed. Include upper endpoint and use rational integrated moment bounds for product on eight segments. Missing pair weight uses improved unweighted cap plus old conservative weighted L1 cap 2(M M_w-L L_w), since m<=a. Uniform summability as G2728 by M,M_w finite, now on 0<=s<=log(1.1). This establishes C¹ for full W; no second derivative assumption.
|t|Physical actual-reference W_s error upper|
|---:|---:|
|1.06|.162469535|
|1.065|.192486350|
|1.07|.225616069|
|1.075|.261930841|
|1.08|.301436870|
|1.085|.344234085|
|1.09|.390336818|
|1.10|.492578579|
Old .266721902 at1.06. 

## 2740 [D/N] Extended local derivative

Same G2730 polynomial formulas, including exact Cauchy derivative2 and scaled derivative remainders, with r=.1. Directed Q log derivative interval from Q·Q_s/||Q||². Points 1.06,1.07,1.08,1.09,1.10 respectively -6.201507316,-6.566538751,-6.932862932,-7.301157829,-7.672109240. Centered numerical difference controls through 1.10 max W_loc,s ~1.1e-11, Q_s ~4.8e-10 (controls only).

## 2741 [D/N] Exact inversion-ball inequality and contiguous monotone extension

G2729 reference derivative constants before time specialization combine to
||W_ref,s|| <= (3/2)[(21+42s+(3+6s)k)|r0|+(69+288s+48sk)||S0||].
Weighted tails via G2729 separable product sums and unweighted G2738 ingredients. Build mean-value anchor W_a(s), X_a=W_a,s from directed finite reference and local derivative (G2731 style). ||W-W_a||<=E, ||W_s-X_a||<=E', using G2737,2739 and reference tails on entire slab.
For fixed a=W_a, inversion z=W/||W||² sends ball ||W-a||<=E<||a|| onto ball center a/Delta, radius E/Delta, Delta=||a||²-E²: substitute W=z/||z||², expand to Delta||z||²-2a·z+1<=0 and complete square. Exact support bound on X=X_a gives
W·W_s/||W||² <= (a·X+E||X||)/Delta + E'/||W||.
Evaluate with directed boxes for positive Delta, sign-safe interval division. Bound alpha=s D_s/D=2+s(Qlog-Wlog) below. Result 5 contiguous slabs:
|a–b|alpha lower rounded down|
|---|---:|
|1.06–1.0625|.5584688|
|1.0625–1.065|.3539600|
|1.065–1.0675|.1277422|
|1.0675–1.06875|.2895028|
|1.06875–1.07|.1711392|
Min Wnorm lower >.0167165, alpha>.12774. Q positive by independent full cover G2744. Glue to G2731 on [1,1.06], strict monotonicity on [1,1.07]. Coarse slabs rejected and refined in logs. Exploratory 1.07–1.075 coarse J64 failed derivative bound, wider attempted run interrupted after completed prefix; scope of reproducer frozen to [1.06,1.07], retained successful prefix and failed trials within it. No assertion D' negative or zero beyond 1.07; uniqueness for unity remains open. 

## 2742 [D/N] Refined point brackets

|t|D enclosure outward|
|---:|---:|
|1.054|[.601683779,.687046474]|
|1.055|[.620010225,.713707824]|
|1.0575|[.665361562,.782695736]|
|1.064|[.777072237,.977315953]|
|1.065|[.793075091,1.009150015]|
|1.066|[.808677923,1.041474057]|
|1.083|[.993869632,1.660185324]|
|1.084|[.999494255,1.700544718]|
Compare exact decimal endpoints squared, no floating radical approximations. D(1.054)^2 upper <1/2; D(1.060)^2 lower >1/2. D(1.064)<1<D(1.085). At 1.084 lower still below 1; cannot narrow upper bracket by this point.

## 2743 [N] Independent arithmetic controls

J6 independent direct mpmath.iv shell calculation upper gap max 1.416e-15; exact rational replay of positive vector cap arithmetic using same directed shell input/omitted cap, exact integral moments at1.06 and1.10: outward value and derivative excess (6.21e-16,1.381e-14) and (9.98e-16,2.338e-14). 100 numerical inversion-ball support controls maximum error 1.777e-15. These are controls, not the proof of uniform derivative/positivity.

## 2744 [D/N] Independent full positivity cover

Use directed direct reference J47 on all slabs, no mean-value derivative required; local .1-radius Q,W, G2738 ref error and G2737 actual-reference error with shell J256, tlo left endpoint. 16 contiguous slabs of width 1/400, [1.06,1.10], all pass without splitting. Uniform ||W||>.0040699 and ||Q||>7.12583. With old positivity and uniform C¹ tails, D is continuous and C¹ on [1,1.10] (Q nonzero and P=s²Q). Existence of D=1 via intermediate value theorem; denominator never passes through zero over tested range. No uniqueness of unity or claim about monotonicity for t>1.07. 

## 2745 [D] Exact coverage and crossing replay

Parse decimal directed endpoints as Fractions, compare exact neighboring endpoints and check positivity and strict margins. Recombine G2731 and G2741–2744. In increasing order of level:
|level|crossing bracket|status on [1,1.07] unless stated|
|---:|---|---|
|1/3|(1.037,1.040)|unique, prior G2733|
|1/2|(1.045,1.050)|unique, prior G2733|
|1/sqrt(3)|(1.048,1.055)|unique, prior G2733|
|1/sqrt(2)|(1.054,1.060)|unique, new|
|1|(1.064,1.085)|at least one on [1,1.10], first crossing in bracket, uniqueness open|
No crossing below 1.064 for unity by strict increase and endpoint upper bound. These are chosen dimensionless levels of frozen continuum response, not evidence of a physical resonance, SU(3)×SU(2)×U(1) emergence, or value of G. Continue with sharper signed retained-pair dynamic derivative or further analytic cancellation to tighten unity bracket and prove derivative sign through it; then test scalar-vs-tensor physical observable. Avoid assuming second all-band derivative.

## Reproduction / audit

Run new scripts in number order in research-notes, redirect stdout to corresponding *_results.txt; final replay reads directed point/cover logs. G2741 is scoped to the completed two coarse intervals [1.06,1.07], not the interrupted longer search; completed prefix retained with deterministic summary. All new scripts compile, G2745 replay executed. Frozen dependencies G2711, G2713–2717, G2722–2724, G2728–2730, G2735; NumPy/SciPy/SymPy/mpmath. Directed proofs conditional on correctly rounded binary64 operations/sqrt, nextafter and mpmath.iv as earlier. New audit targets: Euclidean bilinear norms, nonnegative shell reduction rounding, exact parity/Jensen on differentiated factors, parameterized reference tails, inversion-ball support inequality, continuity and exact strict brackets. Independent audit requested. All paths additive.

SHA-256:
<pre>
9e34c93f1ca1ce4b3c1e454dfe41f2e4aca131f15e7e95aafdf80e6712279cbf  cone2737_euclidean_shell.py
d41e56a88022228165ff42e79361703749c5dfaf527cce8a70e6327308f499ec  cone2738_extended_points.py
941eabbb6353c87186fc32e6fafb50ae2a7432d12c8b8a2b0773db2639fb24f5  cone2739_euclidean_derivative.py
324fcc82204ea8c26be035a7a9f639f193c3973a424a9c08047bb021986e02b8  cone2737_euclidean_shell_results.txt
4c57c1317168381eb112f8899a157437ea66d7e3c2e0a0b13145b537d7a90c10  cone2738_extended_points_results.txt
f7e672a97de2bef290b9f8024fc930f7ab840d87587997a47ccc592004c8fca6  cone2739_euclidean_derivative_results.txt
31c337a5d9af8b33cb7be2785f74b5d2cb37a9893fbfc12a9eeb7abd5228810b  cone2740_extended_local_derivative.py
e04cf0cccc7c89c69111160ca90c221cef61aa44a464bc655a00f5ca5937b413  cone2741_extended_monotone.py
c8b423a8b4e30392aee7a417b0e438812c22a7c589c9f281b4312ca97115efa7  cone2742_crossing_points.py
25e07ae4167f1808eea2d93e48c774ef3c2e873c01a61f3cef4ced83f14498a6  cone2743_directed_controls.py
59220af96eb68b2e6eaf109b0e7076dbd482b97e0bf54dde936e56f6f908bd06  cone2744_extended_positivity.py
7c58df91d4708e2de71e0f5ea63bc3e06bd9e29361a4199c91e114db0a894c79  cone2745_extended_cover_replay.py
e3627a053f884762bed65ff9f692a2869a2c02d2b5135ce07c45446f3dbc9b01  cone2740_extended_local_derivative_results.txt
06a25e26432a06df46e28535d8a14be9f3c68b8ebc0e0b4151136baf34446ee5  cone2741_extended_monotone_results.txt
b29be9b85387870672016c3a09ac15198c6767d25560b327090ff71cca837307  cone2742_crossing_points_results.txt
756f2db22c124819c475ccb8cb72ef19e4c178adb7dfdbb580399554d4f2b1ce  cone2743_directed_controls_results.txt
4e8cbd2c36f0457110d655181153870ffab15238be1d8792a0a42b10e802bc8e  cone2744_extended_positivity_results.txt
7d2b8a0bccff393e43e3617da84f6037132bce01841c8683b843a3f5a28e4998  cone2745_extended_cover_replay_results.txt
</pre>
