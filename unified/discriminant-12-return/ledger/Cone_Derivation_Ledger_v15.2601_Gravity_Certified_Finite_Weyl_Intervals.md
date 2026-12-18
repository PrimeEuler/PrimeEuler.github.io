# Gravity v15.2601 — Certified finite-time continuum Weyl denominator at three times via exact screen cancellation (2713–2720)

Parent v15.2599 (2706–2712: frozen pole obstruction, SU3 compact dual, conserved reference). Audit Round 800, v15.2600 at 0ef6451f3d2f58faab4d447bb3333b0dfc884931, independently hand-verified five identities, hash-verified all deposited files/dependencies and reran all six scripts from v15.2598/2599, reproducing every numerical claim with no error. Acknowledged. Continue frozen K4 (same eta_s, scale, stress, initial data, Weyl observable, and local polynomial); no new physical/AMGM oscillator or SM gauge claim. New result: **positive finite-time continuum denominator and explicit D(t) enclosures at t=1.02,1.04,1.06**, WITHOUT a numerical dynamic FFT or time quadrature. This is an interval calculation with analytic remainder and specified arithmetic assumptions, subject to independent audit, not an accuracy claim for the earlier finite-band numbers.

## 2713 [D/N] Exact omitted pair combinatorics and much tighter ideal finite-box error

Use q=j/2, 4pi torus. Frozen initial E0=.1(partial_y chi,-partial_x chi,0), chi=f(x)f(y/2)f(z), f=(1-u^2)^3 on [-1,1], zero elsewhere. Define positive separable component majorant a_j=sum_i |E0hat_i(j)|, upper bound on joint Maxwell mode Euclidean norm. With fhat_p from G2711, the two factors of a_j are .1 times the products of the absolute 1D transforms (F1, q F2, F1), (q F1,F2,F1), p=3. Here F_a=fhat_3(a,q). Under transverse source-free Maxwell evolution the joint norm is conserved; bilinear product of modes p,k has Frobenius norm <= a_p a_k even after STF symmetrization, density absolute value <= a_p a_k/2.

For inclusive j box J, retained exact output and input pairs have |p_i|,|k_i|,|p_i+k_i|<=J in INTEGER indices. All omitted pairs are total minus retained. For each of four ordered component-factor combinations, exact majorant mass is the difference of products of three 1D pair sums:
E_J = .01 sum_(component factor lists a,b) [prod_i (sum a_i)(sum b_i) - prod_i sum_(|p|,|k|,|p+k|<=J) a_i(p)b_i(k)].
Distinct 1D pairs counted with prefix sums. No J/2 overcount. Outward mpmath.iv intervals with 40 decimal places on coefficients to K=4096, converted from exact internal dyadics to floor/ceil integer intervals at scale 10^16, analytic rational Bessel tail outside K from G2711. Upper full mass minus lower retained mass gives strictly valid omission majorant. Total M=sum a_j <= .365462004914. E_47 <= .001998382549.

Tighten screened stability by combining R2+R3 from G2709 in SVT. Define H=STF(qq^T), L=|q|^2, q!=0, P_S,P_V orthogonal scalar/vector projectors on STF. U_s multiplier T_U = L/[3(1+L)]P_S + L/(4+3L)P_V has norm <=1/3. The J multiplier G_J (including 6,3 but not e^-2s) has scalar part 3 STF(nn^T) (q·J)/(1+L) and vector part 6 STF(q J_perp^T+J_perp q^T)/(4+3L). Its norm as map from J/sqrt L <=2sqrt2. Damped Green impulse derivative |g'_c(d)|<=1 by oscillator energy. For zero initial residual difference r,J,U,U_s, Y formula G2711 yields
||Delta R||_l1 <= integral_0^s [(6+6sqrt2)||Delta S||_l1+(sqrt24+2sqrt2)||Delta r||_l1] du.
The reference initial r_ref=r0-3 T_nn,0(1-cos(s sqrt L)); initial |T_nn,0|<=a_p a_k/2 for each polarized ordered pair, by real orthogonal reflection operator on E. Thus |r_ref|<=3.5 pair mass, actual |r|<=.5 mass, delta r<=4 mass, delta S<=2 mass. For omitted pairs of actual-minus-reference the same bound holds, giving physical W error <= (3/2)e^-2s*60 s E_J. At s<=.06:
| inclusive J | omitted pair upper | ideal physical W tail cap |
|---:|---:|---:|
|23|.010988684021|.059338893713|
|31|.005170399140|.027920155352|
|47|.001998382549|.010791265761|
|63|.001025272040|.005536469011|
|95|.000422083509|.002279250947|
|127|.000229401173|.001238766333|
|255|.000054682921|.000295287772|
Former G2712 J47 cap >47 (47.073...), factor >4360 improvement. This alone does not enclose prior FFT roundoff/time quadrature. It is no longer needed for the final certificate, which bypasses actual dynamic FFT entirely.

## 2714 [D] Time-even pair stress and fourth-order density difference, without dynamic numerical calculation

For each symmetrized ordered Fourier mode pair p,k (now physical q=p+k), joint mode frequencies sqrt3|p|, sqrt3|k|; define Omega=sqrt3(|p|+|k|). Weighted coefficient norms use mass a_p a_k. A bilinear symmetrized stress has derivative order n bounded by Omega^n times mass, by binomial Leibniz and unitarity on transverse joint (E,B). S_s(0)=0 (B0=0, E_s(0)=0), hence for actual minus conserved reference S_ref=S0:
||delta S(u)|| <= min(2,Omega^2 u^2/2) a_p a_k.
Polarization of Maxwell energy/momentum conservation holds pairwise for symmetrized ordered products; conservation identities verified independently in G2719. Delta r has zero r,r_s initial and solves delta r_ss+L delta r=-3 q^T delta S q. Hence |delta r(u)| <= 3 L integral_0^u (u-v) Omega^2 v^2/2 dv <= Omega^4 u^4/24 times mass (L<=Omega^2/3), also <=4 mass by G2713. This fourth-order estimate is pairwise, NOT an assertion that all-band unweighted fourth derivative exists.

To sum, shell the majorant via b=ceil sqrt(j_x^2+j_y^2+j_z^2), integer, on positive octant inside inclusive box J, use 1 or 2 symmetry weights, exact fixedpoint products, and accumulate upper masses H_b and lower total in-box mass. The denominator 10*SCALE^3 includes initial .1. Convolve integer H_b with itself exactly. For shell pair b+c, use Omega^2<=3(b+c)^2/4, L<=(b+c)^2/4. For missing pairs beyond box J mass <= M_upper^2-(in-box lower mass)^2, use uniform caps. No FFT in this step. From stability G2713, coefficients <14.49,7.73 for S,r respectively, integrated bounds min(2s,Omega^2 s^3/6), min(4s,Omega^4 s^5/120). Rational s<=t-1 and physical factor (3/2)/t^2 used. J128 all-band W difference caps .001853770528, .012507044097, .039424422233 for t=1.02,1.04,1.06. Already helpful for early times, insufficient at last time. These are not omitted-pair caps; they enclose the ENTIRE actual minus reference dynamic correction.

## 2715 [D/N] Directed local polynomial C_loc and numerator interval

Use frozen causal local E,B polynomial solutions on s<1/sqrt3, exact rational moments from cone2671_local_solid.py. For V=e^s U the Green coefficient series in G2671 applies to V, (-Delta)V, A V with corresponding moment hierarchies. Use degree 60 exact coefficients, Cauchy supremum on complex |s|=1 per component from G2671 (apply same bound to the shifted and spatial Laplacian hierarchy). The conservative caps are 2.434e10,7.620e11,2.334e12. For r=3/50 and cap B, neglected |V series|<=B r^61/(1-r), |V_s tail|<=B r^60(61-60r)/(1-r)^2. Horner with mpmath.iv outward arithmetic; t exact rational, s=log t interval. Use W_loc=(3/2)t^-2[-3 t^-2 S-(V_s/3-(-Delta)V+2AV/3)/t] and P=t^-3 V+9t^-4 S. Numerator norms ||P|| enclosed near .00445966882506887368, .01584267662256715506, .03128913096851489388. No use of previous numeric numerator or FFT. Local coefficients and tails directed, not merely high-precision agreement.

## 2716 [D/N] Directed finite reference sum, no SciPy Bessel or FFT reliance

Use J=64 inclusive initial-product box. Initial F,D transforms of G2710 from elementary sin/cos spherical Bessel recurrence with outward mpmath.iv, exact q=0 limits. All trig functions for reference r,J,U,U_s at each distinct integer sum of squares separately directed using 40-digit iv. Weights positive octant only for center diagonal (reflection symmetry). Array arithmetic uses binary64 outward nextafter at each addition, subtraction, multiplication (all 4 endpoints), reciprocal then multiplication, calibrated exact rational constants. Binary64 arithmetic relative error assumed round to nearest IEEE 754, subnormals covered by extra absolute allowance. Before each sum, err=4*eps*n^2*maxabs+1e-290 (eps=2^-52, n summands), conservative over gamma_n sumabs; inflate rounded sums outward. MP interval endpoints converted via exact internal dyadic rationals and nextafter. No numpy/libm trig or scipy FFT error assumption. The 3-component norm uses endpoint abs minima/maxima and 1e-16 absolute spare on squared norm before sqrt. Pnorm from G2715. Earlier conservative G2711 reference tail .005998826764 (J64) plus G2714 remainder certifies positivity at first two times only; later improved below.

## 2717 [D] Sharper reference Fourier tail

Use same 1D interval recurrence on p=4,5,6 through K=512, form F,D,qF directly (including sign cancellations in D), convert absolute values to exact fixedpoint integer bounds at scale 10^18, append analytic upper far tail from G2711. Tail product = upper product of full 1D l1 caps minus lower product of retained 1D l1 sums. Same R_ref-to-W multiplier as G2711, no sum overlap overcount. Caps at J32=.005432885711, J47=.001088693975, J64=.000334739109, J96=.000065274324, J128=.000020529780, J256=.000001333209. For final directed J64 sum use .000334739109 upper cap, not estimated convergence.

## 2718 [D] KEY: exact cancellation between U_s and momentum in the screened residual

For any actual-minus-reference source with zero initial r,J,U,U_s, define T_U as in G2713, and sector omega_lambda=sqrt(1+cL), c_S=1,c_V=3/2. J_s=3Sq+rq. The S contribution of G_J(3Sq) is EXACTLY 18 T_U S, as can be checked separately on scalar, vector, and TT (TT killed). This is a conservation identity with fixed signs; no fit. Since U_s=-18 integral_0^s exp(-s-u)[cos(omega_lambda d)-sin(omega_lambda d)/omega_lambda] S_lambda(u)du, d=s-u, combine R2+R3 before estimating:
R(s) = 18 sum_(lambda=S,V) T_U P_lambda integral_0^s [e^-2s-e^(-s-u)(cos(omega_lambda d)-sin(omega_lambda d)/omega_lambda)] delta S(u)du
 + 3 H/(1+L) integral_0^s [e^-2s-2e^(-s-u)cos(sqrt(1+L)d)] delta r(u)du.
Here T_U P_lambda multiplies delta S_lambda; H=STF(qq^T). The last term combines scalar r contribution from J and the integrated Y formula G2711 with r0=0. At q=0 residual identically zero. Crucially first kernel vanishes at d=0. Use energy bound on g'_lambda to give |first kernel|<=2, and direct triangle with factor exp(-s-u)<=1 gives <=2d+omega_lambda^2 d^2/2. The r kernel combined operator norm <=3 sqrt6 <7.35 uniformly. T_U has norm <=1/3 and same per-sector frequency bound; no multiplicity factor needed (orthogonal sectors). 18||T_U||<=6.

For each shell pair b+c as above, L_max=(b+c)^2/4, o2=3 L_max, w2=1+1.5 L_max, s<=t-1. S integral <= min(4s,o2*s^3/3,2s^2+w2*s^3/3,o2*(s^4/12+w2*s^5/120)) times pair mass. This follows from integrating the product min(2,2d+w2*d^2/2)*min(2,o2*u^2/2), choosing any of four positive upper products. r integral <=min(4s,o2^2*s^5/120) times mass. Missing shell-pair mass uses uniform 4s for both integrals. Sum with exact rational bounds, multiply by (3/2)/t^2*[6 S_integral+7.35 r_integral]. All-band physical W remainder:
| J shell | t=1.02 | t=1.04 | t=1.06 |
|---:|---:|---:|---:|
|64|.001357262020|.003111967376|.007443173283|
|128|.000366177603|.001671209830|.006793561659|
All upper bounds. This is the entire continuum dynamic correction beyond the reference, not the difference between two FFTs. The kernel cancellation is decisive. The analytic bound does not use derivative regularity beyond the already established convergence; absolute summability follows from per-pair uniform caps and M^2 finite.

## 2719 [N] Independent full-tensor ODE and polarized pair checks

100 random q, s and two time-even STF source tensors. Solve full 22D ODE (U,U_s,r,J; U zero initial) independently, reconstruct R1,R2,R3 and compare to kernel integral G2718 using direct quadratures. Max absolute 1.943e-15. 100 independent random p,k and transverse initial E vectors with complex Fourier Maxwell fields, check pair r_s=-q·J, J_s=3Tq with symmetrized product; max discrepancy 4.441e-15. Numerical controls only; algebra supplied above.

## 2720 [D/N] Finite-time continuum enclosures and three-sample separation

Combine G2715 local numerator and W_loc, G2716 interval finite reference sum J64, G2717 analytic infinite-reference tail and G2718 all-band dynamic remainder with shell J128. This encloses actual frozen continuum W(t) without any finite-band actual stress calculation or time quadrature. From reverse/forward triangle inequality, anchor norm interval [m,M] inflated by total error e gives [m-e,M+e]. Then D=||P||/(2||W||). Report OUTWARD coarse decimals below (fine reproducible intervals in log):
| t | anchor norm (approx) | reference tail upper | actual-reference remainder upper | continuum W norm enclosure | continuum D enclosure |
|---:|---:|---:|---:|---:|---:|
|1.02|.024378937915|.000334739109|.000366177603|[.0236780,.0250799]|[.088909,.094174]|
|1.04|.021962733097|.000334739109|.001671209830|[.0199567,.0239687]|[.330487,.396925]|
|1.06|.020171751004|.000334739109|.006793561659|[.0130434,.0273001]|[.573059,1.199420]|

All three denominator lower bounds strictly positive. Intervals for D disjoint and increasing at the three specified times. This establishes sampled-time ordering of the actual continuum dimensionless observable under the frozen model; not monotonicity or nonvanishing across a whole time interval, not a proof D(t=1.06)<1, not an observational physics comparison or physical scale. Earlier N96 values .091469272,.360700672,.775862930 lie inside these enclosures; no justification of their final digits from these broad bounds. New proofs from arithmetic/analytic controls under specified IEEE/iv assumptions, independent audit requested. No external scale or G inserted.

Next gates: tighten entire dynamic correction bound by expanding the conserved-reference source to exact second/fourth mode jets where summability permits, or directed retained-pair correction; obtain uniform-in-time positive lower bound and narrower D enclosures, then independent full metric/tidal observable/ray checks. Do not promote the SU3 comparator to gauge dynamics or change previous negative frozen pole gate.

## Reproduction / audit

New additive scripts and matching result files in research-notes. Run in order with Python, NumPy, SciPy, SymPy, mpmath. cone2713_pair_tail.py uses cone2708_anchor_bounds.py; cone2714_shell_remainder.py uses 2713; cone2715_local_interval.py uses cone2671_local_solid.py and 2713; cone2716_reference_interval.py uses 2713,2714,2715 and cone2708; cone2717_refined_reference_tail.py uses 2716,2713 and cone2708; cone2718_screen_cancellation.py uses 2714; cone2719_cancellation_control.py independent SciPy control; cone2720_final_weyl_intervals.py uses 2716,2717,2718. No hidden archived actual FFT dependency in final interval. Key independent checks: pairwise conservation, exact G2718 screen multiplier identity, shell summation and integer bounds, directed elementary/array interval arithmetic, Cauchy moment truncation, reproducible coarse interval margins.

SHA-256:
<pre>
c0c82d689d1b3464db9d1ecc0ce310a5dbded1022f42eff2311afbd12e9043f4  cone2713_pair_tail.py
382798708ae0d456ae173620c70960026e5c1b1dc8df6be8fd56c495b6978805  cone2713_pair_tail_results.txt
b2a5300d164a2296264f66b17c42da7e06e257c44bd0e618b854ae499ecc86ea  cone2714_shell_remainder.py
7215774da2f1d298836a2a5242d8c5f23b1f970cdab21158f0a443ce34f980ee  cone2714_shell_remainder_results.txt
72a817418029e00e210431a47ba468c520c155e23ed14c967ad632e5b7926c8c  cone2715_local_interval.py
6d60f0dcf7eda73efd64f049183b2298b29135a7074458c858642d47a8d52114  cone2715_local_interval_results.txt
7b2df6b9fe7516fd466def1f48cf6bdd43e19f7a5266ad0dabfed0184cd82ada  cone2716_reference_interval.py
9fb9369f41311fe9b1463318689e950a597fd081d7c44f15840774293def6c05  cone2716_reference_interval_results.txt
bb4b0301a07e7fd5afe0167088438f8c81e0d5e496ff53c0f69fd0392c613cae  cone2717_refined_reference_tail.py
4ee1591255ec8c89fa5b9ba9a65219624f64804192786021219e8c61efb39072  cone2717_refined_reference_tail_results.txt
d804c87136628a89220b1ad2f0a6197a652da28b76be0b24347d9ea41115b1bc  cone2718_screen_cancellation.py
9801903753af53af7fa310e2ba00bd82e15c4a4250cf34a0f4df77bcc3d3f732  cone2718_screen_cancellation_results.txt
777da5bef9aca0fda0b6b2e5c5ee24712e12ede60cde7371cfc1eb43bf323d85  cone2719_cancellation_control.py
308f9685e880d1cb50b0690a4857516f775a4d754815ffe24009ef7465f378c2  cone2719_cancellation_control_results.txt
90b941817ef0faee8a969b63a27db29c928850204dafc7f3a413ac6dc142b166  cone2720_final_weyl_intervals.py
fe15d3e6856925325e7192baea13c5cefec56a03ac26892423b3e53e5f9a332b  cone2720_final_weyl_intervals_results.txt
</pre>
