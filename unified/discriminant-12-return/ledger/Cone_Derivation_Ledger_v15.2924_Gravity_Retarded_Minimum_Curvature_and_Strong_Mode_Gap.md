# Cone Derivation Ledger v15.2924 — Gravity: retarded minimum curvature, strong-mode gap, and finite-frequency absolute gain (G3011–3020)

2026-12-29. Additive continuation from Gravity v15.2923 (f46caa0), which proved uniqueness of the compact static global minimum up to the chart swap. Latest external audit at initial check still R830 v15.2922 (f210aec), zero errors through G3001; G3002–3010 and new gates pending independent audit. Same normalized full whitened nuisance-projected four-plane transfer (32 outputs, static rank compression to eight), same ideal ray kernel, signed TT unit direction/polarization, complex amplitudes. All frequency values dimensionless. No physical strain sensitivity, power transfer, mechanical calibration or experimental claim.

## G3011: exact centered retarded second moment

For each segment write the (integrated-kernel-weighted) response as (alpha - i omega beta) exp(-i omega u), u=t-k.X-12, alpha,beta real for real k,E. The common phase exp(+12 i omega) changes no singular values or pair distances. The nth shifted moment is integral of alpha*u^n+n*beta*u^(n-1), with exact polynomial integration in l on [0,1]. G3011 regenerates moments n=0,1,2, degrees in signed ray label D=5,7,9, term counts 50,119,230; exact equality f0 and f1-12*f0 against G2873. Moment coefficients rational and generated table deterministic. For full projected data Gram use exact rational residualized signed-ray monomial Gram from G2873 and sum four rolls /3.

## G3012: exact positive frequency curvature at static root

At diagonal c=1 (t_q=1), compact columns are endpoint M and its angular derivative for the rotated pair m,d,q (k'=d, p'=-m, q'=0), not division by a numerically tiny sin(alpha). For each moment, evaluate exact rational polynomial and its angular derivative with q_* enclosed by G2988's 2^-160 fixedpoint root interval. Quaternion Q=(x,y,1,z), normalization by Q.Q as before; fourth rotation sqrt(1/2) enclosed by integer isqrt. For full transfer A(omega)=A0-i omega A1-omega² A2/2+O(omega³):

    H=A0^T A0,
    K=A1^T A0-A0^T A1 (real skew),
    L=A1^T A1-(A0^T A2+A2^T A0)/2.
    G(omega)=H+i omega K+omega² L+O(omega³).

The full static Gram independently cross-checked with G2919 weighted eight-row chart Gram, difference enclosure contains zero in all entries, max interval absolute endpoint 5.345e-38. H-lambda_* I PSD rank3. Use exact Schur corner B=(H-lambda_* I)[1:,1:]>0 and kernel v=(1,-B^-1 b), n=v^T v. First frequency derivative is zero by v^T K v=0. Solve (H-lambda_* I) z=K v by z0=0, ztail=B^-1 (K v)tail (first equation automatic from K v orthogonal to v). The second-order eigenvalue coefficient is

    C = [v^T L v - (K v)_tail^T B^-1 (K v)_tail]/n.

Direct second term 0.008482160448855268..., mixing subtraction 0.004634373233858720..., difference rigorously POSITIVE:
    C ∈ [5623547314818370212010156701883748003105518571,
          5623547314818370212010156701883785219892996648]/2^160
      ≈ 0.0038477872149965484.
Fixedpoint interval solve and exact positive corner check, no finite difference or numerical eigen solver involved in this sign. Sign for squared gain, not sign of dissipated energy.

## G3013: exact minimizing-branch jet and qualitative global continuation

A(q,-omega)=conj(A(q,omega)) for real q; hence all ordered singular values are even functions of real omega. At simple root the eigenvalue is locally real analytic, separately even in omega. At diagonal, secant average is even in alpha, difference/(2 sin alpha) also even analytic; alpha² is analytic in 1-c locally, thus analytic up to t_q=1. Pair-swap and TT tensor sign symmetry used in static two-chart covering holds for every frequency: interchanging the endpoints preserves their respective tensors and flips compact last two columns, unchanged singular values. Quaternion chart point is strictly interior in x,y,z.

G2988/G3000 verify positive tangent Hessian H_tan and strictly negative lambda_t; G3010 establishes unique static global representative. Compactness and uniform continuity imply all sufficiently small-frequency global minima remain near q_*; strict normal derivative excludes all t_q<1 in a neighborhood, and implicit function theorem on the tangent stationary equations gives a unique local analytic even branch. Together this is the unique global minimizing branch for sufficiently small |omega|, conditional on G3010. No explicit radius of uniqueness or monotonicity certified here. With tangent x-vector X=(x,y,z), derivative in omega² is X_2=-H_tan^-1 grad_X C. Because lambda_X=0 at root, differentiation of curvature formula may hold lambda fixed there. Forward fixedpoint interval jets on all rational moment expressions yield

    grad C ≈ (-.2804626133475456, .02013353162632596, .003521818003984799)
    X_2 ≈ (151.88875732828112, 441.22308635814886, -3495.304518029267)
    lambda_global(omega)=lambda_*+C omega²+O(omega⁴)
    X_global(omega)=X_*+X_2 omega²+O(omega⁴), t_q=1.

Tangent Hessian used is G2988 stationary Schur Hessian divided by v^T v. Exact interval endpoints in results; all shift coefficients have strict signs. Since C>0, **for sufficiently small nonzero real |omega| the worst-case global gain strictly INCREASES**, not decreases. This is a qualitative result with exact coefficient and proof, not an extrapolation to large frequency.

## G3014: full numerical retarded continuation

Use 24-point Gauss quadrature of G2848 per segment and analytic derivative at alpha=0. Very small alpha secant difference integrated using 4-point Gauss rule of angular derivative to avoid cancellation. Cross-check against original scalar oblique formula at seeded frame/frequencies, angular derivative against centered difference; static root sigma and full spectrum agree (other singulars ~.1081075,.1989085,.2647819). Numerically continue face and full local constrained candidate from previous root. At 1e-4 shift coefficient agrees with exact jet and curvature quotient .0038475559; at .001 sigma .0001105283, .002 .0001529862, .003 .0002026338, .005 .0002986584. Alignment boundary retained for these local runs. At very small w, optimizer tolerances limit coordinate displacement accuracy; some Nelder-Mead runs report nonconvergence despite low values, so only feasible point upper values and diagnostics. At .02 canonical chart box bound z=-1 was active; not a true full-domain optimizer. At .05 bounded result has t_q<1. 24 vs 48 Gauss quadrature at final candidate agrees to ~1.22e-16. No global certification at these frequencies.

## G3015/G3017: full static second-smallest singular floor

Strong-mode separation needed for complex phase perturbation. Reuse audited G2939 polynomial restriction, exact dyadic lower row weights from G2976 (strictly lower than actual rational squared weights, checked in G3018). Instead of rank4, propose 8x3 Q and 4x3 T from pivoted Gram-Schmidt of three center columns, with fourth column zero only for inherited norm routine. Validate symmetric part of Q^T N_chart T relative to I_3 by exact same coefficient-dot, tail, eps guard and positive row-scaling bound as G2939, restricted to three dimensions. If error er<1, T injective and for x=T y in 3D range,
    ||C x||/||x|| >= (1-er)/(64 Dmax^4 ||Q||op ||T||op).
Courant-Fischer minmax for singular values gives second-smallest singular >= this value. QR only proposes constants, proof uses validated congruence and spectral bounds, not assumed orthogonality. Same two-chart unrestricted compact domain, includes all coincident and antipodal limiting frames.

- G3015 target .005: 197878 tests, 99003 accepted, zero open, lowest guarded .0050000196700293736.
- G3017 target .01: 259718 tests, 129923 accepted, zero open, lowest guarded .010000000146800993.
Both exact relative chart volume sums one and binary tree accounting in G3018. Full second-smallest static singular floor s2=.01, applies to actual full weighted 32-output static operator (same nonzero singulars as eight-row isometric compression).

## G3016: second moment and third-order remainder replace coarse quadratic loss

Use exact G3011 f2, rational residualized ray Gram, TT contraction and four-roll stack from G2940. Rotation-about-k derivative norm squared exactly four times value norm squared, so subtract axial Gram to bound tangent rotation. Bernstein covering of two stereographic disks proves stacked endpoint Frobenius <10, tangent rotation Frobenius <31 (sample proposals ~8.0979 and 27.1414, not bounds). Both exact degree(24,24), 4 leaves each on both charts, zero unresolved. Parallelogram/secant identity G2934 gives full compact second moment norm <=sqrt(10²+31²)<34. The centered phase bounds from audited G2873/G2876: |u|<=6, |delta u|<=6d; alpha,beta real coefficient magnitude <=48||E||,72||E||; chord Lipschitz <=60||E||d,144||E||d. Taylor remainder after order two for alpha exp term <=|omega|³ |u|³/6; beta term <=|omega|³ |u|²/2; corresponding phase-difference Lipschitz factors U²/2 and U. Fixed E coefficient rE=48*6³/6+72*6²/2=3024; direction coefficient rk=60*6³/6+48*6²*6/2+144*6²/2+72*6*6=12528. Multiply by <=6 for kernel/whitening/three-plane stack, factor <2 for four planes and e,md<=2||y|| (G2923). Thus compact third-order residual <=4*6*(3024+12528)|omega|³=373248|omega|³. Combine with G2957 first moment <6:
    A(omega)=A0-i omega A1+R,
    ||A1||<6, ||R||<=17 omega²+373248|omega|³.
This replaces 129600 omega² from prior low-order perturbation, no division by omega or separation. Includes limiting diagonal by continuity (uniform bound on secants).

## G3018: rigorous finite-frequency absolute lower bound via one weak mode

Use g lower endpoint and gU upper endpoint of exact static minimum bracket (G3010), s2=.01 from G3017. Let y be any unit complex input, write y=z v+h in a real static right singular frame with v weakest real unit right vector, h perpendicular to v (complex). Rotate global input phase so z>=0 real. Let omega>=0 by conjugation, r=17 omega²+373248 omega³, b=6. For proposed threshold t>0 suppose ||A(omega)y||<t. Then ||A0 y||< t+b omega+r, implying ||h||<H=(t+b omega+r)/s2 by orthogonality of static left singular columns. Project onto real weakest left unit singular vector and take real part: imaginary first-order contribution from real z v vanishes. Thus
    ||A(omega)y|| >= g sqrt(1-||h||²) - b omega ||h|| - r
                    >= g(1-H²)-b omega H-r   (H<1).
If this last expression >t, contradiction; uniform global sigma floor t. All terms monotone conservatively on 0<=omega<=w for fixed t. No assertion that dynamic second singular value equals static s2. Exact Fraction result t=gU/2 (at least half ACTUAL exact static global min), |omega|<=.000105, projection bound .00004795441579323068 > t=.00004580387240211788. .000107 also passes, .000108 fails this sufficient inequality (not evidence of response loss); choose .000105 with margin. At |omega|<=.00015, uniform positive floor 7.395e-6. Note this is **absolute minimum-gain floor**, not a guarantee of retaining half each pair's own static measured response. The stricter relative-retention statement does follow from triangle:
    ||A(omega)y|| >= [1-(6|omega|+r)/g] ||A0 y||.
At |omega|<=7.63e-6 exact relative retention >=.50024798034, upgrading old 6.67e-6 ~1.144x. Absolute half-worst-case interval .000105 is ~15.74 times old width which also implied half-worst-case, but different (weaker) retention criterion; no conflation. Direct frequency certification not limited to G3013's unspecified local uniqueness interval.

## G3019: chart seam follow-up

At higher frequency the numerical optimization in canonical chart clipped one coordinate. Allow homogeneous chart2 coordinates (still valid SO(3) frame), with t_q constrained; rechart via right i when |z| largest, (x,y,z)->(-y/z,x/z,-1/z). Four frequencies cross-check full complex compact matrices up to last two signs. At .015 an interior candidate with t_q=.9090653684 has gain .00043835135 (lower than earlier clipped continuation at .02), at .02 .00048782748, at .03 .00059603455, at .05 .00080567666. This indicates a competing distinct-direction branch, not a claim that global minimum bifurcates exactly there. G3020 compares two local branches without forcing canonical chart clipping.

## G3020: numerical candidate crossing between two persistent branches

At eleven seed-continuation frequencies .005 through .015, optimize face-only branch from .005 upward and distinct interior branch from .015 downward, no canonical chart clipping. Both solver statuses true at all 22 runs; feasible upper candidates only. Face and interior gains at .006: .0003413097214 vs .0003720704793; at .007: .0003811276314 vs .0003772562804. Thus candidate crossing in [.006,.007], with interior t_q~.91167 and pair angle ~34.18 degrees at .007, versus face angle zero. At .01 face .0004917884433 vs interior .0003965510661. Distinct lower-gain candidate persists through .015. Numerical branch competition rather than proven global transition; there may be other minima, and all finite-frequency lower certificates above are restricted to their explicit bands. Next: exact finite-frequency interval continuation of both branches, global exclusion of other minima with complex Gram/moment tails, then certify or disprove a branch crossing. Record negatives and avoid assuming a continuous displacement of the global minimum into interior. 

## Replay and manifest

Use the audited earlier sources (G2919 chart coefficient table, G2988 static interval results, G2939 guarded restriction, G2873/G2848 ray formulas and moment Gram, G2933/G2940 Bernstein/TT contractions). Python3 SymPy/NumPy/SciPy/mpmath; exact or validated stages independent of numerical optimization success. Commands in research-notes:
```sh
export OPENBLAS_NUM_THREADS=1
python cone3011_retarded_moments.py 2 > cone3011_retarded_moments_results.txt
python cone3012_root_frequency_curvature.py > cone3012_root_frequency_curvature_results.txt
python cone3013_branch_shift.py > cone3013_branch_shift_results.txt
python cone3014_retarded_branch.py > cone3014_retarded_branch_results.txt
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math cone3015_rank3_cover.cpp -o cone3015_rank3_cover
OMP_NUM_THREADS=7 ./cone3015_rank3_cover 20000 6 62 0.005 16 > cone3015_rank3_cover_results.txt
python cone3016_second_moment_bound.py > cone3016_second_moment_bound_results.txt
OMP_NUM_THREADS=7 ./cone3015_rank3_cover 40000 6 62 0.01 16 > cone3017_rank3_1e2_results.txt
python cone3018_finite_frequency_certificate.py > cone3018_finite_frequency_certificate_results.txt
python cone3019_chart_seam.py > cone3019_chart_seam_results.txt
python cone3020_competing_branches.py > cone3020_competing_branches_results.txt
```
The generated exact moment table is reproducible and committed for simple audit. Numerical quadrature/optimization outputs may differ slightly by BLAS platform; no numerical optimizer result serves as an interval certificate. G3018 initial scripting attempt shadowed re module with a Fraction, corrected and fully rerun; no result from failed run used. New SHA256:
```
c4916219ad348ef5a29ed431adb1caf42799d4869f794595b5cc151b8cc4ca36  cone3011_retarded_moments.py
2c92f06432146851c50aca383dc32fe8d896fff20dacb6cd20bb7ee8bc297451  cone3011_retarded_moments_n2.txt
949e6c4cc7bb82f4b24c3dfa83f7f63b989c5cefb81e284d06c5ee8726e1053c  cone3011_retarded_moments_results.txt
e30b72ee11876b1881069758918ef5da417fb8ce8810038c5ed30ec7766ed8de  cone3012_root_frequency_curvature.py
5e0424997d9f450b0897ad44aefae56bd8a33055b6852d635bf71207b29ecfd3  cone3012_root_frequency_curvature_results.txt
b7b223dcc6118d2194fda638ed6268489ae0ad18c56f7254cfb5cfd534f3a2ce  cone3013_branch_shift.py
eeac57df3ddd56e87ad8c55ee6068be5f50b4980003822d21f3c7b7e849153bf  cone3013_branch_shift_results.txt
4174bac75b3a50be43428f1d55672b736ec063445d42b3769d3ac4e33f3732d2  cone3014_retarded_branch.py
35a8420c520b1f812004cd5f58c507ffb0a45a03f48ca00a965ee7eeae5b4a03  cone3014_retarded_branch_results.txt
51f332fda4f6d605fa3128922540f2b3ab780919d48bde9b82540253b0f4aa13  cone3015_rank3_cover.cpp
6395f9f68f12abcd81113c1d994754dec1624c3809a85e1e77d72bfcc3330ef7  cone3015_rank3_cover_results.txt
693d6aa1f3e88feca2b12d83b9fc55e7d4f99db2d864e80e02197730360836f3  cone3016_second_moment_bound.py
39c76de9b6602d26c7f06393623fb037d8239edf908ca8f9d1d123c2bca0cea4  cone3016_second_moment_bound_results.txt
ea7e5ca036960ca0e46133556021c5b96b1654072d75678dc8f0adbda48c9a00  cone3017_rank3_1e2_results.txt
3fe00ac8624e7f706ad4fb3cf82b5a12033069e5d46fa1bf9704c10aa590dba4  cone3018_finite_frequency_certificate.py
e98f7b53803fabed07b0ad47df5ac6ef26f7824ba176bdf839707a24ec33b03a  cone3018_finite_frequency_certificate_results.txt
e9ee1844421e6af3b0358d265623355927558adf11360f202445e3f7961251fa  cone3019_chart_seam.py
8bf1bd9394858067412cc138e285e4c7d204e7406a3518859f0c2442e41de42f  cone3019_chart_seam_results.txt
1f9fcc58040e4a70bc515c279cc2dabedcd817e4a85f1757a99df941a391d510  cone3020_competing_branches.py
d4a492f708944ff7bb2562e1507ec9b8bc2c29d64be36b2c616146832518bf66  cone3020_competing_branches_results.txt
```
