# Cone Derivation Ledger v15.2953 — Gravity: analytic root-centered determinant, curvature-pair allocation, and enlarged canonical collars (G3047–3053)

2026-12-30. Additive continuation from Gravity v15.2951 (2573899). External Audit R834 v15.2952 (2c5fceb) landed during this run and was read in full before ledgering. R834 independently confirmed G3034–3046, including the correctly repaired threaded root serialization and full-slab growth, and found zero errors; minor proposal frame numerical differences do not affect strict tests. No substantive new Sandbox return at time of writing; G3041-SB (v15.2950) remains the broad-exterior assignment. Same normalized full retarded compact secant, canonical charts, exact G3038 corrected bracket and G3037 parametric boxes on the entire frequency slab (omega0=0.00688403902631572 +/- 1e-10). No insertion of physical constants, new physical prediction or global minimizer assertion.

## G3047 — degree-five analytic coefficient model of the full shifted determinant

The previous G3044 centered third derivative method preserves cancellation but still ranges derivative factors over the whole geometry box. Instead use actual analytic series in u=(q-q_*(omega))/R, q=(x,y,z,t), R=2^-8. Freeze omega at an unknown point of the entire G3037 slab; exact geometry center q_* and lambda_* at that omega are contained in the independently certified parameter boxes. Input interval coefficients therefore enclose the true analytic series even without correlation between uncertain center, lambda and omega. Aligned t_*=1. The metric and all C++ interval constants are as G3034–3046, exact input serialization via G3038. Do NOT substitute approximate branch positions for exact roots.

Each scalar model holds all 126 degree<=5 coefficients (binary80 outward intervals), plus upper bound tau on sum of absolute values of actual coefficients of degree>5, for normalized |u|_infty<=1. For stand-alone analytic coefficient series A, norm = sum over low coefficient absups + tau. Let a_d,b_d bound degree-d coefficient l1 masses. Product low coefficients are exact convolution enclosed outward. Product high tail is bounded by

    sum_{i+j>p, i,j<=p} a_i b_j + tau_A (sum b_j + tau_B) + tau_B sum a_i.

Additive/subtractive tail bound is sum, scaling uses scalar absup. All nonnegative scalar tail arithmetic uses upward nextafter; zero product shortcut exact. This retains cancellations within each polynomial coefficient before taking ranges. For reciprocal of a series A with |a0|_lower > ||A_nonconstant||, compute low formal inverse Q by triangular convolution (true low coefficients of A Q equal exactly 1,0,...,0). The full l1 inverse bound is 1/(|a0|_lower-||A_nonconstant||); thus high tail of inverse is bounded by high tail of A Q divided by that gap. Every reciprocal asserts the positive gap. This is an analytic series bound, not merely a pointwise residual substituted for derivative coefficients.

Use G3034 exact ordered projected moments n<=6 and G3035/G3043 high-order Gauss correction n<=16. The same parity algebra a+b s with s^2=1-c^2 has submultiplicative coefficient l1 norm provided ||1-c^2||<=1 (asserted for analytic model). The omission n>=17 is bounded in the full series l1 norm using the uniform l in [0,1] amplitude and factorial geometric majorant; each low coefficient gets +/- remainder, and the high tail gets remainder as well. The integrated finite polynomial degree and exact ten-node Gauss rule unchanged. The full retarded transfer including bounded analytic remainder is thus represented. No frequency truncation beyond already-bounded exp tail. Apply frozen complex T before Gram; H=A* A-lambda_* K, K=T* T, same as previous. Form determinant by full 24-permutation polynomial expansion; diagonal imaginary part identically zero. Determinant is real for real u, so use real series coefficients. All 10 upper-triangle H entries plus determinant are saved (1397 records per branch). First stack-allocation trial segfaulted because temporary polynomial array exceeded default 8 MiB stack; changed that scratch array to static storage (recomputed per roll) and reran. No partial output used. Model generation converged in ~42s each concurrently.

## G3048 — Euler quadratic factorization and first larger root-centered growth

At actual q_*(omega), shifted determinant D=det(H) exactly zero, all tangent linear coefficients exactly zero. Since B=H_bb positive, det(H)=det(B) S, and at S=0 derivative D_i=det(B) S_i. Thus separated all four linear coefficients vanish; aligned first three vanish and t coefficient negative. Require computed intervals contain exact zeros before removing these coefficients. Keep aligned negative normal coefficient, contributing nonnegative for u_t<=0.

For each homogeneous degree d>=2 term, write p_d(u)=u^T Q_d(u) u by Euler identity Q_d=Hessian(p_d)/(d(d-1)). Form coefficientwise matrix polynomial. Propose dyadic congruence P from center quadratic, prove rank and positive definiteness by exact infinity row bound. For |u|_infty<=rho<=1, analytic high remainder <=tau*rho^(p-1) ||u||_2^2. Include its possible negative contribution by congruence P^T P row upper bound. Bound B independently by interval Gershgorin from all coefficients and high tail. Pass only exact congruence row bound <1 and B lower >0. 150 Gram zeroth-through-second Taylor coefficient comparisons per branch overlap independent G3036 jets at frozen center with scale/factorial conversion. Degree-five determinant tails: aligned 1.58501e-10, separated 8.47657e-11. First successful Euler rho 1/128 aligned, 1/16 separated: moving radii 3.0517578e-5 and 2.44140625e-4. Larger attempted radii fail; not used.

## G3049 — stiff-factor allocation instead of Euler averaging

The determinant has highly anisotropic quadratic curvature. Euler averaging needlessly assigns some higher monomials to pairs of weak directions even when the same monomial contains stiff factors. Propose a fixed dyadic curvature frame V from midpoint quadratic, u=V y. Verify inverse exists using W=V^T and exact row norm of E=I-WV <1, implying ||V^-1||_infty <= ||W||_infty/(1-||E||_infty). Expand all degree 2..p polynomial terms into y coordinates with exact dyadic fixed-point interval coefficients. For each monomial y^alpha, choose its two factors with largest center eigenvalue proposals (including repeated factors only if exponent permits), factor their product into a quadratic matrix entry, split off-diagonal term half to symmetric entries. This is an exact polynomial identity for every coefficient regardless of proposal quality. Only the choice of pair is heuristic.

Use diagonal dyadic scaling D_p by inverse square roots of proposed eigenvalues; test interval row bounds for I-D_p Q(y) D_p including analytic remainder term tau*rho^(p-1)*D_p V^T V D_p. Here actual u radius rho uses model tail; y bound is inverse row norm times rho. Degree-five passes at rho=3/8 and 3/4, moving radii .00146484375 and .0029296875 (residual .752189 and .468911). Compared to Euler certificates, factors 48 and 12. Much larger improvement than just enlarging jet order. Actual branches, lambda intervals, frequencies unchanged. Negative larger trials recorded.

## G3050 — degree-six model on double scale

Same analytic model with 210 degree<=6 coefficients, scale R=2^-7, unchanged exact root/frequency/branch intervals. Generated C++ source and independent runner, ~83s per branch concurrently; 2321 records per branch. Re-run curvature-pair allocation yielding moving radii .0029296875 aligned, .00390625 separated (rho=3/8 and 1/2 respectively). Larger tests fail. The nominal analytic model is not a certificate on its entire 2^-7 cube.

## G3052 — componentwise inverse bounds and one-sided normal budget

Improve the y domain from a common infinity radius to individual row bounds. If W=V^T, E=I-WV, then V^-1=W+E V^-1; derive each exact row upper

    M_i = ||row_i(W)||_1 + ||row_i(E)||_1 ||W||_infty/(1-||E||_infty).

Thus every y factor |y_i|<=M_i*rho, retaining directional asymmetry in each monomial. Also aligned normal has exact p1=l u_t, l<0. Add an exact nonnegative dyadic eta*u_t^2 to the degree-two polynomial, paying for it from the normal term since p1>=eta*u_t^2 for -rho<=u_t<=0 provided eta*rho<=-l_upper. Use only this bounded budget, not an unconstrained positive shift. Re-propose curvature frame and pair allocation after shifts from 0,1/4,1/2,3/4,1 times the available normal budget. Reconstruct coefficients from allocated quadratic matrices to verify enclosure of all substituted coefficients. Use dyadic rho in 1/16 decrements, accept only residual <.95 and B PD; no monotonicity assumption on numerically proposed frames. Select largest passing sampled rho; among passing shifts at that rho select smallest exact residual.

**Aligned:** rho=1/2, R=2^-7, moving halfwidth .00390625. Full normal budget, eta=45787533194090302675842389003492103553024/2^160, exact checked. Residual .9242378952816405. At rho=9/16 all shifts fail. For comparison unshifted at rho=1/2 residual 1.0017029 fails, so one-sided information genuinely matters.

**Separated:** rho=3/4, R=2^-7, moving halfwidth .005859375. No shift (interior). Residual .9046852056846949. Next sampled rho=13/16 fails. Exact frame, diagonal scaling, row bounds, B lower, normal shift and determinant growth written to JSON. Remaining tails rigorously included, no approximate curvature-based acceptance.

## G3051 — transport quantitative growth and rebase to fixed canonical collars (final replay after G3052)

Given the exact determinant-growth coefficient m_D from congruence, det(H)>=m_D||q-q_*||^2. Independent interval Gershgorin b<=eig(B)<=bmax, b>0. Therefore S>=m_D/bmax^3 *||q-q_*||^2. As in G3046, actual Gram shift >=min(S,b)/(||T||_F^2 ||L^-1||_F^2); use ||L^-1||_F^2<=4+||H_b0||^2/b^2. Entire moving cube satisfies ||q-q_*||^2<=4 r^2; exact check 4r^2*m_D/bmax^3<b avoids saturation. Downward-rounded exact dyadic kappa gives

    lambda_min(q,omega)-lambda_branch(omega) >= kappa ||q-q_*(omega)||_2^2.

Choose best certified moving radius source (G3049, G3050, G3052); both final G3052. Subtract maximum exact parametric displacement from moving radius to obtain fixed homogeneous radius about frozen center. Check all root-box/geometry combinations by interval difference. For aligned full feasible t<=1, same canonical chart2. For separated canonical chart2 F(x,y,z,t)=(-y/z,x/z,-1/z,t) via audited involution; exact dyadic bisection of radius for inclusion of inverse image in the homogeneous fixed box, verify full root-box image inside, all chart coordinates inside [-1,1]. No approximate chart mapping. Final:

| Branch | Moving homogeneous radius | Fixed homogeneous radius | Fixed canonical radius | Gain vs G3046 canonical | Eigenvalue growth lower (homogeneous) |
|---|---:|---:|---:|---:|---:|
| aligned | .00390625 | .003906243804359832 | .003906243804359832 | 255.999594 | 192476021708102153621970173042930628143 / 2^160 (~1.31697e-10) |
| separated | .005859375 | .005859374928042681 | .0047597453985329 | 155.967337 | 955969968641939068098402039385132288343 / 2^160 (~6.54101e-10) |

B lower approximately .936794, .927277 respectively. The previous stronger growth constants remain valid in their small collars; these new conservative constants cover much larger boxes. Exact endpoints in cone3051_*_certificate.json. Earlier degree-five-only rebase also passed, but superseded by final replay.

## G3053 — rescaled model replay

All 1386 shared degree<=5 coefficient intervals (10 upper Gram entries plus determinant; 126 each) from each independently executed scale/degree model overlap after exact 2^degree rescaling: 2772 checks total. Additionally, degree-six H constant/first/second coefficients overlap old G3036 point jets (150 per branch), adding to degree-five's 300 direct checks. This verifies consistent coefficient indexing, scale, frequency/metric input and low-order evaluation; does not substitute for analytic tail proof or independent audit of G3047–3053.

## Scope / next work

These are genuine full-frequency-slab local exclusion certificates at the branch-specific lambda. Relative to G3046, fixed canonical radii expanded roughly 256x and 156x. The 0.03 reserve boxes are not closed: significant intermediate annuli remain, along with broad exterior. Keep exact R833/R834 global accepted volume unchanged 103575781954673/1125899906842624 = 9.199377433570621%, unresolved 90.80062256642938%; local proofs are not disjointly replayed into that global accounting. Both known branches have exactly one transverse equality on the slab, but global crossing still unproved. Continue toward wider annuli via higher-degree cancellation-preserving polynomial with sharper tail transport, or reserve subdivision using positive determinant/monotonicity against the exact branch. Await Sandbox G3041-SB return; R834 cleared previous gates, new gates need external audit.

## Replay / manifest

From research-notes, retain G3034–3046 exact inputs and dependencies. Regenerate the four large coefficient tables locally (not committed), all certificate JSONs and results; concurrent output ordering/timing and numerical proposal frames can vary on replay. Script writes exact dyadic inputs per branch; G3038 serialization used throughout.

```sh
export OPENBLAS_NUM_THREADS=1
python cone3047_build_taylor.py
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3047_full_taylor.cpp -o cone3047_full_taylor
python cone3047_run_taylor.py
python cone3048_determinant_growth.py
python cone3049_curvature_pair_allocation.py
python cone3047_build_taylor.py --degree6
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3050_full_taylor6.cpp -o cone3050_full_taylor6
python cone3050_run_taylor6.py
python cone3050_curvature_pair_allocation6.py
python cone3052_adaptive_allocation.py
python cone3051_growth_rebase.py
python cone3053_degree_replay.py
```

Generated table SHA256 (do not commit large tables; regenerate):
```
c1c4d85344df4d752d0b984c133bed3534ed5d5bc8a05aa0f817abc95290108d  cone3047_aligned_taylor.txt
e9ad8e8b3cfc2181aa49ec2a0dcf6270e07cbcfb25627e2fccdd6c94d5635a55  cone3047_separated_taylor.txt
2c3add3a2c316b340b7e31bbc578b5f9ba093bc9fa36fc3fd8c8752d85a59d90  cone3050_aligned_taylor.txt
63aae6c50e2ec70e160f5c20939f43ec174ac234451808015a9eb1fb2b35a327  cone3050_separated_taylor.txt
```

SHA256 new source/results/certificates:
```
0180dc380d8e1c16b29047996623db74683a110aa60fa6ec079816345100554b  cone3047_build_taylor.py
5e4a00b9a2a278653103cdc0f825f88407ce2850887680f61b1e20ce83740c2f  cone3047_full_taylor.cpp
6327907778df55e4484e6245410b65f4c16d164eeb7693fcf3eba2777e8b5b97  cone3047_run_taylor.py
345cc896cdde5eef83958fc301937f664cef5209c6a5fe70a6e54cb1f6cac896  cone3047_run_taylor_results.txt
94cb354a20a49e435dd5d91e71abda4adbd3f2d67c9f29c4d50aa87016eb6f30  cone3048_aligned_certificate.json
749d45ac4ac71de585fe77ee0888596aedae6677a5e5c0748630bed74083408d  cone3048_determinant_growth.py
e09bc98f7708c9077f608f292a2abd4ac14401a6ac5c5ec114cf6bbc8dded9c6  cone3048_determinant_growth_results.txt
5bbb8f430813b58580045ca27cb36f65cf75d21432a1680d8235fbfb0745fec2  cone3048_separated_certificate.json
4e56317af12c6dd390e582ca725a125b8238b14bb6e7acb8773d8364b24524cb  cone3049_aligned_certificate.json
72f9aad2e58dc1c53c37de8d98164c07cb21480f772746698c7fd0467416ce13  cone3049_curvature_pair_allocation.py
dad75af53d7328b284c84af85712c237a58db32e592f24e3186f19d7535bfd6b  cone3049_curvature_pair_allocation_results.txt
1e096340336f5499816f2ec58b486cf98202d60475bfc6b928e1011fcff58c26  cone3049_separated_certificate.json
fd4c568a1161fe17454c0448957013304d596423018e91d3d5312b366cb8a7fb  cone3050_aligned_certificate.json
cbaf4578c921b509d7336f1a148640fd1ec82d2d590aaa55a945b996e5b6dbb1  cone3050_curvature_pair_allocation6.py
92f45f26fbeb45b3e17c5d2478d3797f7f49887085e4bab67a143bddef5f0b5a  cone3050_curvature_pair_allocation6_results.txt
ae7da5fe03f0b0462699fd44c327c00ebb41fd1fee58b6b1050ca21d0f48cd24  cone3050_determinant_growth6.py
65b6344221fd0abcac4b81ea584d264f3ff38228e77646e8b246a5188f42fb97  cone3050_full_taylor6.cpp
657ba1cede41edbda7b8f60141a22ac3ea0d313041d6c7a01fcca165e4cc2250  cone3050_run_taylor6.py
bac7ed18efa1d9b19e5b4e0fdd045968c6915c391b8cdb7361c21b640df539eb  cone3050_run_taylor6_results.txt
a20b4ed8c9bfbcecb4cba3bb3f0c6de01cfafe08f6bb30d167b4268eb50a5c27  cone3050_separated_certificate.json
967926035a81bfe133309dd7c4a8b9623e91fc0ae1a83542e72fe88e3d8a92f9  cone3051_aligned_certificate.json
ef2a0d1b30d5a6bbd504de621bdfb8a2f5802802098a106444f913c84907803f  cone3051_growth_rebase.py
b4aeb2b185b28d25b2e9432c48a29ab90bdfdd389d04481f2534f083520e983a  cone3051_growth_rebase_degree5_results.txt
624911fe3faede87ac07fc52a825ab80b659d0322afed2ebe025064b31706aac  cone3051_growth_rebase_results.txt
e7f655687d2420604c4b793d1aaa3c414846e9bb741e40f93bbb94057fa4110c  cone3051_separated_certificate.json
33267834c9063c262f608542b5f8aeaf97e9e44e4b77e63b07e868ba4203910a  cone3052_adaptive_allocation.py
ad7e8bbbb94e0ae6fd414126a2b983f832c6b3d61badee764ab5283d18bc695c  cone3052_adaptive_allocation_results.txt
c36cc7b0ec13349cb8cf39ecd721645495018d577e7b16734d724bae3e956446  cone3052_aligned_certificate.json
16c16738cb58f3727ec9e18fadba8ea41356d577d0f5ec83493bcab70e583de1  cone3052_separated_certificate.json
ab008ee1327a521f4cac8f6cd4cb33b381ce1b684ac799725114b213956c114b  cone3053_degree_replay.py
00c3be5a73c49ef0d071893837a799c39d8ce523c9cd32294e3510f4ce5f52db  cone3053_degree_replay_results.txt
```
