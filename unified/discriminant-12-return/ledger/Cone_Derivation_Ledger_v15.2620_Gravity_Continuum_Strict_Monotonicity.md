# Gravity v15.2620 — Directed continuum derivative, strict monotonicity and unique level crossings (2728–2736)

Parent v15.2618 (2721–2727; continuous denominator, subunit response and threshold brackets), commit 37faf5e42dadffa23fcc308f852b9b66749e7111. At entry live HEAD unchanged. During this run External Audit Round 802, v15.2619, commit 421936764462cb6e6f2e2dd85b3468b3953feab4, landed: all fourteen hashes and all seven script replays matched, and quadratic kernel ODE and apex Q(0) hand-derived independently; no error or collision. Acknowledged; this new entry awaits independent audit. Continue EXACT frozen K4 model and same continuum W/P, no modification of stress, dynamics, physical scaling, gravitational coupling or gauge hypothesis. Main new theorem: **D is C^1 and strictly increasing on [1,1.06], D'(t)>36(t-1) for 1<t<=1.06**, with exact quadratic onset from G2726. Hence the previously certified level crossings are unique on this interval. New angular-pair symmetry sharpens endpoint interval further; 1/sqrt(2) crossing remains UNRESOLVED.

## 2728 [D/N] Derivative of the actual all-band dynamic correction, weighted shell tail

Let K(s,u)=e^-2s-e^(-s-u)(cos(omega d)-sin(omega d)/omega), d=s-u, omega^2=1+cL, c=1,3/2 (G2718). From G2721, K=e^-2u h(d), h'+2h=(2+cL)g, g(d)=e^-d sin(omega d)/omega, and K(s,s)=0. Differentiate the PHYSICAL Weyl correction (3/2)e^-2s times the exact screened integral of G2718. For the tensor part,
K_s-2K=-4K+e^-2u (2+cL)g(d).
No boundary term (K(s,s)=0). For the density part B(s,u)=e^-2s-2e^(-s-u)cos(sqrt(1+L)d),
B_s-2B=e^(-s-u)[-4e^-d+6cos(sqrt(1+L)d)+2sqrt(1+L)sin(sqrt(1+L)d)].
Its upper endpoint contributes B(s,s)delta r(s)=-e^-2s delta r(s), with sign retained in exact identity and absolute value in error bound. Prefactors 18||T_U||<=6 and 3||H||/(1+L)<=sqrt6<2.45 unchanged.

For shell pair b+c, k=(b+c)/2, o2=3k^2, g2=2+(3/2)k^2, w2=1+k^2. G2714 gives |delta S(u)|<=min(2,o2*u^2/2) and |delta r(u)|<=min(4,o2^2*u^4/24) times the pair mass. Bounds on differentiated kernels:
|K_s-2K| <= 4 min(2,g2*d^2/2)+min(g2*d,2+(5/4)k).
Indeed |g(d)|<=min(d,1/omega), and (2+cL)/omega=omega+1/omega<=2+sqrt(c)*k <=2+(5/4)k. For density bracket use
| -4 e^-d+6cos(w d)+2 w sin(w d)| <= min(12+2k, 2+(4+2w2)d+3w2*d^2).
Proof use -4e^-d+6cos=2+4(1-e^-d)-6(1-cos), |sin|<=min(1,w d), w<=1+k. Include endpoint |delta r(s)| as separate min(4,o2^2*s^4/24).
Integrate each product bound exactly in 8 equal rational duration segments (G2723 moment formula); use min of four polynomial-product integrals per segment. No actual-source time quadrature.

All-band differentiation needs weighted first Fourier moment (not an assumed second derivative). Positive separable field envelope a_j from G2713. M=sum a_j; M_w=sum a_j (|j_x|+|j_y|+|j_z|)/2. For each 1D coefficient list with p=3 and m=0,1, append far-tail bound tail_p(3,a,K,m+1); m+1<=2<3, hence finite. Exact fixedpoint weighted sums and rational separable products. For box J, lower inside mass L0 and weighted mass Lw0 via lower coefficient bounds; omitted ordered-pair mass <=M^2-L0^2, omitted weighted pair mass <=2(M M_w-L0 Lw0). J128: M<=.365462004914, M_w<=2.612778058568, missing weighted cap .029986153688. On outside pairs use max q magnitude <= sum of l1 weights, S derivative integrated bound s(20*missingMass+2.5*missingWeightedMass), r derivative bound 4*missingMass+4s(12*missingMass+2*missingWeightedMass). Multiply by physical (3/2)t^-2*[6 Sbound+2.45 rbound]. Uniform on t in [a,b] using G2723 five-term log upper at b and a^-2 in physical factor. 
|t|actual minus reference physical W_s cap|
|---:|---:|
|1.01|.019261885503|
|1.02|.038147981873|
|1.03|.067617826731|
|1.04|.113065155165|
|1.05|.178381981916|
|1.06|.266721901796|
Every individual Fourier pair has continuous derivative (conserved r and stress). Both value and derivative summed uniformly on this time range, by dominated majorants proportional to a_p a_k(1+|p|+|k|) and finite M,M_w. Thus derivative of the full all-band correction is the differentiated series, C^1; no hypothesis of all-band weighted second moment or higher differentiability. This is a proof route independent of numerical dynamics.

## 2729 [D] Infinite-reference derivative tail

Separate reference derivative from actual-reference derivative. On s<=.06, for each initial mode r0,S0 use G2711 integrated Y, G2713 T_U,G_J screens. With k=|q|:
|r_ref|<=|r0|+6||S0||, ||J_ref||/k<=s(|r0|+9||S0||), ||J_ref,s||/k<=|r0|+9||S0||.
Y homogeneous derivative minus 2Y has bound (3k+12+6s)|r0|, using omega+1/omega<=k+2 and sin(omega s)/omega<=s. Integrated Y differentiated adds 6|r| +6(4+k)s sup|r| (physical exterior derivative included). Since ||H||/(1+L)<=1:
||R1_s-2R1|| <= (18+30s+(3+6s)k)|r0| + (36+36s(4+k))||S0||.
For strain screen T_U(U_ss-2U_s), use U_s<=18s||S0||, (2+A)U<=18s(2+2k)||S0|| (oscillator Green <=1/omega, (2+cL)/omega<=2+2k for c<=3), force 18||S0||; T_U<=1/3 gives (6+36s+12s k)||S0||.
For momentum screen G_J(J_s-4J) use 2sqrt2<3 on J/k, giving <=3[(1+4s)|r0|+(9+36s)||S0||]. With factor (3/2)e^-2s, s<=.06, combine into
||W_ref,s|| <= (3/2)[(24+4k)|r0|+(87+3k)||S0||].
Using G2711 |r0|<=(A+B)/2, ||S0||<=2(A+B)+2C (A,B,C absolute initial Fourier coefficients of Ex^2,Ey^2,ExEy) yields
<= (3/2)[(186+8k)(A+B)+(174+6k)C].
Bound unweighted and weighted Fourier product tails by separable exact fixedpoint full upper products minus retained lower products; weight k<=sum |j_i|/2. 1D weighted tails via G2711 recurrence at K512 (extra m=1 for F,D and m=2 for qF, D combines p4,p5). Explicit upper caps J47=.032377749731; J64=.011759693093; J96=.002998101209; J128=.001168387715; J256=.000137638923. Finite reference derivative interval from G2724 plus this tail encloses full continuum reference derivative (C^1 by weighted absolute convergence). No derivative of full actual claimed until combined with G2728.

## 2730 [D/N] Directed local derivative and scaled numerator logarithmic derivative

Same exact rational polynomial coefficients and Cauchy hierarchy G2715/2722. Let n=61,r=.06,B Cauchy cap. For degree60 V remainder derivative2 use
B r^(n-2)[n(n-1)/(1-r)+(2n-1)r/(1-r)^2+r(1+r)/(1-r)^3].
For V/s^2 derivative remainder use B r^(n-3)[n-2-(n-3)r]/(1-r)^2 (coefficient shift avoids division at apex). Existing V,V_s,scaled V bounds retained. Denote Yloc=-V_s/3+(-Delta)V-2AV/3, then
W_loc,s=(3/2)[-3t^-4(S_s-4S)+t^-3(Yloc_s-3Yloc)].
Q=P/s^2=t^-3 (V/s^2)+9t^-4 Ss, Ss=(b(s)/s)^2(1,1,-2).
Q_s=t^-3[(V/s^2)_s-3 V/s^2]+9t^-4(Ss_s-4Ss).
With iv interval squares and Q norm bounded away from 0, evaluate qlog=(Q·Q_s)/||Q||^2. Numerical point logs qlog=-4 at apex, -4.7406962825 at1.02, -5.4726150552 at1.04, -6.2015073163 at1.06. Independently centered finite difference controls errors <1.14e-11 for W_loc,s, <6.66e-10 for Q_s; only controls, actual proof directed arithmetic with analytic tail.

## 2731 [D/N] Full strict monotonicity on [1,1.06]

For s>0 D=s^2||Q||/(2||W||); G2722 and G2725 give positive norms. From G2728–2730 W,Q C^1. Exact identity
alpha(s)=s D_s/D=2+s[(Q·Q_s)/||Q||^2-(W·W_s)/||W||^2],
and alpha extends to 2 at s=0 by continuous normalized numerator and nonzero denominator. Want alpha strictly positive, not finite-difference slope.

Use rational time slabs with midpoint m, enclose finite anchor W_a=W_ref,J+W_loc over slab by W_a(m)+W_a,s([a,b])*(log([a,b])-log m), applying componentwise mean-value theorem to directed derivative of BOTH local and finite reference. Derivative anchor X_a from G2724/G2730 as interval box. E bound for actual W-W_a from G2723 and G2717; E' bound actual W_s-X_a from G2728 and G2729. Inflate anchor norm interval [al,ah] to [wl,wh]=[al-E,ah+E] (outward, lower must positive). Estimate actual logarithmic W derivative more sharply than separate full derivative norm:
W·W_s=W_a·X_a+e·X_a+W·e', e=W-W_a,e'=W_s-X_a;
(W·W_s)/||W||^2 <= [upper(W_a·X_a)+E upper||X_a||]/||W||^2 + E'/||W||.
Use interval division with positive norm interval [wl,wh] (correct whether first numerator bound positive/negative). Use lower qlog from G2730, upper Wlog, and s interval for alpha lower. All arithmetic directed as previous entries, physical t scalar bounds conservative. J47 on first 8 slabs, J64 late; shell J128, n8. Starting .005 intervals, if alpha lower<=0 subdivide; initial failed coarse slabs merely inconclusive, logged not discarded. Final **15 accepted contiguous rational slabs, zero unresolved**.
|slab a–b|alpha lower (rounded down)|
|---|---:|
|1–1.005|1.9294|
|1.005–1.01|1.8547|
|1.01–1.015|1.7733|
|1.015–1.02|1.6815|
|1.02–1.025|1.5726|
|1.025–1.03|1.4366|
|1.03–1.035|1.2582|
|1.035–1.04|1.0181|
|1.04–1.045|.8508|
|1.045–1.05|.4459|
|1.05–1.0525|.7723|
|1.0525–1.055|.5411|
|1.055–1.0575|.2642|
|1.0575–1.05875|.4491|
|1.05875–1.06|.2982|

Uniform alpha lower >.2642 (raw minimum .26422862383180984). W norm uniformly [.016437,.028175] outward coarse, much stronger than prior. Thus D_s>0 for all s>0 in interval and D_t=D_s/t>0 for 1<t<=1.06. D(1)=0 and D_t(1)=0 via exact quadratic factorization G2722; strict increase on the closed interval, not just sampled order. No proof of monotone extension outside tested domain.

## 2732 [N] Independent differentiated full-tensor ODE control

100 random q,time and two random STF source tensors with even source histories, solve 22D full ODE independently (U,U_s,r,J). Evaluate actual derivative from original three separate residual terms R1,R2,R3 using analytic ODE for U_ss,r_s,J_s (no finite-difference derivative). Compare differentiated G2728 integral with nonzero density endpoint term. Max absolute error 1.245e-13. 100 numerical quadrature controls of positive derivative envelope products max apparent excess 1.39e-17 (floating error; proof from exact rational integrals). This control is independent route to signs and endpoint derivative, not the certification.

## 2733 [D/N] Unique crossing localization and limits

Evaluate ten additional directed point values via G2725 J64 and G2723 n8. Combine old points of G2725/G2726 by parsing decimal logs into Fractions, compare squared positive endpoints for radical thresholds (no floating approximation of radical). Strict brackets:
|level|unique crossing interval (open)|relevant endpoints|
|---:|---:|---|
|1/3| (1.037,1.040) | D(1.037) upper .327282282; D(1.04) lower .339205402 |
|1/2| (1.045,1.050) | D(1.045) upper .494222796; D(1.05) lower .502084007 |
|1/sqrt(3)| (1.048,1.055) | D(1.048) upper .568240424; D(1.055) lower .583168622 |
The existence follows from continuity and strict straddle; uniqueness from G2731 strict increase. No confirmed 1/sqrt(2) crossing in range: latest endpoint lower insufficient. These numbers correspond numerically to familiar AMGM/SVT labels but there is NO demonstrated physical resonance/gauge/sector transition at the crossings.

## 2734 [D] Exact cover replay and quantitative corollary

Parse all pass/unresolved rows of G2731 using Fraction decimal logs; confirm exact endpoint [1,1.06], continuity of neighboring slabs, positive alpha and W norm, no unresolved. Merge previous Q norm uniform [9.21365,12.40055] (G2722). For eps=t-1, log t/eps in [1/t,1] as G2722. Use deliberately coarse outward margins Q norm [9.21365,12.40055], W norm [.016437,.028175], alpha>.2642:
145 < D/eps^2 < 378 (uniform, including continuous quotient at apex).
For eps>0,
D_t/eps=alpha*(D/eps^2)*eps/(t log t) >= alpha*(D/eps^2)/1.06 >36.
Therefore D'(t)>36(t-1) on entire 1<t<=1.06. By integrating, for 1<=t1<t2<=1.06,
D(t2)-D(t1)>18[(t2-1)^2-(t1-1)^2].
This relative quantitative growth bound uses actual continuum D, no additional fit. Coarse rational comparisons rechecked in G2736.

## 2735 [D/N] Opposite-wavevector parity sharpens value bound (1/sqrt(2) still not certified)

For each pair of shell bins b,c, envelope mass a_p a_k unchanged by k->-k (absolute separable coefficient factors even). Opposite pair output squared magnitudes |p+k|^2 and |p-k|^2 have exact mean |p|^2+|k|^2<= (b^2+c^2)/4. Same Omega bound sqrt(3)(b+c)/2. The S kernel majorant min(2,(2+c_lambda L)d^2/2) is concave nondecreasing in L; average pair majorants therefore <= evaluate at mean L, replacing (b+c)^2/4 with (b^2+c^2)/4 ONLY here. For density |delta r|<=min(4,L*Omega^2*u^4/8) from G2714 sine convolution before substituting L<=Omega^2/3. This also concave in L, so average <= at mean L. Density kernel bracket use uniform bound with max L=(b+c)^2/4 (no unjustified Jensen of product). Factors multiplying these concave bounds independent of parity. Missing box pairs still uniform bound, no new truncation error. 
Recover individual shell mass H exactly from existing G2714 polynomial convolution P=H*H: first nonzero index must even; leading H coefficient integer sqrt; then each successive H_n determined by subtracting previously known cross terms and dividing by 2H_first. Exact integer nonnegativity and full reconvolution checked. Iterate unordered shell-index pairs with multiplicity 1 or 2. Same n8 rational segment moments and log duration bound. New caps:
t=1.04 .000940956018 (versus .001055157906),
t=1.06 .002610994861 (versus .003244517253).
Parity sharpened but not yet enough to certify 1/sqrt(2) crossing. Do not substitute this value bound into derivative bounds without a separate derivative proof.

## 2736 [D/N] Final endpoint recombination and stronger uniform upper bound

Use coarse outward G2725 anchor norm intervals, G2715 P norms, G2717 J64 tail .000334739109 and G2735 all-band value cap. Exact rational quotient arithmetic, endpoints rounded outward:
|t|parity-refined D interval|
|---:|---:|
|1.04|[.340872365,.382913125]|
|1.06|[.676741645,.908194063]|
By strict monotonicity the latter upper endpoint bounds D throughout [1,1.06]. Uniform 0<D(t)<=.908194063 for t>1. This tightens G2725 .983930. Interval still straddles 1/sqrt(2), so neither crossing nor absence established. Independent audit requested. The new mathematical claims concern the chosen frozen linear continuum, under already stated IEEE754 round-to-nearest/nextafter and mpmath.iv assumptions. No physical calibration, no gravitational constant derived and no geometric/gauge identification promoted.

Next gates: (i) higher conserved reference or directed retained-pair dynamic correction to narrow root brackets and resolve 1/sqrt(2) level; (ii) extend proof duration beyond 1.06 with new analytic tail/derivative Cauchy radii, test D=1 crossing (not assumed); (iii) compare full metric/tidal/ray response. Do not assume higher all-band derivatives from C^1 result; weighted second absolute field moment may diverge. No handoff necessary here.

## Reproduction / audit

Run in research-notes Python in order, redirect each corresponding results file exactly as names imply; cone2733 reads G2725/2726 point logs; cone2734/2736 read accepted derivative and earlier positivity cover logs. Frozen dependencies v15.2618 (2721–2727), v15.2601 (2713–2720, transitively 2671,2708), NumPy/SciPy/SymPy/mpmath. cone2728_derivative_tail.py, cone2729_reference_derivative_tail.py, cone2730_local_derivative.py, cone2731_monotone_certificate.py, cone2732_derivative_control.py, cone2733_crossing_refinement.py, cone2734_monotone_replay.py, cone2735_parity_pair_bound.py, cone2736_final_replay.py. Key audit checks: kernel derivative boundary term/sign and physical derivative, weighted field tail, infinite reference derivative bound constants, local Cauchy derivative remainder, mean-value anchor and log derivative inequality, exact rational cover, strict level brackets, Jensen parity average and full reconvolution. All new files additive.

SHA-256:
<pre>
318b2dcfd7fbd84809821062953e736d16f871b4331df77d2118c2dbd494c390  cone2728_derivative_tail.py
052a5cafb58e69b18826e31e7c8d29ff448bfe523f86a62290522805d9eaf5bc  cone2728_derivative_tail_results.txt
a9ba46cdb19394c6313e9b457f5984b1e38b3934672b1c9944ce8461bec1a725  cone2729_reference_derivative_tail.py
8a39dd52ab0474659064ad37a03a1ec9c81f88dd9b761d7b4cfc09c93ba98943  cone2729_reference_derivative_tail_results.txt
aa317210a2b4f8b6ebea604aa9468ca26459a5885080a789356d657780fae03c  cone2730_local_derivative.py
6fcc874abd0cb02b1db050e4b67f1d8be4d28e751d48e6b6f758495526fdf1c7  cone2730_local_derivative_results.txt
1ae4d3837b8a36bb323ca92aec5c4ba3cbee9cff87c8d74f51b227a40f62a3ee  cone2731_monotone_certificate.py
de562ecd321643b5841be7efb3c550be304ad1772f19c7974c9e3f3d182176fd  cone2731_monotone_certificate_results.txt
05fa67b072a2e77599d56e128d49917ae427aac762fbc5abd5a9695fef20a70d  cone2732_derivative_control.py
1196d04c55b371f8b38f3f85d4920f99ff189c45c1642265005e62b30246f91b  cone2732_derivative_control_results.txt
4a276b58f0376da74cbcf3ea6b3cbcd95303f233e978aeafe0c1d8321963dca1  cone2733_crossing_refinement.py
5e2ddcd8a9f9d59311fa2e074b23e0aec1b27dbd84e1e3094b5a5663984528d6  cone2733_crossing_refinement_results.txt
89488552385e7ff168cd5cc1726de9ad99a2f9265230c030f90e905df275356e  cone2734_monotone_replay.py
fcec4b89ce0ddd7064dc5d1fd532de7734117042fba63d6ef05a13988604b9c6  cone2734_monotone_replay_results.txt
450e5bc8030aa1476206ed5fc43627a1d7533a259dec34887645a523b98a4e92  cone2735_parity_pair_bound.py
a5d551c74f33be5162c0fc60b7874bccf18dc72354969c80af2bd88e88cb8f98  cone2735_parity_pair_bound_results.txt
5cfa6e52e67efe3f3db79128b318149bdf98043f712f4b3b8ae485eb1189b46a  cone2736_final_replay.py
8053fb3f646393d2d37618a07f789cc6b22609108172d5b955444b88b3e8d736  cone2736_final_replay_results.txt
</pre>
