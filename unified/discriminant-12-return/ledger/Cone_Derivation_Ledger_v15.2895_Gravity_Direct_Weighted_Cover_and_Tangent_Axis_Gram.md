# Cone Derivation Ledger v15.2895 — Gravity: direct weighted compact cover and tangent-axis Gram bound (G2949–2958)

2026-12-28. Additive continuation from v15.2894 (a89da03). Latest external audit remains Round 826 v15.2890, cleared G2932–2938; G2939–2948 still awaiting audit (checked live before writing). New results inherit compact secant chart, interval arithmetic and ideal detector hypotheses, and require independent audit. Same three cyclic and rolled fourth plane, signed rays and shared calibrated nuisance quotient, full stack divided by sqrt3, complex TT curvature states, common time reference 12. No apparatus noise, strain sensitivity, mechanical response or determination of G inferred.

## G2949 — Direct weighted polynomial chart

Previously certified raw compact C, then applied the worst row factor 1/31. Instead certify the weighted static compact matrix itself. The full whitened projected static norm equals norm of diag(w) C y exactly, because even and odd static contrast vectors are orthogonal within each plane and all planes stack orthogonally. Actual squared factors from G2859 (including normalization by /sqrt3 and raw contrast factor 12):
  a=14648519/6953463036, b=2357973/285047695,
  w²=(a,b,a,b,a,b,a/2,b).
The /2 accounts for the raw rolled even row scaled by sqrt2. Take exact dyadic lower factors with numerators (3007,5960,3007,5960,3007,5960,2126,5960) and denominator 65536. Verify each factor squared strictly below its actual square, next dyadic strictly above; max relative squared loss <.000912. Thus norm of weighted dyadic C y <= actual full whitened static norm, uniformly, no approximate irrational weight used in proof.

Multiply each exact integer coefficient of P=64 D^4 C by its corresponding row numerator, assert signed product exact binary64 integer (<2^53), and scale by 2^-16 exactly. Same rational denominator 64 D^4, no additional denominator penalty. Reuse G2939 spectral target solver, symmetric residual, guarded Gram norm and dyadic polynomial restriction; no solver changes. Weighted root and resume are in one reproducer using same exact table hash (6441d819d12254513618fb49adf6897fcc37f4e80ce0b99e022dd2b12e7f3054). The target 1e-5 is actually binary64 slightly above exact rational 1/100000; accepted local guarded bounds are strictly above rational target by margin verified in final accounting. Run with finite IEEE754 round-to-nearest, no FMA contraction/fast math, same guards as prior. Root 128 tasks cap30000 maxdepth62, 1,190,499 tests, 595,262 leaves, exact covered 2059414829/2147483648 (~.95898976037). 103 frontier boxes, all chart2, eleven cap-limited tasks. Not global yet.

## G2950 — Exact rational upper witness for the BEST possible global floor

Numerical optimizer proposed a point near diagonal chart2 (previous G2930 weak region) and right singular vector using actual weights. Convert to exact dyadic chart point and rational amplitude vector, evaluate the exact integer chart polynomial with Fraction and divide by exact 64 D^4. Verify squared weighted Rayleigh quotient using ACTUAL rational squared weights (not dyadic underweights). For chart2 t=1 point
  (1127383/16777216, -791479/8388608, -11979235/16777216, 1)
and y=(833853089/1073741824, 644145705/1073741824, -34123707/536870912, 195010595/1073741824),
exact ||W C y||²/||y||² < (91609/1000000000)². Displayed squared ratio 8.391978910486281e-9; strict upper for inf of sigma_min of actual weighted compact C is 9.1609e-5. Independently also at same first three coordinates with t=16777215/16777216<1 (distinct physical directions), new rational y in capture, same strict upper. This is a rational witness, not numerical optimization claim or proof of exact optimum. Candidate optimizer sigma ~9.16077448e-5 only a proposal; exact witness establishes upper limit. Contrast with certified lower 1e-5 after G2958, a bracket of factor9.1609.

## G2951 — First weighted frontier resume

Reconstruct 103 dyadic boxes exactly; split each longest-axis three additional levels, 824 tasks cap40000. Tests813032, accepted406877. Newly covered 21821141433/549755813888, remainder 724476231/549755813888 (~.0013178146), 102 frontier boxes, all eight unfinished tasks cap-limited. Reported local minimum lower 1.0000238444768383e-5. Not global yet.

## G2952 — Tangent derivative Gram spectral bound

G2940 bounded tangent rotation via trace of derivative Gram. Instead construct actual axis Gram A(k), a 3x3 real PSD matrix: A_ij = Frobenius inner product of centered first-moment L_i S and L_j S, simultaneous direction and TT frame rotations. Each entry exact using polarization identity for trace(W L G L^T). Stack all four plane contributions in lab coordinates: (sum_R R A_local(R^T k) R^T)/3, since lab rotation-axis vector transforms to R^T q. Let P=I-kk^T and B=P A P; PSD rank<=2 on unit sphere, and ||L_q S||_F²=q^T B q for unit tangent q. Thus use its largest eigenvalue, not total trace. Build exact polys tr B and e2=sum of 2x2 principal minors (product of the two tangent eigenvalues, including zero possible). For lambda=26²/5², require 2lambda-tr B>0 and lambda²-lambda tr B+e2>0; positive sum/product of shifted two real eigenvalues imply both <lambda. No eigenvalue computation needed in certificate. If coefficients involve sqrt2, enclose by rational 1414213562373095/10^15 plus/minus 10^-14 (exact squared comparison), subtract sum absolute irrational coefficient uncertainties to make rational lower polynomial on sphere. Same spherical chart denominator clearing and exact integer Bernstein subdivision as G2933. Both hemisphere certificates pass, polynomial degrees (20,20) and (40,40), 4 accepted leaves each, depth2, zero unresolved. Therefore uniform full-stack tangent angular derivative Frobenius norm <26/5=5.2, instead of 6.3. Sample lower estimate of maximum 4.8966616 merely proposed target, not proof.

## G2953 — Second weighted frontier resume

102 boxes subdivided to816 tasks cap80000. Tests1960814, accepted980735. Newly certified 710716923669/562949953421312; remaining 31146736875/562949953421312 (~5.53277e-5), 160 frontier boxes, 14 cap-limited tasks. Min local lower 1.0000001850356147e-5. No depth-cap failures.

## G2954 — Refined magnitude certificate

Re-use exact full stack first-moment squared Frobenius trace G2940. Prove strict bound M=59/20=2.95 with same exact rational Bernstein hemispheres: north 5 accepted leaves depth3, south 4 accepted depth2, no unresolved. With D=26/5, M²+D²=36-103/400<36. By G2942's exact even/odd secant parallelogram identity and alpha cot(alpha)<=1, uniform compact full first-moment norm <6, rather than <7, including diagonal and antipodal limits. This is an exact norm tradeoff; no direction or phase restriction.

## G2955 — Third weighted frontier resume

160 boxes to1280 tasks cap150000. Tests3903043, accepted1952090. Newly certified 242928153407/4503599627370496; remaining 6245741593/4503599627370496 (~1.38683e-6), 143 frontier boxes in 13 cap-limited tasks, all chart2. Min local lower 1.0000007058972997e-5. No depth-cap failures, no rounded-away gaps.

## G2956–2958 — Exact completed weighted target and full retarded band

G2958: 143 boxes to1144 tasks cap200000; tests1575442, accepted788293, exact certified remainder 6245741593/4503599627370496, ZERO unresolved, minimum local lower 1.0000080715956746e-5.

G2956 independent Fraction verification: exact dyadic grid, depth, within chart bounds, disjoint interiors, each later frontier box in exactly one earlier frontier, volume accounted for at every pass; C++ each reconstructs exactly from chart root. All five newly covered fractions sum exactly1. Total 9,442,830 rank tests, 4,723,257 accepted leaves, zero frontier/depth-cap failures. Smallest reported guarded local lower 1.0000001850356147e-5 exceeds rational target with display slack. Hence direct FULL weighted static floor g=1/100000, valid for all modeled compact pairs including equal/antipodal directions and complex TT amplitudes, conditional on independent audit of inherited spectral interval guards and new completed production chain. This is 3.1x the previous indirect 1/310000 floor (G2948); no claim optimal. Zero-curvature states at different directions not distinguishable by convention, excluded as prior.

Retarded full weighted estimate for centered readout: ||delta T_w - delta T_0|| <= (6|w|+129600 w²)||y|| (quadratic remainder unchanged). With new direct g, epsilon0>=g||y||, hence 
  epsilon_w >= [1 - 600000 |w| - 12960000000 w²] epsilon0.
Common phasor reference changes no norm. Exact rational script G2957 verifies for |w|<=8.1e-7 retained >=.505496944; |w|<=8.18e-7 still >=.50052815296. Use 8.1e-7 as ample-slack half-retention width (3.5526315789x v15.2894, exactly 900x first G2931 9e-10). Lower bound weighted gain on normalized pair at 8.1e-7: 5.05496944e-6, inverse bounds e,md<=2||y||<=2 epsilon_w/(5.05496944e-6). These bounds concern ideal full projected curvature readout only, no experimental bandwidth, strain sensitivity or noise claims.

Separate fallback with previously audited raw gamma=1/40000 and old conversion /31: new moment norm alone gives global half-width6.6e-8 (retains .508259973376), pending audit of new moment bound. With prior G2948 raw gamma=1/10000 awaiting audit, half-width2.65e-7 retains .5042786404. New full weighted floor improves beyond both. Exact upper witness G2950 indicates a remaining factor9.1609 bracket; this is upper limit on static floor, not upper limit on actual retarded operating band.

**Next:** characterize the near-diagonal weighted minimum more structurally: isolate the weak polarization/direction vector from exact witness and study its local Schur complement (including t=1 boundary), prove nonuniform collar bounds / sharper global floor without brute-force repeat. Consider direct higher-centered retarded moments to reduce conservative quadratic remainder, then a physical support/reference/readout comparison; no detector claims until noise and mechanical response calibrated. Independent audit requested G2939–2958.

## Reproduction

Python3 SymPy NumPy SciPy (numerical optimization only used to propose exact witness), OPENBLAS_NUM_THREADS=1. C++17 OpenMP compile cone2949_weighted_target.cpp with g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math. Depends on cone2939_target_spectral.cpp and existing exact table generated by cone2919_polynomial_chart.py. No executable binaries or generated table committed. Run OMP_NUM_THREADS=9 (stderr order depends on threads, stdout deterministic):
```
./cone2949_weighted_target 30000 6 62 0.00001 16 > cone2949_weighted_target_results.txt
./cone2949_weighted_target 40000 3 62 0.00001 16 cone2949_weighted_target_results.txt > cone2951_weighted_resume1_results.txt
./cone2949_weighted_target 80000 3 62 0.00001 16 cone2951_weighted_resume1_results.txt > cone2953_weighted_resume2_results.txt
./cone2949_weighted_target 150000 3 62 0.00001 16 cone2953_weighted_resume2_results.txt > cone2955_weighted_resume3_results.txt
./cone2949_weighted_target 200000 3 62 0.00001 16 cone2955_weighted_resume3_results.txt > cone2958_weighted_resume4_results.txt
python cone2950_weighted_witness.py > cone2950_weighted_witness_results.txt
python cone2952_axis_gram.py > cone2952_axis_gram_results.txt
python cone2954_moment_magnitude.py > cone2954_moment_magnitude_results.txt
python cone2956_weighted_summary.py > cone2956_weighted_summary_results.txt
python cone2957_weighted_band.py > cone2957_weighted_band_results.txt
```
SHA256 new payload:
bbe098ad3e8a589e4419ca6a761e310cb6eef1058ed7a7876c154eadd0297a1b  cone2949_weighted_target.cpp
dd8605122549235c6e6cd0cb98aba2f1bd5c05d8af5044ad65f6d2259a514217  cone2949_weighted_target_results.txt
c494c5529370e659be5d89ba8739716318e9db82e8e33cbd027711d5f93ead18  cone2950_weighted_witness.py
177732fd9d0f7e124010e658ad4e20d237a5be2b0622dc9a0bf371a7f270d397  cone2950_weighted_witness_results.txt
8a0b929b43a566fbb3122f33cbc3b8a89eff88ecb55d83d0dbc2c2f01a67a5b2  cone2951_weighted_resume1_results.txt
2e33fbeb1363e4e48ac466c13b1222617d015a06051c55960145cea626a49bf0  cone2952_axis_gram.py
8cb39bcbdcfb8a8c5ba46f862c3cbbda0df0a1dcd6c4e86290437d143d50c608  cone2952_axis_gram_results.txt
3bbfda85ac943b8c8e392e85ab85213d61a20cf4ea6adcd26d7a84fe8ffb03af  cone2953_weighted_resume2_results.txt
3cef6aa0811805f30ab5d00e61c1ea3bf87654161863313a05d7e7efb2233e75  cone2954_moment_magnitude.py
319c337e4cfced6c50b2667407a001acdbb45257a01e8450e6bd30772fdb831b  cone2954_moment_magnitude_results.txt
edb5e7ff98941886f8603cca00ee58decd840bb54c43e01c00087ab707bf1d0f  cone2955_weighted_resume3_results.txt
858fbe7b4009e699bc4b8bce576dbd33af0063dfb795a501d0f876e4f63a7158  cone2956_weighted_summary.py
61f3bd25564dd29c779f0905d663fb815679349164cfc651decae43573658a90  cone2956_weighted_summary_results.txt
ce63fc1df33860e9bff2ea9bb7c842c31a94a22376f81bacfc521723150251cf  cone2957_weighted_band.py
a131fd7ad6c068ce370510ebd719bf97425b3df181e24ce0c785a5a8bc4db9a5  cone2957_weighted_band_results.txt
edea31482020a1471a0eba4a952f39f4c91c15ab881fefadad13cc51543119f2  cone2958_weighted_resume4_results.txt
