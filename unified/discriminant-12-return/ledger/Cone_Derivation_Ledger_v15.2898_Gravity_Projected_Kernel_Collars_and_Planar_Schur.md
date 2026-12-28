# Cone Derivation Ledger v15.2898 — Gravity: full planar Schur cover and projected-kernel collars (G2967–2974)

2026-12-28. Additive from v15.2896 (b971f54). Same normalized static compact secant, real signed directions, TT amplitudes, eight calibrated ideal readouts. Live precommit audit Round827 v15.2897 (9207b7b) cleared G2939–2966 with zero errors found, all 51 artifacts and outputs reproduced; disclosed G2964–2966 interval/Schur logic reproduction-only rather than independent rederivation. G2967 onward pending external audit. These are modeled mathematical inverse bounds, not physical strain sensitivity, experimental performance, new gravity dynamics or a measurement of G.

## G2967 — Upgrade restricted fold to full planar rectangle

Use G2959 planar raw matrix U(r,t) with unnormalized tangent d=t p+q. Actual normalized tangent columns divide by sqrt(1+t²). D=1+r², Q=D^4 U polynomial, M=diag(1,1,1+t²,1+t²). Actual row squared-weight matrix W=diag(a,b,a,b,a,b,a/2,b), a=14648519/6953463036, b=2357973/285047695. For gamma=9/100000, shifted Gram positivity is equivalent by congruence to
    H=Q^T W Q - gamma² D^8 M >0.
Leading principal minors have bidegrees (16,0),(32,0),(48,2),(64,4). Exact rational affine pullback of rectangle r in [9/100,1/10], t in [1/5,1/2], positive integer Bernstein coefficients after clearing positive denominators, exact alternating dyadic splitting, 183 accepted leaves, 182 splits, maxdepth14, zero unresolved. Thus FULL actual planar compact sigma_min>9e-5 on rectangle, including arbitrary polarization compensation, not just cofactor vector as in G2964. G2962 exact algebraic fold upper witness inside rectangle gives inf in (9e-5,9.169e-5). No off-plane or distinct-direction claim from this planar proof alone.

## G2968 — Projected kernel/complement inequality

For dyadic lower-weighted normalized compact matrix Ctilde, use strong K=rows(2,3,5), weak L=rows(0,1,6,7), omit row4. Physical weighting dominates dyadic proxy entrywise in squared weight; deleting a row decreases data norm. Suppose K has rank3 and n is real unit vector in ker K. Let v be any real nonzero weak-readout vector, set R=v^T L. Choose a>0 <= smallest nonzero singular value of K; h>0 <= |R n|/||v||; b>=||R||/||v||. For y=u+zn with u perpendicular n, ||u||<=||Ky||/a and |z| <= (||Ly||+b||Ky||/a)/h. Cauchy-Schwarz gives
    ||y||² <= (1/a² + 1/h² + b²/(a² h²))(||Ky||²+||Ly||²),
    sigma_min(Ctilde) >= a h / sqrt(a²+h²+b²).
Valid also for complex y. If nu_j=(-1)^j det(K omit column j), ||nu||=product of the three nonzero singulars. Hence a=2||nu||/tr(KK^T) is a valid lower (product of largest two <=trace/2). h=|det([K;R])|/(||nu|| ||v||), b=||R||/||v||. Crucial improvement over bounding leakage by ||L||: only the projection along the weak residual matters. Propose v=L(center)nu(center), scale by max absolute component, then treat resulting floating point entries as exact constants for interval calculations; no precision assumption about center proposal needed. Projection is not a new physical readout and discarded row cannot falsely improve the gain.

Use G2919 chart2 raw P=64(1+x²+y²+z²)^4 C; multiply rows by exact dyadic lower factors (3007,5960,3007,5960,3007,5960,2126,5960)/65536. Reuse guarded polynomial restriction of G2939 (Round827 independently replayed and confirmed). New determinant and norm bounds are outward binary64 intervals (IEEE round-to-nearest, correct sqrt, no fast-math or contraction). Each row polynomial on local normalized cube is centered constant plus four linear row coefficients and remainder. Determinant multilinearity: exact interval center and four summed linear derivatives; remainder bounded by products of row norms using Hadamard for single remainder replacement and all subsets of size >=2 of row variations. Cofactor norms and R norms enclosed by interval arithmetic. Compute lower a,h and upper b then monotonic bound above; divide raw sigma by upper 64D^4. Diagnostic upper b divides by LOWER 64D^4 (first diagnostic draft divided by upper; corrected before final capture; did not affect computed gain). No unverified numerical inverse used.

Outer dyadic chart2 collar center (17,-25,-183,255)/256, halfwidth 1/256 each, root depth32: q_t in [127/128,1], c=(1+q_t)/2 >=255/256, pair direction separation 2 acos(c) <=10.13186 degrees. It contains both prior exact dyadic witnesses (diagonal and distinct). With target 8e-5, extra depth22: 103040 tests, 51528 passed, zero open. Min guarded accepted lower 8.0000066969769567e-5. This is a full finite-separation compact collar certificate, local not global.

## G2969–2970 — Stronger outer collar

At target 8.5e-5, extra cap24: 280862 tests, 140409 pass, 30 unresolved depth56, open volume 15/8388608 of collar. This incomplete run is NOT a certificate. Increasing extra depth to28 closes 60 children of those open boxes at depth57. Total 280922 tests, 140469 passed, zero unresolved, min guarded lower 8.5000003749699803e-5. All dyadic volume accounted. Exact prior G2950/G2965 upper witness at 9.1609e-5 is within collar; ratio upper/lower 1.077753. Note lower vs upper evidence has different strength: interval lower across region, rational upper at one point. Does not establish location of global min.

## G2971 — Exact cover accounting and local finite-frequency transfer

For each reported collar leaf histogram, exact rational sum of relative leaf volumes 2^{-(depth-rootdepth)} equals one. Check accepted/open counts, binary tree accounting tests=2*(passed+open)-16 (initial 16 subdivisions), both prior witnesses contained, min lower display > proposed rational threshold. Covers inherit the correctness of guarded restriction and determinant solver, volume count is an additional consistency check not an independent proof of partition. G2958 uniform perturbation (6|omega|+129600 omega²)||y|| gives local half-static-retention whenever (6|omega|+129600 omega²)/g <1/2. For outer g=8.5e-5, omega<=6.2e-6, exact rational retention >=0.503743247...; 7.6543x prior global half-band 8.1e-7. Applies to comparisons whose chart parameters belong to collar. No change to global half-band, and omega has same model normalization as prior calculation.

## G2972–2973 — Inner collar and honest failed target

Restrict chart2 center (137,-193,-1463,2047)/2048, halfwidth 1/2048 each, depth44, q_t in [1023/1024,1], c>=2047/2048, separation <=3.581132 degrees. Same prior exact witnesses contained. Target 9e-5 with extra20 (depth64 maximum) gave 54704 tests, 26559 pass, 801 unresolved, exact open volume 801/1048576. No claim 9e-5 in full inner collar. Lower target 8.9e-5 gave 13118 tests, 6567 accepted, 0 unresolved, max accepted depth61, min guarded accepted bound 8.9000111842842179e-5. Exact inclusion/accounting G2971. Inner inf between 8.9e-5 and 9.1609e-5, upper/lower 1.029314607. Local half-retention band omega<=6.5e-6, relative retention >=0.500274157..., 8.02469x prior global half-band. Inner collar chosen from numerical weak point, not a canonical geometric partition.

## G2974 — Exact point validation of the projected bound

At G2950 exact chart2 dyadic witness, rational polynomial evaluation of lower-weighted C, exact nu, choose v=L nu. Use a²=4||nu||²/tr², h²=(v^T L nu)²/(||nu||²||v||²), b²=||v^T L||²/||v||². Exact rational squared projected lower-bound formula a²h²/(a²+h²+b²) lies between (9.13e-5)² and (9.16e-5)²; replacing b² by ||L||_F² yields a formula value below (7e-5)², not an upper bound on sigma itself. Diagnostic a=.01332758624,h=9.160394918e-5,b=.00089016955 vs ||L||_F=.01398535775; projected lower approx9.139815358e-5 vs unprojected6.319480753e-5. No numerical singular-value assumption. Projection's improvement reflects the orientation of residual versus compensation, not an amplification of the physical field.

**Decision:** Strong fold near negative x now has full planar floor and full local four-dimensional brackets, including distinct directions. Worst-case global floor still 1e-5 G2958 (Round827 confirmed); no claim collar contains all weak points. Next: cover complement at higher targets by a combination of projected kernel choices, shifted Gram and axis/caustic stratification. Seek global separation of weak modes; audit G2967–2974 requested. Physical calibration/actual tolerance remains separate.

## Reproduction
Python3 SymPy and prior dependencies G2959,G2858,G2854; chart table from G2919. In research-notes:
- python cone2967_planar_schur_cover.py
- g++ -O3 -std=c++17 -fopenmp -fno-fast-math -ffp-contract=off cone2968_projected_collar.cpp -o cone2968_projected_collar
- ./cone2968_projected_collar 8 0.00008 22 250000
- ./cone2968_projected_collar 8 0.000085 24 250000
- ./cone2968_projected_collar 8 0.000085 28 250000
- ./cone2968_projected_collar 11 0.00009 20 250000
- ./cone2968_projected_collar 11 0.000089 20 250000
- python cone2971_collar_summary.py (requires captured outputs as named)
- python cone2974_projected_point.py

SHA256 new artifacts:
ade8313520bf960da6a128569502c97dbb0fd50ca14133dc24ae6c662aeef24e  cone2967_planar_schur_cover.py
6a357a7c7cc990eae04bc33d28abfefcdf25a8cf97fa2d602dc2ff80edf8c443  cone2967_planar_schur_cover_results.txt
f6962a8540a7442c2576525e0fa52da6144367a7389e3936205045cadb7c6439  cone2968_projected_collar.cpp
f0bf4861500fcf350045876b5d6d4def0f114a52617157140b427d13cebb1d81  cone2968_projected_collar_results.txt
84c308a3a40b642eb506b5b9c372ac487ed8cea945834155c139b86fb7d5044b  cone2969_projected_collar_stronger_results.txt
1f94292cffce60e67e02af01455d32f2f6579533b9b9708bcb92b5aa3eff5b12  cone2970_projected_collar_closed_results.txt
cca98ccb097543dc9ba0938b30659dff64a6ab04cecb39b033bef5fd571f99f0  cone2971_collar_summary.py
34512c09d044c7a96fbd69aae3fde7a6fa20b830a38e8da47294ed504264ab24  cone2971_collar_summary_results.txt
0dd427e62f2cd69158602f1ff4c889c7f91e4d56e844747ccbb0a4f5544999a3  cone2972_inner_collar_results.txt
a5baa58e3f0974c470a9f04988291151bf444901691b07fab1054de3a74627be  cone2973_inner_collar_closed_results.txt
8fa0e8a9aad133983e57e283c9b3ce47272889cb4b3fa896fa56e06522b8a602  cone2974_projected_point.py
d6c22b9f0bc70dba21d060f9abde71a02ca6ccd2ea51d6b9512dccb2878f0bdd  cone2974_projected_point_results.txt
