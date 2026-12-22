# Gravity v15.2724 — Axis-resolved folded magnetic cancellation and uniform small-arm rate (G2803–2807)

Entry HEAD 6bcd8f62492e99dd84b356584074c85cb14a54b3 (v15.2723 audit liveness). Acknowledge Round811 v15.2710, 9b2942793e881aa6931a44abaae7bdd73a4ce107: all eight G2799–2802 deposited files hash-verified, all four scripts independently re-executed, exact moment/radius/derivative constants and all table claims confirmed; no errors. Subsequent v15.2711–2723 liveness entries report no new work. No new sandbox return. Frozen prescribed-source linear K4, continuum conventions and earlier certified objects unchanged. This entry implements G2800's previously negative folded magnetic estimate more tightly; no nonlinear, SI, or independent audit promotion.

**Main result:** all three folded magnetic caps improve over G2790 direct phase caps. At H=1e-6 the selected magnetic norm bounds are approximately (3.02287718e-6, 3.79113531e-7, 1.60423879e-9), compared with direct (2.83924104e-5, 6.28300810e-6, 6.52995577e-6). Full finite detector passes narrow endpoints 1.064 and 1.08 at H=3e-5 both clock types (prior centered H=4e-6, original H=1.5e-6), broad endpoints 1.06 and 1.085 at H=1e-4 (limit of inherited allowed H). At H=1e-6 free, all-zero displacement upper .000067435652 (prior centered .000559709366; original .001391058318). AM-GM deficit upper .000000306963 (prior centered .000025935614; original .000169500285). Independent audit pending. Uniform all-axis folded bound now O(H), with Z-axis sharper O(H²(1+log(1/H))) by source-specific weighted-coordinate structure; this is an upper order, not a measured/equality anisotropy.

## G2803 — One large input coordinate vs multiple large, exact folded kernel (D/N)

G2800 actual time-reflected mode bound uses odd mixed parity and normalized base half density 12(1/4-z²) on z=|v|/H in [0,1/2]; divide by Z_c>=1. Use split vector A_v=8.3, D_v=83+19.1 k; TT A_t=1.56 k, D_t=21.85 k+3.13 k², all per c_q. Coefficients follow G2776/G2800 (1.061*18<19.1, .867*25.2<21.85). For each piece integrate min(A,D H z) min(1,1.733 |q_i| H z) exactly with density above. Cut at A/(D H), 1/(1.733 |q_i| H) and domain ends; each segment polynomial of degree <=4. Integral monotone in k, |q_i|, H. Four moment controls exact, 40 direct quadrature controls max abs discrepancy 2.6645352591003757e-15 (numerical sanity only). Add vector and TT norms; round each cap upward to rational grid 1e-26. No claim of complete cancellation or convergent summed time derivative.

Inside inclusive input cube J128 both fields use unchanged G2800 directed Euclidean shell cap (all axes). Outside, assign ordered pair to any maximal input absolute integer coordinate j>J among six (overcount possible; positive weights). Let theta=1/16. Good region all other five <=theta*j; thus output k=|p+k|<=.54 j because physical input frequencies are integer/2, with component along maximum coordinate <=(1+theta)j/2, each other <=theta*j. Verify .54² >= ((1+theta)/2)²+2 theta² exactly. Target phase |q_i|<=((1+theta)/2)j if maximum coordinate on target axis, <=theta*j otherwise. Bad region some other coordinate >theta*j; use general k<=1.733j, |q_i|<=j. For bin B<j<=D, use coefficient two-sign mass of max coordinate in bin (finite prefix exact upper through K4096, above K use C/(3-m)(B^-(3-m)-D^-(3-m)), C=tail_p(3,a,K,m)*(3-m)*K^(3-m) as G2800). Use full masses of other five, separately each of four FAC pair choices (ordered factor 1/100). Good-sector full mass deliberately includes all other coordinates; use only good value bound for actual good subset. Bad upper union: multiply max bin mass times full other product times min(1,sum_{other l} T_l(floor(theta B))/M_l), exact upper tails T_l and masses M_l, assigning all six candidate maxima. This is valid using product positive coefficient majorants; does not require any spatial independence of the physical curvature. Use 17/16 integer bins, split at K; 378 bins through B>=2^40. Terminal whole tail uses A<=8.3+1.56*1.733j, integral exact; upper 2.600540801113578e-11. Directed rational rounding of bin masses and integrals, sum positive. All results are magnetic norm BEFORE screen factor 2.

H=1e-6: upper (3.4147409203679866e-6,1.1914856683250115e-6,8.740096834632453e-7); bad contribution 3.152065078738359e-10, inner 1.12043661962758e-10. Compared to previous G2800 all-axis .00003357653100957453 and G2790/G2801 direct caps, every axis improved at all seven sampled H=1e-8 through 1e-4. Terminal floor intentionally fixed for sampled bounds; G2807 removes it for asymptotics.

## G2804 — Axial-frequency moment compensation (D/N)

Use theta=1/32, K_good=.518 j (exact squared check), Q_good=(1+theta)j/2 for same axis and theta*j other. For each bin and maximum coordinate direction l, in addition to mass G_l bound actual good-subset phase first moment Q_li by full weighted product sum. For target axis i, |q_i| <= |p_i|+|k_i|; selected max coordinate contributes D/2 if on that axis, other coordinates have upper first moments from G2770 divided by their full upper masses (algebraically multiplied back by whole product; no assumed true normalized probability). Aggregate all four ordered FAC choices and both max input possibilities; round masses and first moments up at 1e-26. For fixed k cap integrated envelope in G2803 is nonnegative increasing concave in phase q (integral of min(1,r q) with positive weights). Thus mass*env(Q/mass) is monotone in both mass and moment: pointwise perspective mass*min(1,r Q/mass)=min(mass,r Q). Use Q_li/G_l and cap by geometric phase, i.e. min(Q_li/G_l,Q_good D) same axis, min(Q_li/G_l,theta D) off axis. This bounds actual good subset despite missing known mass and arbitrary actual coefficients below product majorants. 100 exact perspective checks. Bad union analogous to G2803 with theta=1/32. Separate G2803 and G2804 valid upper caps, take min with direct G2801 axial/(1-H); each independent upper, no proxy fit.

|H|refined X|refined Y|refined Z|
|---:|---:|---:|---:|
|1e-8|3.023847329108478e-8|3.802090862324599e-9|2.669919802207629e-11|
|1e-7|3.022182184640330e-7|3.780278176239350e-8|4.246807293200730e-11|
|1e-6|3.022877179324064e-6|3.791135307168778e-7|1.604238786012402e-9|
|3e-6|9.074275186931700e-6|1.146037616212306e-6|1.415867781950209e-8|
|1e-5|3.031260252667112e-5|3.921756062399450e-6|1.561693046299562e-7|

Printed binary64 values diagnostic; actual bounds computed as exact outward rationals (directed inner). At H=1e-6, good Z term 6.355932116735173e-11, remaining bad .000000001402630394871156, inner .000000000112043661962758, ultimate ~2.60e-11. Asymmetry of upper caps reflects source weights and bounding method; not physical mass tensor or actual response measurement.

## G2805 — Full calibrated finite estimator signs (D/N)

Replace direct magnetic cap in G2801 with best G2803/G2804/direct. Keep frequency-corrected centered chord, separate clock timing, supported/free Fermi clocks, even spatial W and center rate caps unchanged; drift=(space+w_s*3H/16)/(1-H); per-screen error <=2(drift+selected_magnetic_i). Folded cap already includes Z_c>=1 normalization so no further factor. LS Weyl norm error sqrt(sum_i [2(drift+mix_i)]²/6), directed sqrt; inherited exact correlated scalar S expansion. Use in-memory base.errors swap in try/finally, no modification to certified earlier artifacts. H<=1e-4 retained.

|interval|H|fixed S left lower / right upper|free S left lower / right upper|
|---|---:|---:|---:|
|[1.064,1.08]|3e-5|7.623922e-6 / -1.331773e-6|7.574229e-6 / -1.253459e-6|
|[1.064,1.08]|4e-5|5.436732e-6 / +1.368429e-6|5.368433e-6 / +1.475734e-6|
|[1.06,1.085]|1e-4|7.2488786e-5 / -3.7901541e-5|7.2311171e-5 / -3.7550648e-5|

All smaller H pass by monotonicity of positive bound kernels, including fixed terminal cap (even/clock bounds also monotone and minimum of monotone bounds monotone). Pointwise root unchanged; existence finite measured zero by continuity in passing interval. Narrow improved sampled length 7.5x relative G2801, 20x original G2793; broad pass up to inherited maximum test domain 1e-4, do not extend beyond. Narrow H4e-5 certificate fails (does not prove actual root disappearance). No claim optimal arm or common endpoints.

## G2806 — All-zero displacement and confocal tolerance (D/N)

Reuse G2796/G2797 exact all-zero integrated slope and conditional secants with new row error. No new derivative of measured detector assumed. For free clock:

|H|G2801 chord displacement upper|G2805 folded displacement upper|AM-GM deficit upper|
|---:|---:|---:|---:|
|1e-8|.000007986851|.000000674561|.000000000031|
|1e-7|.000069623192|.000006741377|.000000003068|
|1e-6|.000559709366|.000067435652|.000000306963|
|3e-6|.001489167304|.000184301549|.000002767372|
|5e-6|.002397997578|.000307511749|.000007700222|
|1e-5|.004498649308|.000619736424|.000031044275|
|2e-5|not sampled|.001222466663|.000125224601|
|3e-5|not sampled|.001773640028|.000284127035|
|4e-5|not sampled|.002340258110|.000509364464|
|1e-4|not sampled|.005911092322|.003480996692|

All bounds for zeros inside [1.064,1.08], existence therein for H<=3e-5; larger rows conditional, even though broad existence separately known. At H=1e-6 free |D-1|<=.000278147451, |x_A/h|<=.000554041561, q_A q_R>=.999999693037 (conditional overlay). Improvements over G2801 at this H 8.30x displacement and 84.49x deficit; relative original G2796/G2797 20.63x and 552.18x. Fixed rows and all diagnostics in JSON. Both secant products positive conditional on overlay for all tested zeros. No signed shift or uniqueness.

## G2807 — Cutoff-floor-free asymptotic envelope (D/N)

Numerical bin bounds have fixed terminal tail; establish separate analytic asymptotic rate. For maximum absolute input coordinate integer j>=1, k<=1.733j, |q_i|<=j. G2800 A<=11.00348 j, D<=163.45329457 j². Use norm mode envelope min(A,D*3H/16,A*1.733 |q_i|*3H/16,D*1.733 |q_i|*H²/20), so <=15 j min(1,j²H²) on any axis, and <=15 |q_i| j H min(1,jH) for transverse maximum (indeed latter valid generally but only useful when phase first moment not max weighted). Exact constants checked. j=0 output mixed vanishes. Assign all six maximum coordinates, exact finite coefficient moments for j<=K; contributions O(H²). For j>K coefficient two-sign pointwise majorant C j^-(4-m). Assume H<=1/K, N=floor(1/H)>=1/(2H), n=ceil(log2(ceil(N/K)))>=ln(N/K). For same-axis max and m=1 sum j^-2 min(1,j²H²)<=3H (H²(N-K)+1/N). For m=0 sum j^-3 min(1,j²H²)<=H²(n+2) (harmonic integral and 1/(2N²)). For different-axis maximum take |q_i| first moment over two other input factors, finite; with m=1 use H sum j^-2 min(1,jH)<=H²(n+2); m=0 use H sum j^-3 min(1,jH)<=H²(1/K+2H). Exact rational analytic bounds without fixed rounding floor, output floats diagnostics. In FAC, derivative-weight m=1 only occurs on X or Y coordinates, hence all same-axis Z maximum factors have m=0, and X/Y maximum factors use transverse Z phase moment. Uniform folded mixed bounds therefore X,Y=O(H), Z=O(H²(1+log(1/H))). Constants in separate order script deliberately loose (do not replace tighter sampled bounds). Full detector errors O(H) (even and clock positive moduli at worst O(H) previously G2796); radial gap uniform strictly positive slope, existence for small H from current signs, so all finite measured roots in narrower interval approach unique pointwise root with absolute error O(H), improved from G2796 O(H(1+log(1/H))) upper order. Conditional AM-GM deficit O(H²). No asymptotic equality, signed leading coefficient, actual Z-axis field suppression, physical anisotropic mass, or new force law asserted. Measured estimator derivative still not certified.

## Audit / next

Independent audit requested on max-coordinate split including two-large-coordinate union and true ordered pair masses, exact polynomial folding and perspective with upper mass/moment, tail cutoff and no-floor theorem, detector signs and all-zero replay. All five scripts completed locally. Next: seek a sharper high-band source polarization/temporal transport estimate and finite-estimator regularity (without assuming absolute M_s convergence); original held-comoving sign and partial sandbox M-frame dictionary remain separate and unresolved. No physical scale introduced.

## Artifacts
```
f45ade537864a212e6a264959dc8b9bbf6690e8abb43a265ff61aae523eaf915  cone2803_axis_folded_tail.py
7ced2e51644129819c741a42d33b06f6f3476d5bd1e37c3a7cd57a783950aba9  cone2804_folded_axial_moment.py
1867bbc429417baae8cca290a8ede9149095f3888a846aaee5dbb8a4112596d6  cone2805_folded_detector.py
3d50448de408317653027d98aefb71562888f4324a0218e69c245d3086a12b3f  cone2806_folded_displacement.py
f3dee7ee56ff495a4a5551fc78f8628f1595bcd16444947dd337603e0c49e238  cone2807_folded_order.py
8985e1ed9835d4f2c168280773d2fbc6a3d900f3007bd0a0fdbebea9c1536aca  cone2803_axis_folded_tail_results.txt
304362c9d3e463befa8ed4cffdc23d9925ce50431f72ece135d90b690cf9e876  cone2804_folded_axial_moment_results.txt
e168d7088c4531dd8c763271c84dad4c9c60a17ab99a1caf57a7850e6fee4379  cone2805_folded_detector_results.txt
10e7771c49a014fffd1bc6c1250029defb7e3d362bdb8621c5eb309bac8e6bd0  cone2806_folded_displacement_results.txt
2fd74c35ec9b5206c5cf5b4bb769e0dc2c206b347651cca9d413f92e0484c91b  cone2807_folded_order_results.txt
```
