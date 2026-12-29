# Cone Derivation Ledger v15.2900 — Gravity: global componentwise inverse cover and weak-mode curvature (G2975–2986)

2026-12-29. Additive continuation from v15.2898 (36db1d4). Round828 v15.2899 (40361a9) confirmed G2967–2974 with zero errors found, no disclosed coverage gaps, all 12 research-note hashes and reproductions verified; latest audit liveness 42215a0. Same static compact normalized eight-readout model and weights, signed direction pairs and TT amplitudes. No new physical gravity dynamics, G measurement, mechanical calibration or actual detector performance claim.

## G2975 — Two-chart basin search (numerical diagnostic only)

Sobol scrambled deterministic samples (2^15 per chart plus 2^13 each at t_q=±1), total 98304. Evaluate actual weighted compact singular values from exact polynomial table in floating point. For each chart choose 96 low sample points separated by .075 in Euclidean chart coordinates; add 32 seeded random starts, plus original weak seed in chart2. L-BFGS-B minimizing log sigma with analytic simple-singular-value derivatives on [-1,1]^4. 257 starts, 256 reported success, 27 chart0 and 25 chart2 clusters (distance .005 heuristic). The existing weak fold is again lowest proposal 9.16077448042e-5, chart2 (0.06719726317,-0.09435162901,-0.7140180577,1), 36 starts. Next chart2 proposals .000262502975744 on z=t_q=1 (22), .000357038224715 at interior t_q=.913203 (5), .000592092647592 at t_q=1 (15). Chart0 lowest proposal .00293050824074. Raw Sobol minima .00468924 and .00137791 illustrate that direct sampling alone misses narrow weak valley by a large factor. Not enumeration of all basins or proof of global minimum; cluster counts depend on optimizer and threshold, boundary duplicates possible.

## G2976 — Componentwise inverse majorant certificate

Inherit audited G2939 dyadic polynomial restriction, chart table G2919, G2949 actual lower dyadic row weights, guarded QR proposal and spectral upper method. Let P be weighted raw polynomial, normalized C=P/(64D^4), D=1+x²+y²+z². Q (8x4) and T (4x4) from center QR merely propose real binary64 coefficients. Set B=Q^T P T=I-H. Construct entrywise E>=|H| uniformly on dyadic box, using exact coefficient dot cancellation then L1 sum, positive weight/error guard as in G2939, without symmetrizing; retained degree 2,4 or full polynomial. Specifically for each (i,j), coefficient weight w_kl=Q_ki T_lj, absolute guard aw=up(|w|*(1+eps)+eps); dot constant subtracts identity, sum abs all included coefficients plus aw-weighted uniform errors and omitted tails; guard eps=2^-40 times (1+r+mag) covers rounding exactly as G2939's nonnegative majorant (same 32-term dots and <=825 terms); -ffp-contract=off, no fast math, IEEE RN. Q,T need not be exactly orthogonal/inverse.

Propose V from Gaussian elimination of (I-E)V=I+1e-5 J (J all ones). Verify all V_ij>0 finite and (I-E)V>=I entrywise by independent outward generous RN guards; reject if not. Let u=V 1>0, then Eu<=u-1, so rho(E)<1 by positive diagonal scaling. Consequently B invertible by absolutely convergent Neumann series; |B^-1|<=(I-E)^-1<=V, and |B^-1-I|<=EV<=V-I. Since B invertible implies T invertible, y=T B^-1 Q^T P y. Therefore
  ||T B^-1||_2 <= min( || |T| V ||_2, ||T||_2 + || |T|(V-I) ||_2 ).
Upper-bound every nonnegative product entry with guarded RN; use inherited spectral upper bounds, divide 1 by upper 64D^4 ||Q||_2 times the displayed norm, round downward. This is an alternative to G2939's symmetric contraction: off-diagonal leakage can be large in a strong-channel row while weak-channel amplification remains bounded. No numerical convergence assumption or trust in numerical inverse. Uses same existing symmetric test first, then componentwise test with same splitting heuristic (score from old QR). C++ output records count accepted by new method alone. Applicable to complex amplitudes as entrywise triangle and operator norm estimates valid over C.

First full-domain pass target 4e-5, 128 start tasks cap10000 maxdepth60: tests805558, accepted402734 (51562 via new method), exact covered fraction 490531905/536870912, remaining 46339007/536870912, 218 frontier boxes. Incomplete, not promoted.

## G2977 — Exact point comparison and quadratic departure from alignment

Round numerical basin coordinates to explicit dyadics (denominator 2^24, old witness kept identical), evaluate actual squared-weight G=C_raw^T W C_raw by exact Fraction arithmetic, use rational LDL pivots for exact inertia at squared gain bracket endpoints (0 negative at lower, exactly 1 at upper: simple isolated minimum). Four points:
  chart2 original (9.1607e-5,9.1609e-5);
  chart2 boundary rival (.000262501,.000262505);
  chart2 interior rival (.000357036,.000357041);
  chart0 rival (.002930505,.002930511).
Not uniform basin bounds.
At original exact point form G_t using analytic derivative of polynomial in t_q (D independent of t_q). For p(lambda)=det(G-lambda I), p_t sum of determinants replacing one row with its derivative; p_lambda computed exactly. Horner rational intervals over isolated eigenvalue bracket certify p_lambda<0 and p_t<0, giving d lambda/d t_q in (-5.477294482381e-7,-5.477277878462e-7). With half direction separation alpha, t_q=2cos(alpha)-1=1-alpha²+O(alpha^4), lambda(alpha)=lambda(0)+A alpha²+O(alpha^4), A positive in opposite bracket. Valid fixing other three chart coordinates at exact witness, analytic eigenbranch near simple eigenvalue; not a uniform monotonicity theorem or experimental tilt calibration. Initial script used sum of SymPy BooleanAtoms (TypeError), corrected to Python bool; final exact tests pass.

## G2978–2979 — First complete stronger global target

Resume 218 frontier boxes with two extra longest-axis splits (872 tasks, cap20000 maxdepth62). 373003 tests, 186923 accepts (85542 componentwise), 29 frontier; remaining 200940453/274877906944. Resume 29 boxes with three extra splits (232 tasks cap80000 maxdepth64): 161780 tests, 81006 accepts (75668 componentwise), zero frontier. All combined covered volume exactly1 as G2981; 1,340,341 tests, 670,663 accepted leaves, 212,772 via componentwise method, guarded minimum lower 4.0000623506558385e-5. FULL global weighted static gain >=4e-5, fourfold improvement over Round827 audited 1e-5; fewer rank tests than old 9,442,830-test production chain (not a walltime comparison). Model domain includes diagonal, distinct, antipodal compact pairs and complex amplitudes as before. No assertion of exact global minimizer.

## G2980 — Stronger target 8e-5 root

Same method target 8e-5, start6 cap10000 maxdepth62. 807428 tests, 403680 accepts (51749 componentwise), 196 frontier, unresolved fraction approx .08681953. Not a full result on its own.

## G2981 — Exact dyadic accounting and finite-frequency band

Use Fraction exact dyadic intervals, each leaf depth equals sum of dyadic halfwidth exponents, centers are correct dyadic lattice, all frontier boxes inside chart cubes, disjoint interiors, each later frontier contained in exactly one older frontier, exact frontier fraction matches depth histogram. Each run's accepted+open relative volume equals previous remaining volume, all full lower display above rational target with margin. All G2976,2978,2979 cover fractions sum exactly 1. From existing audited ||delta T_w-delta T_0|| <= (6|w|+129600 w²)||y||, g=4e-5 implies for |w|<=3.1e-6 retained >=.5038636 of static response (exact Fraction), 3.82716x previous global8.1e-7. New target and derived band await independent audit.

## G2982 — Exact tangent Hessian at original point

At same rational witness, evaluate P first and second derivatives in x,y,z exactly, including f=1/(64D^4) derivatives f_i/f=-8q_i/D, f_ij/f=-8 delta_ij/D+80q_i q_j/D². Form exact actual weighted G_i,G_ij. Bisect isolated smallest squared eigenvalue by 28 rational LDL inertia tests; bracket approx (8.391978910482999e-9,8.391978910484364e-9). Choose eigenvector w=(1,-A^-1 b) where A is (G-lambda I)[1:,1:] and b column0 restricted to rows1:4. Interval A positive by leading principal minors; interval inverse via cofactor determinants, rational endpoints. With n=w^Tw, lambda_i=w^T G_i w/n and z_i=((G_i-lambda_i I)w)[1:], implicit eigen-equation derivative yields
  lambda_ij=(w^T G_ij w - 2 z_i^T A^-1 z_j)/n.
This follows by differentiating w with fixed component w0=1, so w_i=(0,-A^-1 z_i), and using symmetric G. Rational interval tangent gradient near (7.87394635e-10,-2.27584056e-10,5.37572934e-12), not zero! Hessian approximate:
  [ .142395260194843, -.0375937570924182, .00136198044978501 ]
  [ -.0375937570924182, .0109584012433346, -.000244565944257862 ]
  [ .00136198044978501, -.000244565944257862, .0000293199687012803 ].
Shifted Hessian H-3e-6 I leading principal minor lower bounds .14239226019, .00014667377205, 6.5956414495e-11 all strictly positive as verified exact Fraction intervals. Thus strict tangent curvature >3e-6 at witness. Combined with positive half-angle quadratic coefficient, explains local numerical well. No stationary point asserted, no uniform convexity or uniqueness theorem yet.

## G2983–2986 — FULL global 8e-5 target and finite-frequency corollary

Resume 196 frontier boxes with two extra longest-axis subdivisions, 784 tasks cap20000 maxdepth64: tests379021, accepted189883 (87270 componentwise), remaining 1732043915/2199023255552, 39 frontier. Resume 39 boxes to312 tasks cap80000 maxdepth64: tests341623, accepted170961 (165156 componentwise), remaining 109535/549755813888 (~1.99243e-7), 13 cap-limited boxes in chart2 near weak valley, not assumed excluded. Final resume 13 boxes to104 tasks cap120000 maxdepth64: tests96968, accepted48536 (48511 componentwise), zero unresolved. Independent exact cover accountant G2981 verifies all four fractions sum exactly1, dyadic box disjointness and nesting. Combined tests1,625,040, accepted813,060, componentwise-only accepted352,686, min guarded lower 8.0000179505282891e-5 (strictly above rational target). Thus **FULL global direct weighted static floor g=8e-5=1/12500**, eightfold audit-confirmed prior 1e-5, no remaining boxes. Together with exact actual-weight upper witness G2950/G2965, the global compact infimum lies between 8e-5 and 9.1609e-5, ratio upper/lower 1.1451125. This is a global conditioning bracket, not a proof that the particular fold attains the global minimum.

Normalized retarded response epsilon_w >= [1-(6|w|+129600 w²)/g] epsilon_0. Exact rational loss at |w|<=5.9e-6 gives retained >=.5011078, global half-retention band 7.28395x previous 8.1e-7 (6555.56x first 9e-10). This retains modeled static response, no claim about physical detector frequency or sensitivity. All new results pending independent audit. Prior 1e-5 remains independently audited fallback.

**Decision:** New asymmetric inverse componentwise certificate closes the global bracket dramatically; independently audited projected collar still supplies tighter local 8.9e-5 floor. Weak-fold point has positive normal and tangent curvature, but exact global minimizer location not yet certified. Next gate: target 9e-5 globally OR prove a lifted complement excluding the known weak valley at a near-witness threshold; then use interval derivative/Hessian and a stationary-point enclosure on t_q=1 to localize the global minimum. Avoid interpreting gain as actual physical detector strain. Audit G2975–2986 requested.

## Reproduction

Use existing G2919 generated chart table, G2939 source, Python3 NumPy SciPy SymPy, OPENBLAS_NUM_THREADS=1. C++ build:
```
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math cone2976_componentwise_cover.cpp -o cone2976_componentwise_cover
export OMP_NUM_THREADS=9
python cone2975_global_basin_search.py 15 > cone2975_global_basin_search_results.txt
./cone2976_componentwise_cover 10000 6 60 0.00004 16 > cone2976_componentwise_cover_results.txt
python cone2977_exact_basin_points.py > cone2977_exact_basin_points_results.txt
./cone2976_componentwise_cover 20000 2 62 0.00004 16 cone2976_componentwise_cover_results.txt > cone2978_componentwise_resume_results.txt
./cone2976_componentwise_cover 80000 3 64 0.00004 16 cone2978_componentwise_resume_results.txt > cone2979_componentwise_resume2_results.txt
./cone2976_componentwise_cover 10000 6 62 0.00008 16 > cone2980_stronger_global_results.txt
python cone2981_global_accounting.py > cone2981_global_accounting_results.txt
python cone2982_exact_tangent_hessian.py > cone2982_exact_tangent_hessian_results.txt
./cone2976_componentwise_cover 20000 2 64 0.00008 16 cone2980_stronger_global_results.txt > cone2983_stronger_resume_results.txt
./cone2976_componentwise_cover 80000 3 64 0.00008 16 cone2983_stronger_resume_results.txt > cone2984_stronger_resume2_results.txt
./cone2976_componentwise_cover 120000 3 64 0.00008 16 cone2984_stronger_resume2_results.txt > cone2985_stronger_resume3_results.txt
python cone2981_global_accounting.py 0.00008 cone2980_stronger_global_results.txt cone2983_stronger_resume_results.txt cone2984_stronger_resume2_results.txt cone2985_stronger_resume3_results.txt > cone2986_stronger_accounting_results.txt
```
stderr progress order varies, stdout deterministic given same platform; G2975 numerical optimizer output may vary by library version. No binary or generated table committed.

SHA256 new artifacts:
17cbe9c9db820b01d3c46dca6e6bcca112530554c7d5e443a0c034621e187be3  cone2975_global_basin_search.py
556d576072dee97351b154ef2bd3d6a506d89c928841b90cf3a8518831aed3f1  cone2975_global_basin_search_results.txt
467717cfa5c16628ff12b01c4a83358d54e95eeee6ba6dd8e734a05de1cdb7b7  cone2976_componentwise_cover.cpp
538ebe82471466244d6af3f53879c7a4e2a28f8bd19c055a451c01d1ac33cb1f  cone2976_componentwise_cover_results.txt
bf4f96d3a2a0ca1252858f2af7648a45d21eee634066e8fbafcb5108cd10af5a  cone2977_exact_basin_points.py
1a7869ace5973a1a3e7756cb78ef7aff4fff527994163bc18d9e9be80f62a0fc  cone2977_exact_basin_points_results.txt
7dae35136402f79d6939394945065287a2992b58658a9661ca6e98858d45bc58  cone2978_componentwise_resume_results.txt
077596aba7878b265dfdde345731f64ac2617f197bbe60cb2f5ae4dc354f84e4  cone2979_componentwise_resume2_results.txt
624e8cb5625eea414218a4bf65dea5a443f1598d1af95358adb1e46ca23d1fa8  cone2980_stronger_global_results.txt
8cdb6d379b0cee87fb1ef770185f3bf77e21a9904c0474e5f9bdc938615dfdc6  cone2981_global_accounting.py
0ec97097c9746fdcdf78c796fddd1374d0639ec5a50b41c80d7dd786749b7839  cone2981_global_accounting_results.txt
f543e9d04acf68d428d83123cde8eb7b6da4a9727fd412f6292e4d24bbf14970  cone2982_exact_tangent_hessian.py
2b12717fabc83119e4ffb7dd8563637d435ab3ca4854025cd2bbaa0f5200b314  cone2982_exact_tangent_hessian_results.txt
d4b11da72915529312c114d3fd26742f19c9cce0734f9ef9c7e614f24b332475  cone2983_stronger_resume_results.txt
4d2f9d0474f7d9c696acb6a7257b8ae4539d9e31f18b572966e81710b3b75619  cone2984_stronger_resume2_results.txt
9ae2c9203b7dbe48d39a2d4aa43b1ccb74844b333df1e0ea35c858a9e192a765  cone2985_stronger_resume3_results.txt
6c0bc8b450eddc5c75f4ceca99189943af663ccf75a057e92361790e36e0655b  cone2986_stronger_accounting_results.txt
