# Cone Derivation Ledger v15.2894 — Gravity: spectral target cover and tangent secant norm (G2939–2948)

2026-12-28. Additive continuation from Gravity v15.2889 (6584db9). External Audit Round 826 v15.2890 (c6c46cd) independently reproduced and confirmed G2932–2938 with zero mathematical errors; noted a presentation-only concern about the example strain value. Retain the distinction: dimensionless curvature rank/conditioning is not measured strain detectability, and no illustrative strain scale is chosen in this entry. Latest audit liveness v15.2893 (94b1565) checked before drafting; use next genuinely free ledger version after fresh HEAD check. New gates require independent audit.

Scope unchanged: ideal four-plane curvature response, three cyclic and 45-degree rolled x plane, signed ray heights, fixed shared calibrated reference quotient, synchronized common clock, complex TT amplitudes, same normalized h=.5,L=5. No physical detector noise model, no new interaction or determination of G.

## G2939 — Stronger spectral lower enclosure and target-floor acceptance

Use the exact same integer polynomial chart P=64 D^4 C from G2919, with two charts covering compact secants including diagonal and antipodal boundaries, D=1+x²+y²+z². Generated table SHA256 matches G2924 (6441d819d12254513618fb49adf6897fcc37f4e80ce0b99e022dd2b12e7f3054). Reuse G2928 polynomial dyadic restriction, tail-to-error bookkeeping, proposed Q,T and symmetric residual enclosure: ||Sym(Q^T P T)-I|| <= err. For err<1, T invertible and ||P x|| >= (1-err)||x||/(||Q||_2 ||T||_2).

Unlike previous Frobenius penalty, enclose ||A||_2 for A=Q,T using an entrywise nonnegative symmetric bound H_ij >= |(A^T A)_ij|. Compute guarded dot magnitude and absolute product sum; eps=2^-40 exceeds gamma_{2R+O(1)} for R<=8; additive eps covers absolute subnormal issue. H diagonal trace is one upper bound. For any positive vector v, max_i (Hv)_i/v_i is another upper bound on spectral norm of A^T A, via entrywise absolute domination and positive similarity row sums; use 5 power updates ONLY as proposals, with outward guard on each computed ratio, and minimum of certified bounds. Square root with outward guard gives specupper(A). No asserted floating orthogonality, SVD, or convergence. QR only proposes exact binary64 Q,T; all tested bounds recomputed. IEEE754 RN, no FMA contraction, finite arithmetic as prior, dot sizes <=8. QR pivot norm >1e-15; only four columns, root coefficient bound and dyadic shifts ensure finite arithmetic, including conservative powers even at worst pivot floor. Subtraction 1-err with err<1 exact under Sterbenz when err>=.5, otherwise relative error covered by guard. Norm denominator 64 Dmax^4 specupper(Q) specupper(T) outward. Same guarded residual proof as G2928. Acceptance requires computed lower >= fixed target, not merely rank positivity. If degree2 enclosure fails target, try degree4/full when useful. Active low degrees indexed explicitly, identical polynomial terms; linear split score with width ratio 16 instead of 4 is heuristic partition only. Dyadic coverage unaffected. Target 0.0001.

Root pass: 128 tasks, cap30000, maxdepth62. 1,189,613 tests, 594,826 accepted leaves. Exact certified fraction 133267834863/137438953472 (~.9696511178), 89 open frontier boxes all chart2, 9 cap-limited tasks. Reported covered lower .00010003407651602989. Not global at this stage.

## G2940 — Full-stack tangent angular moment

For centered full one-plane first-moment coefficient matrix R(k), squared Frobenius TT gain V=trace(W R G R^T). Let L_j be infinitesimal Cartesian-axis simultaneous direction and TT tensor rotation (G2932/35). Along secant arc q=m cross d, q dot k=0, so use only tangent-axis rotations, not arbitrary polarization rotation about k. Squared Frobenius maximum for tangent-axis unit q is at most sum_j ||L_j S||_F² - ||sum_j k_j L_j S||_F². This is trace of the derivative Gram restricted by I-kk^T, by Cauchy-Schwarz on two orthonormal tangent axes. Rotation about k changes plus/cross amplitudes by twice the angle, giving ||sum_j k_j L_j S||_F²=4V; the polynomial identity is also checked exactly with STF contraction. Thus subtract exact 4V from angular trace, not a numerical cancellation.

Rather than sum independent plane maxima, add rotated polynomial traces for all four planes /3 (same full quotient /sqrt3). 45-degree roll intermediate algebraic coefficients handled by exact rational sqrt2 enclosure if needed; in these reduced trace polynomials sqrt2 parts cancel entirely (zero slack). Two-chart rational Bernstein proof for stacked V and tangent derivative trace: degree (20,20), four accepted boxes each per hemisphere, depth2, zero unresolved. Strict uniform bounds M=61/20=3.05, J=63/10=6.3 respectively for full first-moment stack and unit tangent-axis angular derivative Frobenius norms. Numerical proposal maxima 2.8429343, 5.9150527 are lower estimates of true suprema only. Exact certificates establish upper bounds.

## G2941 — Target cover continuation, first resume

Reconstruct each of 89 exact dyadic frontier boxes from root. Split into 8 extra boxes by longest dimension, total712 tasks, cap30000, maxdepth62. 450,993 tests and 225,825 accepted leaves. Newly covered 4107490821/137438953472; remainder 15906947/34359738368 (~.0004629531), 55 boxes across five cap-limited tasks. Reproducer includes G2939 solver without duplication. An initial compile attempt failed because the base Node had no chart member; corrected by storing chart labels externally, with no numerical solver changes. Successful output only used. Covered lower .00010001986759124435.

## G2942 — Parallelogram identity eliminates arbitrary angular split

Let A=S1(k_+,p_+,q), B=S1(k_-,p_-,q) be full weighted first-moment matrices along the mirrored frame rotations ±alpha. Write U=(A+B)/2, V=(A-B)/(2 sin alpha). Exact parallelogram identity ||U||_F²+sin²(alpha)||V||_F²=(||A||_F²+||B||_F²)/2. Therefore ||[U,V]||_2² <= ||[U,V]||_F² <= M²+cos²(alpha)||V||_F². By arc integration ||V||_F <= J alpha/sin(alpha), and alpha cot(alpha)<=1 for alpha in [0,pi/2] (tan alpha>=alpha; limits included). Consequently **||[U,V]||_2 < sqrt(M²+J²)<7**: exact slack 49-M²-J²=3/400. This replaces G2936's 10.6 and its empirical choice of an angular split with uniform geometric relation. The orthogonal even and odd normalized blocks trade off across the secant. No source phase floor.

Also sharpen fixed static compression norm: exact squared row weights G2859, rolled even divided by 2, satisfy min(gA/2,gB)>1/31²; weighted pair epsilon0 >= gamma||y||/31. Therefore full centered perturbation <=(7|omega|+129600 omega²)||y||, unchanged quadratic remainder from G2936. With already audited gamma=1/40000, halfwidth 5.7e-8 retains .504717872704, independent of new static cover. For gamma=1/10000, initially proposed 2.3e-7 misses half retention (loss .5012253104); use exact tested 2.28e-7 instead (loss .496848509184); conditional until full target cover. At 4.5e-7 retains positive .01536436. Exact Fraction arithmetic; no physical signal strength.

## G2943–2945 — Two further frontier resumes and independent norm replay

G2943: 55 boxes to 440 tasks, cap60000, 603240 tests/301808 leaves, remainder 245652795/17592186044416 (~1.39637e-5), 64 frontier boxes, min .00010000862486330787. G2945: 64 boxes to512 tasks, cap100000, 539410 tests/269936 leaves, remainder 1996863793/2251799813685248 (~8.86786e-7), 50 frontier boxes, min .00010000143940158163. All unfinished tasks are cap-limited, no depth-cap failures. Frontier confined chart2 close to c=1, enclosing previous numerical bottleneck. No claim of rank failure.

G2944 independent finite test: 80 seeded 4x4 and 8x4 dyadic matrices with scales spanning many orders, near-dependent and rank-deficient columns. Output exact binary64 hexadecimal matrix and specupper. Python Fraction reconstructs each A and bound, verifies positive definite b²I-A^T A by exact Schur complement (strict positive pivots); all80 pass. Empirical upper/numerical norm ratio max1.090326 for norm>2^-10 (not uniform bound). General spectral enclosure proof remains Gram/Collatz reasoning above.

## G2946–2948 — Exact completed stronger global certificate

G2947: 50 boxes to400 tasks cap150000, tests491661, leaves246025, remaining 12981049/9007199254740992 (~1.44119e-9), final11 boxes in one cap-limited task. Min .00010000006371700502. G2948: 11 boxes to176 tasks cap200000, tests70324, leaves35250, ZERO unresolved boxes, min .00010000034258089398.

Independent exact rational accounting script verifies every frontier dyadic grid and depth, within chart, disjoint interiors, each later box contained in exactly one prior box, matching leaf volumes for each stage. Each C++ resume asserts exact reconstruction. All partial covers + last pass exactly 1, not numerical rounding. No maxdepth62 failures. Totals 3,345,241 rank tests, 1,673,670 accepted leaves, smallest reported guarded local lower .00010000006371700502 (strictly above 1/10000 even allowing display rounding). Hence gamma=1/10000 **global 4x previous audited floor**, pending external audit of new spectral guards and full production cover. Includes c=0 and c=1. Prior numerical smallest ~.001048217 remains upper bound on true minimum, not certified lower. This proof has smaller number of tested boxes than previous global rank cover (3,809,018), despite stronger requirement; changes to heuristic subdivisions and spectral denominator mean this is not a controlled performance comparison.

Full quotient: with g=gamma/31=1/310000, 
  epsilon_omega >= [1 - 2,170,000 |omega| - 40,176,000,000 omega²] epsilon0
for distinct static states. Thus for |omega|<=2.28e-7 retain >=.503151490816 of static pair difference, 6.333333x previous 3.6e-8 and 253.333333x initial G2931 9e-10 sufficient half-retention width. This is all-source, same model and full measured weighted quotient, not an optimal bandwidth estimate. Even at 4.5e-7 positive lower bound; no real strain/DC detectability inference. Audit Round826 presentation recommendation accepted: no example strain value here.

**Next:** use new spectral enclosure directly on the weighted compact chart (incorporate distinct raw row weights before validating), and test target-specific nonuniform conditioning over angular separation / diagonal collar. Longer-term: mechanical support, physical readout and matched straight-path comparison. Before any detector performance claim, explicitly derive noise-calibrated response. Request independent audit of G2939–2948; earlier G2932–2938 already cleared by Round826.

## Reproduction

Python3 SymPy NumPy, OPENBLAS_NUM_THREADS=1. C++17 OpenMP, g++ -O3 -ffp-contract=off -fno-fast-math; IEEE754 round-to-nearest. Regenerate coefficient table via cone2919_polynomial_chart.py (hash above). No executable binaries or generated chart coefficients committed. Compile cone2939_target_spectral.cpp and cone2941_resume_target.cpp with same flags; run with OMP_NUM_THREADS=9 (number of threads only affects stderr order), stdout files:
```
./cone2939_target_spectral 30000 6 62 0.0001 16 > cone2939_target_spectral_results.txt
./cone2941_resume_target 30000 3 62 cone2939_target_spectral_results.txt 0.0001 16 > cone2941_resume_target_results.txt
./cone2941_resume_target 60000 3 62 cone2941_resume_target_results.txt 0.0001 16 > cone2943_resume2_results.txt
./cone2941_resume_target 100000 3 62 cone2943_resume2_results.txt 0.0001 16 > cone2945_resume3_results.txt
./cone2941_resume_target 150000 3 62 cone2945_resume3_results.txt 0.0001 16 > cone2947_resume4_results.txt
./cone2941_resume_target 200000 4 62 cone2947_resume4_results.txt 0.0001 16 > cone2948_resume5_results.txt
python cone2946_target_summary.py > cone2946_target_summary_results.txt
python cone2940_tangent_moment.py > cone2940_tangent_moment_results.txt
python cone2942_secant_norm.py > cone2942_secant_norm_results.txt
# compile replay with same g++ flags
./cone2944_spectral_replay > cone2944_spectral_replay_payload.txt
python cone2944_spectral_replay.py > cone2944_spectral_replay_results.txt
```
SHA256:
b7c987e6b9795c7c01e32e7c9dfd22378edaeb90444414443d0d69b8e4c6692c  cone2939_target_spectral.cpp
aa690a245278c8272238ea57f6f70dae9ae9faf7812df38c84a1a42f9f89ca9d  cone2939_target_spectral_results.txt
45938ed8926379fa3634d75dafd36bd3780fa5b208700d2d40877c92b05a5d41  cone2940_tangent_moment.py
c9561549bff83ea56e683f68d3843e3922650aff6a3888693175105c951c07e4  cone2940_tangent_moment_results.txt
92ddd5c61cdeda232460f33e3a683601ec3b2d999dadf74976db8ecd7e4ddab2  cone2941_resume_target.cpp
922f7ebf15ab262898ffb4d336ed4f37f2ba36895b31a55f4a89a57f0889df46  cone2941_resume_target_results.txt
a526082ff9b7d5319757add588f1d03826426b3a798eb6ac1310636a282560b1  cone2942_secant_norm.py
5493916d4c930e155959906906d13c3ad9bd16dd5cd97f0d680efc3079b1997f  cone2942_secant_norm_results.txt
e73e2ae5bd08610ce3b189392b0bcc0ee5246263780da230b6d9b1d8f5f5cb0e  cone2943_resume2_results.txt
6194576bb9794339e49606af4c1fcd31c2c619653c492f5ca2bbc1c44ddc0b0a  cone2944_spectral_replay.cpp
ca29dbb2678598167896ad4a1d4c39944ae93689d81957b92d562de97f5e0627  cone2944_spectral_replay.py
1a12d088b93880742addf02f665a2cf8f047446dfacbac85e6167e6a6ffa36e0  cone2944_spectral_replay_payload.txt
151ff3c5dfe3d9ac4fd3269c52ab3b52ea5e54bfea93a4c98183953f23d25076  cone2944_spectral_replay_results.txt
193ed7a6a77434aeb7d312b05496f2e16cb63e6d4e668b04cd2a676728ae36f1  cone2945_resume3_results.txt
b8a323ad0cc8e9773908e08330f98db36fc7342a649ee171c56105f86e6f1ab9  cone2946_target_summary.py
ecaad6e61b6fbb43bb59d016681bf37f402674dca3fada40e63c05b45af21bf7  cone2946_target_summary_results.txt
23a65f1a89ed44d9397d66e7c7deb96e5c2d5e6445cf01fe1349178b32140786  cone2947_resume4_results.txt
b387c2d6d5528ba6944a183e1944eda17b1dde18d63b43cae3cfeb8d50f1f8d3  cone2948_resume5_results.txt
