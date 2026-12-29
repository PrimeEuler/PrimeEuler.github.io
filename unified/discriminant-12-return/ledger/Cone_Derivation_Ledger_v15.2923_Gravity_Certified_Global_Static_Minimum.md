# Cone Derivation Ledger v15.2923 — Gravity: certified global static minimum (G3002–3010)

2026-12-29. Additive continuation from Gravity v15.2921 (96a9471). External Audit Round830 v15.2922 (f210aec) independently replayed all 22 files and confirmed the global 9e-5 floor, exact simple stationary root, tangent Hessian and global exclusion collar; zero errors. This entry closes the remaining global minimizer identification gate for the same normalized compact four-plane/eight ideal readouts, actual rational squared row weights, two-chart signed TT direction/amplitude model. The new gates remain subject to external audit. No empirical detector calibration, physical gravitational strain sensitivity, new theory of gravitation, or determination of G.

## G3002–3003: tightened whole-domain floor

Reuse audited G2998 componentwise cover at target 9.15e-5, only on remaining chart2 collar B center (17,-25,-183,255)/256 and halfwidth 1/256. G3001 already covers the complement, including shared side/bottom faces, with strict floor 9.1609e-5. Initial run: 167768 tests, 83904 accepts (83896 component), 24 unresolved boxes; exact remaining 416277/144115188075855872. Resume: 357386 tests, 178789 accepts (178787 component), zero unresolved. Exact accountant verifies the dyadic volume 1/2^33 of both charts, total 525154 tests, 262693 accepts, 262683 componentwise; weakest guarded lower 9.150000025554472e-5. FULL global floor 183/2000000; the previously certified root upper is only ~0.11775% above this floor. Retarded half-band 6.6e-6, retained >=0.5055150163934427 for existing audited perturbation inequality.

## G3004–3005: exact translated determinant with degree tails

Let q=(x,y,z,t_q), q_*=(x_*,y_*,z_*,1) and lambda_* the exact smallest-eigenvalue stationary root from G2988. With C=N/(64D^4), D=1+x^2+y^2+z^2, W=diag(a,b,a,b,a,b,a/2,b), a=14648519/6953463036, b=2357973/285047695, set u=128(q-q_*). Define

    p(u)=det(N(q)^T W N(q)-4096 D(q)^8 lambda_* I).

This polynomial has total degree <=96: the chart numerator N has total degree <=12 (individual bounds 8,8,8,4), shifted Gram entries degree <=24, and determinant is 4x4. Its determinant sign equals that of C^T W C-lambda_* I. G2988 proves at exact q_* that p(0)=0 and its three tangent derivatives vanish (Schur-zero and Schur-stationary conditions with positive normalization); exact zero coefficients are used only after verifying their interval enclosures contain zero. The normal coefficient is strictly negative, approx -27541316.583343413.

Translate exact integer numerator coefficients using binomial expansion, with q_* and lambda_* enclosed by the G2988 exact dyadic root interval. All arithmetic to this stage uses outward fixed 2^-160 integer endpoints. A polynomial object retains coefficients to degree d, plus an integer bound M for the L1 norm of all omitted coefficients. In products, accumulate the retained endpoint products exactly before rounding; bound omitted retained product by degree-bin sums, then add products of each tail with the other retained norm and the tail-tail product. This proves ||remainder|| <= M rho^(d+1) for rho=||u||_infty<=1, and each first-derivative remainder <=96 M rho^d, since total actual degree <=96. Addition and interval scalar multiplication carry the tail by triangle inequality. Determinant evaluated by first-two-row Laplace expansion. d=8 diagnostic M<=89250; d=12 M<=0.336781, actual exact upper numerator 492205315773280745163788150901936879248257278009 / 2^160. No unvalidated fitted Taylor series. 

## G3006: strictly positive determinant on an explicit root neighborhood

Uniform Hessian convexity over B was not assumed; numerical Hessian diagnostics do not support it on all collar corners. Instead decompose the retained polynomial as c_t u_t+u^T Q(u)u. For monomial c_e u^e with total degree d>=2, assign Q_ij coefficient c_e e_i(e_j-delta_ij)/(d(d-1)) at exponent e-e_i-e_j; summing gives the exact monomial. Add K=30000000 to constant Q_44, subtract K u_t^2 from the normal term. For rho<=r=1/256 and u_t<=0, normal term is >= |u_t| (a_0-Kr), a_0=-c_t, with exact positive lower approx 27424129.083343413.

Numerically propose the congruence frame T from the shifted Q(0) eigenvectors/inverse square roots, then freeze its dyadic binary64 values and validate entirely by fixedpoint intervals. For all rho<=r, bound the maximum absolute row sum of T^T Q_shift(u) T-I, plus the transformed tail guard M r^(d-1) T^T T (since rho^(d+1)<=r^(d-1)||u||_2^2). Exact row upper numerators in output; approximate row bounds (0.837678086265,0.077193629696,0.058686828394,0.150597008993) all <1. Positive congruence with tail guard proves T invertible and shifted quadratic strictly positive. Therefore p(u)>0 for every nonzero u with rho<=1/256 and u_t<=0. This is a determinant proof, not a claimed uniform eigenvalue Hessian bound. Physical chart-coordinate radius is 1/32768.

## G3007–3009: exclude every additional nonpositive constrained stationary point

The exact transformed collar is contained in [-5/8,1/2] x [-15/16,1/8] x [-5/8,1/2] x [-1,0], by exact interval arithmetic on q_*. Work over the larger dyadic region [-1,1]^3 x [-1,0], and its face u_t=0. Five components: p scaled by 2^-30, the three tangent derivatives preconditioned by a frozen dyadic approximation to the inverse tangent Hessian at root, and normal derivative scaled by 2^-26. Any nonzero component of the preconditioned tangent gradient proves nonzero tangent gradient, independently of the accuracy or invertibility of proposed preconditioner. Reduce degree12 table to degree6 for p and degree5 for derivatives; transfer omitted coefficient absolute sums to their respective analytic tail bounds. Upper bounds for the five tail constants recorded in output; p tail scales as rho^7, derivative tails as rho^6. Export coefficient intervals and tail bounds in outward-rounded binary64 hex, checked against exact fractions.

G3008/3009 C++ interval subdivision represents polynomial on each dyadic box by local coordinates in [-1,1]^k. Shift coefficients to child with exact dyadic binomial factors and outward nextafter on every arithmetic operation; no fast-math or contraction. Center and halfwidth dyadic, lowest allowed halfwidth 2^-50; all actual depths much smaller. For each component, interval about constant coefficient with radius sum of absolute other coefficients plus analytic tail at max rho. Accept if strictly outside superset, inside proven root neighborhood, p strictly positive, or any applicable gradient component strictly excludes zero. Normal derivative only used for interior exclusion, NEVER for top-face exclusion. Split heuristic affects cost only, not acceptance. Face and interior seeded with 64 exact covering dyadic tasks each, no dropped boxes. Counts:

- Face: 6678 tests, 3371 accepted leaves (383 outside, 8 local, 2034 positive, 946 gradient-excluded); max actual depth35; 0 unresolved.
- Interior: initial cap10000 attempt incomplete (recorded negative; 62201 tests); rerun cap200000: 73482 tests, 36773 accepted (3045 outside, 0 local, 19458 positive, 14270 gradient-excluded); max actual depth40; 0 unresolved.

G3010 independent exact-Fraction histogram accounting: sum accepted relative dyadic volumes exactly 1 separately for each cover; tests = 2*leaves - initial tasks; no open leaves. Together 80160 tested, 40144 accepted. COVER FULL YES in both. Explicit local cube may contain zero only at u=0, so accepting its boxes for stationarity exclusion is valid.

## G3010: global uniqueness theorem and retarded corollary

All non-top faces of B covered by the strict G3001 complement certificate. At these faces C^T W C-lambda_* I is positive definite, hence p>0. At q_* p=0. If p<0 anywhere in B, its minimum on compact B is negative, cannot be on side/bottom faces, cannot be in the positive local neighborhood, and is stationary in all tangent coordinates on top face or all four coordinates in interior. G3008–3009 exclude precisely these possibilities. Thus p>=0. Any additional zero also attains the minimum, and the same argument excludes it. So p>0 everywhere in B except q_*.

At q_* shifted Gram PSD rank3 by G2988. The three positive eigenvalues remain positive in a sufficiently small neighborhood; p>0 off root there implies the remaining eigenvalue is positive too. For any other q in convex B, the segment from q_* to q remains in B and determinant is strictly positive away from q_*. Continuous eigenvalues cannot cross zero along the segment. Therefore C^T W C-lambda_* I is positive definite at every other q in B; outside B the audited stronger complement floor already holds. This proves the exact stationary root is the unique global representative (up to established chart symmetries), including all t_q<1. No other low-gain branch is possible. In particular worst pair at t_q=1, not merely a numerical near-alignment.

    global sigma_min bracket = [9160774480423575633192279039,9160774480423575633192279040]/10^32
    x_* ~ .0671972631656686085316310413597
    y_* ~ -.0943516290147927539702628588811
    z_* ~ -.714018057637913360244914963241
    lambda_* ~ 8.39197890811798321019747578374e-9
    sigma_* ~ 9.16077448042357563319227903973e-5

At existing perturbation bound (6|omega|+129600 omega^2)||y||, half-band 6.67e-6 retains >=.5001977012113613 of gated static norm; 6.68e-6 fails this particular half-retention inequality (not proof actual response fails). Normalized omega, not Hz. Static minimum is now exact implicitly through the certified Schur root; numerical interval width 10^-32. No physical field/force interpretation beyond established normalized model. 

Next: independent audit all new gate dependencies and determinant/tail logic; then advance from static minimizer to frequency-dependent worst-case branch (certified sharp retarded perturbation, continuation and possible new minima). No need further brute-force tightening of static floor.

## Replay

From research-notes with audited prior sources and generated chart table (see v15.2921 replay), build G2998 binary as there:
```sh
OMP_NUM_THREADS=9 ./cone2998_componentwise_deeper 40000 6 88 0.0000915 16 cone3002_collar_input.txt > cone3002_collar_915_results.txt
OMP_NUM_THREADS=9 ./cone2998_componentwise_deeper 100000 3 88 0.0000915 16 cone3002_collar_915_results.txt > cone3003_collar_915_resume_results.txt
python cone3003_collar_accounting.py 0.0000915 collar cone3002_collar_915_results.txt cone3003_collar_915_resume_results.txt > cone3003_collar_accounting_results.txt
python cone3004_determinant_taylor.py 8 > cone3004_determinant_taylor_d8_results.txt
python cone3004_determinant_taylor.py 12 > cone3005_determinant_taylor_d12_results.txt
python cone3006_local_quadratic.py > cone3006_local_quadratic_results.txt
python cone3007_stationary_polys.py 6 > cone3007_stationary_polys_d6_results.txt
g++ -std=c++17 -O3 -fno-fast-math -ffp-contract=off -fopenmp cone3008_stationary_cover.cpp -o cone3008_stationary_cover
OMP_NUM_THREADS=8 ./cone3008_stationary_cover cone3007_stationary_polys_d6.txt 1 10000 60 6 > cone3008_boundary_results.txt
OMP_NUM_THREADS=8 ./cone3008_stationary_cover cone3007_stationary_polys_d6.txt 0 10000 64 6 > cone3008_interior_results.txt
OMP_NUM_THREADS=8 ./cone3008_stationary_cover cone3007_stationary_polys_d6.txt 0 200000 64 6 > cone3009_interior_results.txt
python cone3010_global_min_accounting.py > cone3010_global_min_accounting_results.txt
```
The initially incomplete interior output was produced before correcting the FULL indicator (the previous summary accidentally inserted zero-open keys into the map); rerunning its command produces the same FULL NO with real nonzero frontier. Final boundary and interior results re-run after correction; positive/gradient acceptance unchanged. Numerical preconditioner proposals may differ by BLAS platform; interval assertions are the certificate, not byte identity of proposed frames across platforms. Generated tables not committed; regenerate. SHA-256:
```
f0ff6ab675c88ec841a09573f773891aa6665aadc470a78baec356569b3fa168  cone3002_collar_input.txt
cdf9321c6951d8c19db9476f829242db770122da57554e62ae885b28753223af  cone3002_collar_915_results.txt
262c2e0ed03e403ec060d4938748f30442aa0d478d26d8554fbfc72eae467ee6  cone3003_collar_915_resume_results.txt
091bc713101073820fd657d0ecf227b1986f3b11abccabc9c4aebd615d078899  cone3003_collar_accounting.py
1d90e3739713ddab50b15a1c15b5381190990b38c5413bc69a7d5d848e3a8a75  cone3003_collar_accounting_results.txt
55e39034c31cce7e076a16e4572746b5e7164c86daa33ab3885158375d5f2a8c  cone3004_determinant_taylor.py
b2cdf274d160f964823f8463d46a932797f38ecb8eeb11e0e0dc07a298580530  cone3004_determinant_taylor_d8_results.txt
213054aaf7631e2f256708f734df9501e9a335708b3c298cf02a0a8e7f515e0e  cone3005_determinant_taylor_d12_results.txt
f6324f00e7de8d4631b7fe5a22de37b7cc72e1045efa69d2fdd9f94a8a31938a  cone3006_local_quadratic.py
dd18641a2a15192cf2610f4b0dc160a905776143f7371815d24bd004bea981f7  cone3006_local_quadratic_results.txt
2fab17a8c1dd24f887876c1249c2ba1ea9be1082b1528fbbd559b2e7c2319d38  cone3007_stationary_polys.py
40c4606a7debbc87a0ecfca4720f1c8665ef9ba11426fd179815f3b6be3ddaa0  cone3007_stationary_polys_d6_results.txt
42f38ed51d14e69027d6f6239967e442cc16129955eecaa94f28a06931537651  cone3008_stationary_cover.cpp
1ea01712ddd22450feb1df1d30eeced1f57f1894115278061c78ae67d9e609d4  cone3008_boundary_results.txt
337f164df9c8a1bc2acf96af5bd1b04b249a9c98a11231a9d27b4bc8b4518d8a  cone3008_interior_results.txt
670267fade57b689072d884944eff0dc4cb5168d77adc1e8377e4d926505893c  cone3009_interior_results.txt
2d7099e61188364212fc675bcd2bfd23d252476d196542f1a90ea1c00db71b28  cone3010_global_min_accounting.py
cabef5cd292c3d9d63fa4003e16eaed302d575a6fbac253c3c5037b297c6a214  cone3010_global_min_accounting_results.txt
f44b8f02bf8e808b46d15645e4d2c924be512c58e73030082dd70eb793050ef0  cone3004_determinant_taylor_d12_coeffs.txt
4ce475101f1407b48da50cee005f489b3d1e8b3ae3f51462cbb87c9430f79a6b  cone3007_stationary_polys_d6.txt
```
