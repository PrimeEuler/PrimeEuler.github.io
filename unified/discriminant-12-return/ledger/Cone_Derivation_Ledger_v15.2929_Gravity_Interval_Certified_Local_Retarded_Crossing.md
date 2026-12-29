# Cone Derivation Ledger v15.2929 — Gravity: interval-certified local retarded branch crossing (G3021–3026)

2026-12-29. Additive continuation of v15.2924 (94669aa). External Audit R831 (v15.2925, 9f2192c) independently passed G3002–3020 with zero errors, including the static global-minimum and previous explicit finite-band lower bounds. Liveness v15.2926–28 checked. New results await independent audit. Same dimensionless full four-plane whitened nuisance-residualized compact secant, same ideal retarded kernel, no strain calibration or experimental inference. Distinguish local branch crossing from global transition.

## G3021 — exact quadrature constants and projection

On each signed ray D=±sqrt(n), n=2,...,7, write each channel as even e=(r_++r_-)/2 and odd o=(r_+-r_-)/(2sqrt(n)). The squared whitened norms are exactly the two weighted norms W_j=diag(2 n^j/[2+(11-n)^2+(n+1)^2]), j=0,1. Per parity the nuisance column span is A=[1,n], and residualizer R=I-A(A^T W A)^(-1)A^T W. Exact rational checks R A=0, R^T W=W R, R²=R. Sum projected parity cross-products over four rolls /3, reproducing full 32-output Gram, not a static compression of retarded data.

Generate disjoint exact rational isolators for all ten simple P_10 roots; sign-bisect with Fraction 190 steps, round outward to dyadic 2^-160. Map roots x to l=(1+x)/2; weights are 1/[(1-x²) P'_10(x)²], positive. Orthogonality gives exact integral for polynomials through degree 19 by the ten-node Gaussian rule. Square roots sqrt(n) and sqrt(1/2) enclosed by integer isqrt. All constants exported as exact decimal endpoints; no floating proposal quadrature weights enter the interval proof.

## G3022 — full complex retarded interval Gram jets at and away from alignment

For chart 2 use quaternion (x,y,1,z), rational rotation divided by its squared norm. Write c=(1+t_q)/2, s²=1-c²; algebra P=a+b s, where a,b are real jets as functions of x,y,z,t_q,omega. Both rotated directions/polarization frames use c m±s d, c d∓s m, q. Even and odd coefficients of each response are exactly the compact average and secant, respectively. This includes the analytic diagonal limit (angular derivative) without division by small s. All 21 scaled Taylor coefficients (five variables, total degree <=2; increments scaled by 2^-8) are enclosed; derivatives obtained by multiplying coefficients by 256, 65536, or 131072 on diagonal Hessians.

Each G2848/G3014 segment has (alpha-i omega beta) exp(-i omega u) times affine kernel weight, with alpha affine, beta quadratic, u affine in segment coordinate l, centered by common phase 12. Replace exponential with degree-16 Taylor polynomial: resulting integrand degree <=19, exactly integrated by G3021's Gauss rule. To rigorously bound derivatives of omitted series, use coefficient L1 norm on truncated jet algebra; P norm ||a||+||b|| submultiplicative when ||1-c²||<=1 (asserted on each box). With xi=||omega u||<1 uniformly l in [0,1] (asserted), bound integral remainder for every real/imaginary even/odd jet coefficient by

    ||weight|| (||alpha||+||omega beta||) xi^17 / (17! (1-xi/18)).

Bounds use interval evaluation over l in [0,1] and unit interval length. Thus also controls semantically the derivatives at exact t_q=1, by analytic parity continuation. Accumulate tail interval in each segment before forming Gram. Outward operations via nextafterl, binary long double >=64 significand bits, FE_TONEAREST, no fast math/FMA; inputs exact decimal endpoints expanded one ulp after conversion. Full Gram and first derivative midpoint replay against independent 24-node direct complex G3014 implementation at aligned and separated points: largest Gram discrepancy 8.05e-16, centered first derivative discrepancy 2.00e-10 (step 1e-5; boundary t derivative not compared), maximum per-segment jet tails 1.93e-28 and 1.04e-28. These floating replays are diagnostics, not used for interval signs.

## G3023 — stationary system and initial negative result

Let G=A* A, H=G-lambda I, B=H[1:,1:], v=(1,-B^-1 H_tail,0), S=H00+H_0,tail v_tail. At each evaluation bound all leading minors of Hermitian B strictly positive (imaginary enclosure must contain zero); exact complex cofactors give enclosed solve. Then S=0 implies H PSD rank3, and lambda is the simple smallest eigenvalue. For parameter indices i,j,

    S_i = v* G_i v
    S_ij = v* G_ij v - 2 Re[(G_i v)_tail* B^-1 (G_j v)_tail]
    S_i,lambda = 2 Re[(G_i v)_tail* B^-1 v_tail]
    S_lambda = -v* v.

At stationary coordinates, lambda Hessian=S_ij/(v*v). Set up joint nine-variable system (aligned xyz, separated xyzt, common lambda, omega) with exactly 3+1=4 equations for aligned tangent stationarity and Schur zero, 4+1=5 for separated stationarity and Schur zero, total nine. The center comes from Newton midpoint proposals. Initial binary80 enclosure fails: center preconditioned residual up to 1.24e-9, boxes too wide for PD Hessians or too narrow relative to displacement for contraction. G3023 records failed trials, not a certificate.

## G3024/G3025 — binary128 center enclosure and strict local crossing theorem

Use same interval evaluator with __float128 and quadmath outward primitives for center; binary80 still adequate for derivative boxes. Python exact fixedpoint interval arithmetic at 2^-160 combines both into scaled contraction check. R0 numerical inverse of midpoint Jacobian is rounded to a fixed dyadic point preconditioner. Matrix R0 invertible follows from ||I-R0 DF||<1. Run center refinement from G3023 capture; F center enclosure radius ~4.52e-28 at starting center. At radius bits 42 and 44 contraction alone succeeds but separated Hessian determinant inclusion fails; at bits 46 all checks pass.

    coordinate radii = 2^-46 (7 coordinates)
    lambda radius = 2^-58
    omega radius = 2^-50
    scaled max-row-sum norm of I-R0 DF(box) <= 0.002179872656043856 (display rounded)
    scaled preconditioned center displacement <= 1.588876377478090e-8 (display rounded).

Exact Fraction comparison con+disp<1 in code proves the contraction maps box strictly into itself and has a unique joint root. Error radii enclosed by disp/(1-con) times coordinate radii, rounded out on fixedpoint lattice. Root brackets (integers divided by 2^160):

    omega in [10061034308410260386601115551299355748778061826,
              10061034308410260386642455255707502405218285404]/2^160
    lambda in [207303712688110460610254760168657214527676,
               207303712688110460771737980512980091247300]/2^160.

Equivalently omega≈.00688403902631572063288, lambda≈1.418429561712315842e-7, sigma≈.000376620440458602279. Approximate aligned coordinates (.07957169249,-.07716614991,-.89663429039,1); separated (.12950538422,-.04328645198,-1.08425680313,.91171582024). The latter is a valid homogeneous chart even though |z|>1; canonical right-i swap per G3019 yields (-.03992269,-.11944161,.92229074,.91171582). Pair angle 2 acos((1+t_q)/2)≈34.1747 degrees (aligned 0). Both tangent Hessians PD by interval leading-minor checks, and aligned inward displacement increases lambda because lambda_t in (-2.0104224e-6,-2.0103797e-6), strictly negative. Both represent strict constrained local minima; IFT supplies analytic stationary branches near the common frequency. Their total frequency slopes are partial slopes there by stationarity and fixed face t_q=1:

    aligned d lambda/d omega ≈ [2.93589130e-5,2.93589226e-5]
    separated ≈ [4.10140278e-6,4.10141961e-6]
    difference ≈ [2.52574934e-5,2.52575198e-5] >0.

Exact sign assertions in G3025, printed bounds rounded. Thus the aligned local branch has lower gain immediately below the crossing, and separated branch lower immediately above. This proves a transverse exchange of ordering between two local minima, not necessarily a crossing of the global minimum, and does not assign an explicit continuation radius. No physical instability, dissipation or detector calibration follows from the normalized gain crossing.

## G3026 — wider numerical branch survey

At omega=.00688403902631572 sample both compact charts with 16384 seeded scrambled Sobol points (general, exact aligned face, and biased near face). Select 40 low distinct seeds with same-chart spacing .12, refine via bounded Nelder-Mead on homogeneous coordinates [-2,2]^3×[-1,1]. 35 convergence flags true; quotient-rechart and group with tolerance .015. Eleven numerical candidate clusters (two representative solver statuses false); lowest two are the certified crossing candidates; next distinct attained gain .0006014595828445 (about 1.597 times crossing gain). Independent 24-node replay of first five differs from 8-node proposals by <6.4e-17. No lower candidate found. This is not exhaustive global exclusion; seed selection, finite sampling and finite optimization may miss narrow minima. Do not treat the remaining numerical clusters as certified minima.

## Next gate

To promote local crossing to actual global branch transition, prove a uniform gap away from the two branch neighborhoods on a nonzero frequency slab. Prefer shifted Hermitian Gram or Schur-complement positivity with preconditioned Bernstein/moment enclosure (rank-three strong-mode gap already G3017), split the full compact two-chart domain including t=±1; handle neighborhoods by positive Hessian and one-sided aligned normal derivative. Current interval parity jet norm condition is local; a global covering must address boxes where ||1-c²||>1 (notably close to antipodal t=-1), e.g. use weighted parity norm or a different remainder bound. No global claim from G3026. No new dimensional gravitational observable.

## Reproduction

Earlier dependencies: G2988 fixedpoint arithmetic and G3014 numerical oblique transfer, plus inherited G2848/G2916 tools. Python3, SymPy/NumPy/SciPy/mpmath, GCC/libquadmath; use binary80 or wider and binary128 precisely as asserted/implemented. Numerical surveys may vary with BLAS/optimization; proof uses interval sign and exact rational comparisons only.

```sh
export OPENBLAS_NUM_THREADS=1
python cone3021_retarded_constants.py > cone3021_retarded_constants_results.txt
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3022_retarded_interval.cpp -o cone3022_retarded_interval
python cone3023_crossing_certificate.py > cone3023_crossing_certificate_results.txt
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3024_quad_interval.cpp -lquadmath -o cone3024_quad_interval
python cone3025_quad_crossing.py cone3023_crossing_certificate_results.txt > cone3025_quad_crossing_results.txt
python cone3022_interval_replay.py > cone3022_interval_replay_results.txt
python cone3026_global_branch_survey.py > cone3026_global_branch_survey_results.txt
```
New research artifacts SHA256:
```
c698918152aee0abcd22075326e353d2a0ac7750f241f24380bbe211d4d1d267  cone3021_retarded_constants.py
f65d5fbca138aaa711fe09006e4c46c5137e83c7626c4073a1729f8141f8cd20  cone3021_retarded_constants.txt
8b03ac428ae2f08dbf49f60f21220ae1ee6084706d7bb7e854062b923a4b9140  cone3021_retarded_constants_results.txt
6c39bf97c36ae2b9256070e5510c44bdeef1bda4826aab66668a0643babe98c0  cone3022_retarded_interval.cpp
0410ad00c7e3ff861eac1cbf34c0e6e44e61978ca143d5f9cd8bfaf9415af7c6  cone3022_interval_replay.py
773be067c470e622743a8859670b32993dc42f566f2f26029520f9419a5c5e00  cone3022_interval_replay_results.txt
7b36e4a72dd617a9c9cd533412b89165eec72e15bb55db7f8c64a17257bd6cdb  cone3023_crossing_certificate.py
71e23a140854c92dbcbd00d669b211b1ced08c900bd09ea345d93245a31096a2  cone3023_crossing_certificate_results.txt
4b31eaa948f8389fd5ad42ad8a3c1a8d1876ff55c214ad6b0544b9038c493406  cone3024_quad_interval.cpp
2e0c1dca4893e1476e7d75c95fd11f9bb89f8a7f3636c4166fcc02ebf398a501  cone3025_quad_crossing.py
35d79b18ac36c7b4f732ec3bca386db542e6488709cbadbfd56f891f72231249  cone3025_quad_crossing_results.txt
b0c96376071d3e79db8476b261d69e6d91522d153af5a24a3e83de61f9560bd9  cone3026_global_branch_survey.py
b5279c93e6c348a1b4b9d27833feb7933e8825196c2d13af82f1d1820a8f496b  cone3026_global_branch_survey_results.txt
```
