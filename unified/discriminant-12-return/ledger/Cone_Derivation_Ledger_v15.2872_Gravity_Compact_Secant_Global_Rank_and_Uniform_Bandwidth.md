# Cone Derivation Ledger v15.2872 — Gravity: compact normalized secants, validated rank cover and pair-frequency transfer (G2916–2931)

2026-12-28. Additive Gravity continuation from v15.2871 (7a738e4). Last independent external audit Round 824 (v15.2870, 9c2ff47) cleared G2899–2905; v15.2871 G2906–2915 still awaiting audit as of initial and intermediate live HEAD checks. New gates also require independent audit.

Scope: same ideal four-plane geometry (original three cyclic planes plus 45-degree roll about x), same signed-ray and nuisance projection, normalized four planes /sqrt3 and rolled H4 rescaled sqrt2 in unweighted algebraic matrix. Static is zero-frequency curvature-response, not physical fixed-strain radiation. Real unit k and nonzero complex transverse-traceless tensor. No physical frequency in Hz, apparatus calibration, noise, gravitational coupling or detector performance inference. All numerical survey and interval results distinguished; arbitrary floating inverse proposals are NOT accepted as rank proofs. 

## G2916 — Compact pair-derived secant matrix, regular at diagonal

Instead of ordinary stereographic rank-one system from G2915, cover all directions intrinsically. For k_+ != k_-, write k_±=c m±s d, where c=cos(alpha), s=sin(alpha), 0<=alpha<=pi/2, m,d orthonormal. Nonantipodal pair m=(k_++k_-)/(2c), d=(k_+-k_-)/(2s). For antipodal c=0 choose m perpendicular to d; for coincident s=0 choose arbitrary tangent d, use extension. q=m×d. TT bases p_±=c d∓s m, Ep_±=p_±p_±^T-qq^T, Ec_±=p_±q^T+qp_±^T. Their columns orthogonal Frobenius norm sqrt2. Raw unweighted 8x2 static matrices S_± obtained with G2854 high formula (original cyclic three rotations plus 45-degree roll, rolled even row times sqrt2). All coefficients polynomial in frame components,c,s, rational after roll rescale. Form C0=(S_++S_-)/2 and C1=(S_+-S_-)/(2s). Compute polynomial even part and odd part divided by s, substitute s²=1-c². Thus C=[C0 C1] is polynomial in m,d,q,c, extends without division to c=1. For arbitrary pair amplitude vectors a,b (here physical TT coefficients, NOT G2899 scaled stereographic letters),
Delta raw = C0(a-b)+s C1(a+b).
With s>0, rank4 implies equal data iff a=b=0 (hence no collision of nonzero states; known k separately). At diagonal column C1 contains directional derivative including p frame transport; G2900 qualitative immersion already implies this rank4 limit, but quantitative margin is nontrivial. All rank statements real matrix also apply over complex.

200 numerical direct plus/minus evaluations matched parity matrix within 4.45e-15 (not exact proof by numerical equality). Random chart samples 4000 each, optimize 40 smallest starts with Nelder-Mead. Numerical optimized min singular 0.0539243 chart0 and 0.001048217 chart2 at c=1 (near-diagonal narrow bottleneck), NOT certified infimum. This found substantially smaller margin than earlier G2910 ratio survey (different normalizations and limits). Preserve numerical minima as upper bounds only.

## G2926 — Exact quaternion atlas and frame swap

R(q) rational quaternion rotation numerator N divided by D=w²+x²+y²+z². Exact N^T N=D²I, det N=D³. Right multiplication by quaternion i sends (w,x,y,z)->(-x,w,z,-y) and frame (m,d,q)->(m,-d,-q). This interchanges k+ and k- and replaces p_± and shared q by their negatives, preserving both TT basis tensors at the interchanged state. Thus C0 unchanged, C1 sign reversed, singular values invariant. Any unit quaternion has a largest magnitude component; if index1 or3, apply this swap to move it to index0 or2, then global quaternion sign puts that component positive. Divide remaining components by largest component. Two rational charts (coordinate0=1 or coordinate2=1), each xyz in [-1,1]^3, D=1+x²+y²+z², cover all unordered direction pairs and all diagonal and antipodal limiting frames. Last coordinate t=2c-1∈[-1,1]. This proves complete domain coverage -- not an arbitrary sampling of SO(3). Exact pair-data identity also checked in abstract matrix algebra.

## G2917-G2919 — Exact polynomial coefficients, unsuccessful affine interval pilot

G2917 constructs CSE C++ polynomial evaluation header (304 temporaries, 32 outputs). All coefficients dyadic rational exact; generator asserts. G2918 first attempt affine Taylor-1 enclosure per entry propagated through expanded polynomial formula and rational quaternion rotation. Proposed pseudoinverse accepted only if interval PC-I infinity row norm <0.8. At 100,000 tests breadth-first depth15/16, zero passes; enclosure too pessimistic. Negative computational conditioning result, no rank failure or collision inferred. Retain script and exact output; warning not best method.

G2919 common-denominator polynomial P_chart=64 D^4 C, since high formula degree ≤4 in frame entries, each normalized rotation numerator degree2, and t=2c-1 produces only dyadic coefficients cleared by 64. Each of 32 polynomial entries has degree ≤8 total xyz and ≤4 in t, coefficient table indexed by 825 monomials. Generator explicitly substitutes each frame monomial and D^(4-degree) over QQ and checks integer coefficients exact binary64 magnitude <2^53. Table 5662 nonzero entries each chart, max abs integer14592; 200 numerical crosschecks <=5.33e-15. Table deterministic SHA256 in G2924. Derived coefficient table generated locally, not stored in repository; regenerate using Python G2919 command before C++ covers. G2924 independently evaluates six rational chart points exactly (three per chart incl boundaries), and performs four successive exact dyadic split checks per chart with Fraction, all passed. This addresses coefficient generation and split identity, rather than using approximate numeric agreement as a proof.

## G2920 — Validated compact chart polynomial cover with Taylor coefficient bounds

Root polynomial tables are exact integer binary64; each dyadic box polynomial is represented in local normalized coordinates xi∈[-1,1]^4, coefficients c_e plus a certified uniform error radius for each of 32 entries. Split on dimension j by xi_j=(sign+xi'_j)/2; coefficient transform binomial(k,l) sign^(k-l)/2^k, exact dyadic constants. Absolute weights of entire expansion of each monomial sum to 1; at most 9 summands per coefficient, so total sup polynomial error of computed child coefficients bounded by gamma_20 times parent coefficient l1, plus prior error restricted to child. Implemented with conservative slack eps=2^-40, not machine epsilon; binary64 RN u=2^-53, operations finite under small root coefficients and bounded depth, subnormal absolute error covered by additive slack. Norms/l1 upper computed with outward extra margin eps*(1+sum), then nextafter toward infinity; at most825 summands. All center inverses merely floating proposals, no reliance on accuracy. C++ compiled -ffp-contract=off -fno-fast-math, asserts IEEE754 + FE_TONEAREST. Input dyadic coordinates exact to max depth54 (individual splits less than that; bounds computed with margin). Exact cover accounting by integer leaves per depth; chart fraction sum 2^(-d-1), not physical solid-angle fraction or probability.

For each subbox propose P left pseudoinverse from center chart polynomial. Compute coefficient sums of PC-I; low-degree terms preconditioned before absolute value to preserve cancellations, higher terms bounded by |P| times entry tail l1 (orders2,4 and all 825). Entry error includes propagated coefficient radius and rounding guard eps*(1+r+mag), where mag bounds sum of products in absolute value. At most825 accumulated dot products of length8; standard gamma_n (<= approx 2e-13) below guard 9.09e-13, with additive slack for absolute underflow. Accept only infinity norm <.95; for accepted box sigma of true C >=(1-err)/(2||P||inf *64 Dmax^4), computed with outward guards. Otherwise subdivide, no inference of singularity. Pilot 128 tasks cap500 each, 64,000 tests, 31,435 pass, certified chart fraction .02725628018379, min certified lower .0026508215 on covered subset. Not full.

## G2921 — Stronger symmetric orthonormalized rank test

Propose Q,T from modified Gram-Schmidt with reorthogonalization on center polynomial (QT relation not assumed accurate; treated as exact floating constants). Test symmetric part of Q^T P_chart T relative to I. Each symmetric entry is dot with weights (Q_ki T_lj+Q_kj T_li)/2, rounded weights w; absw encloses magnitude of both original products' half-sum of absolutes, and eps*mag guard covers weight construction and dot/accumulation rounding. For low-degree coefficients apply weights then absolute; tail bound via absw; include propagated uniform coefficient error. E symmetric nonnegative entrywise upper bound of absolute residual. For any positive v, spectral radius(E)<=max_i (Ev)_i/v_i; five power iterations propose v, each ratio bounded outward independently. Hence actual symmetric residual operator norm <= certified err; accept only err<.95. Strict positivity implies T invertible and P_chart full column rank, without assuming numerical Q orthonormal. For x=T y, (1-err)||y||² <= y^T Q^T P_chart T y <= ||Q||_F ||P_chart x|| ||y||, ||x||<=||T||_F||y||. Thus sigma(C)>=(1-err)/(64 Dmax^4 ||Q||_F ||T||_F), computed guarded. This is rigorous under explicitly stated IEEE754 finite arithmetic, standard gamma bounds, software correctness pending independent audit. No unchecked solver convergence accepted.

Pilot cap500/128 tasks, 64,000 tests, 31,554 pass, fraction .08385908603668 (3x previous), min .001771295 on covered subset. Expanded cap16000: 1,128,432 tests, 564,196 pass, fraction .92202699556946754, min .001163225985 on covered subset. Expanded cap120000: 1,746,002 tests, 873,053 pass, exact certified fraction 66467749/67108864=.99044664204120636; unresolved 641115/67108864=.00955335795879364; minimum certified lower .00013183740337587726. Every gap task-cap, no maxdepth54 unresolved or demonstrated rank failure. G2925 further budget extension retains explicit dyadic frontier if any.

## G2922 — Boundary covers and an antipodal quantitative collar

Specialize exact integer chart polynomial t=-1 (antipodal c=0) or t=+1 (diagonal c=1); sum integer coefficients for t exponent, exact binary64 since <=5 coefficients max14592. Freeze last coord, split remaining three, same rank test and exhaustive chart partition. Antipodal cap3000/128 tasks: 38,308 tests, 19,218 pass, FULL YES, certified sigma(C) lower .0093615939891069765. Diagonal cap5000: fraction .98871602723375, min .0001563711295; cap60000: exact fraction 2141932097/2147483648=.99741485761478543, min .00002828110097 covered subset; incomplete (task cap). Diagonal qualitative rank already known G2900. Retain unfinished boundary cover honestly.

G2923 derivative bound ||partial C/partial t||2 <=1260 from exact polynomial monomial L1 coefficient bounds in frame variables all <=1 and c∈[0,1], sqrt32<6. Thus antipodal full boundary lower safe gamma=1/128 implies whole collar |t+1|<=1/322560, cos(alpha)<=1/645120, sigma>=1/256. This is a rigorous continuum including arbitrarily near antipodal directions, not only endpoints. Boundary-specific not general bandwidth.

## G2923 — Pair inverse transfer and conditional four-plane retarded band

Using midpoint TT bases, define B0=(basis_+ + basis_-)/2, B1=(basis_+ - basis_-)/(2s). Exact Frobenius Gram matrices diag(2c^4-2c²+2,2c²) and diag(2c²,2), both op norm <=sqrt2. Let y=(a-b,s(a+b)), e=||E-F||_F, m=max(||E||_F,||F||_F), d_chord=2s. Then E-F=B0(a-b)+B1 s(a+b), e<=2||y||, m d_chord=2s sqrt2 max(||a||,||b||)<=sqrt2(||s(a+b)||+s||a-b||)<=2||y||. If sigma(C)>=gamma>0, ||raw diff||>=gamma||y||. Weighted static readout epsilon=||delta T4_0||; G2859/G2903 row weights >17/375 and rolled even sqrt2 factor gives vector norm ||raw diff||<=sqrt2*375/17 epsilon<32 epsilon (diagonal row weighting, no extra sqrt8 factor). Thus e, m d_chord <=K epsilon, K=64/gamma, same constant, valid for complex via real matrix singular values. Includes equal k limit s=0 and arbitrary complex discrepancies, zero tensor competitor (state nonzero as usual).

Retarded centered time bound from G2876/G2904: loss <= A |omega|+B omega² with A=2(20.236+45.109)K, B=2(7776+24624)K. For gamma=1/1000, K=64000, dyadic |omega|<=1/16777216 about5.96e-8, loss .49855752; gamma=1/10000, K=640000, |omega|<=1/268435456 about3.725e-9, loss .31158982. Exact rational arithmetic. Conditional until a corresponding globally valid gamma, applies on any certified pair family. Antipodal collar and 99.04% chart subset have explicit restricted pair bands (G2927). No physical Hz or detector sensitivity.

## G2925 — Task-limited global expansion, explicit frontier

Repeat G2921 with cap1,000,000 per initial task and depth54, retain full dyadic coordinates and depth of every unresolved leaf. 2,848,015 rank tests, 1,424,061 validated leaves. Exact covered fraction 1120240141129353/1125899906842624 = .99497311823291401, remaining 5659765713271/1125899906842624 = .005026881767085989. Only unresolved initial task 101, chart2, hit cap, 21 pairwise-disjoint frontier boxes; no depth-cap boxes. Minimum certified sigma lower 3.74668496989159e-05 over covered region. Explicit frontier printed as binary64 hex dyadic centers/widths. No assumption that the frontier is benign.

## G2927 — Exact dyadic fraction accounting and restricted frequency transfer

For G2921 cap120000, safe dyadic sigma floor 1/16384, K=1048576, |omega|<=1/536870912~1.8626451e-9 (loss .255254142) on certified pair boxes ONLY. Exact antipodal full boundary gamma=1/128, K=8192, halfwidth1/4194304~2.384e-7 loss .255284; collar gamma=1/256 from derivative bound. Diagonal incomplete cover safe gamma=1/65536 there. Script Fraction verifies each covered+uncovered=1 and no use of rounded volume to label full.

## G2928 — Resume ONLY frontier, validated adaptive truncation and complete closure

Read exact hexadecimal dyadic frontier boxes from G2925 output, reconstruct each directly from original root table by dimensionwise dyadic translations, asserting exact center, widths and depth. Reconstructing in different split order valid: exact polynomial restricted to same box with fresh conservative error bound. Partition each input frontier box into 16 additional subboxes (start=4); independent worker tasks. Adaptive truncation: only when all entry tail4 l1 upper <1e-6 (or tail2 <1e-8), remove coefficients of total degree>4 (or>2) and transfer full certified tail l1 to uniform entry error, with same outward guard. Subsequent translations cannot increase total degree, so ignore removed terms, preserving validity. The faster method began as a separate whole-chart test, cancelled without using any unfinished results; targeted resume is the certified run.

Pass1: 21 frontier boxes, input volume exactly G2925 remainder, 336 tasks cap100000 depth60. 597,983 rank tests, 299,141 validated leaves, covered new fraction 11318617842981/2251799813685248 = .0050264760544842524, remainder 913583561/2251799813685248 = 4.0571260173649648e-7, 37 exact frontier boxes across three cap-limited tasks (244,259,266). Min certified sigma lower 3.0293322628396529e-05 on newly covered subset.

Pass2: read these 37 boxes, reconstruct same root chart restrictions and split each into 8 additional subboxes (start=3), 296 tasks cap150000 depth62. 363,020 tests, 181,658 validated leaves, covers input remainder EXACTLY, zero frontier, FULL YES, min certified sigma lower 2.7612184890308392e-05. No maxdepth boxes. These are full interval certificates, not sampling, stopped at actual completion.

## G2930 — Numerical check of difficult frontier (not proof)

For 21 frontier centers from G2925 use Nelder-Mead minimization of unweighted compact matrix smallest singular value. Best numerical sigma .0010482170026114453 at chart2 (x,y,z,c) approximately (.06653152,-.09647885,-.69710005,1), consistent with G2916 near-diagonal upper bound. No lower bound inferred. The validated cover, rather than this optimization, is the basis of global theorem.

## G2931 — Combined complete global rank certificate and uniform four-plane retarded interval

Independent exact Fraction accounting reproduces three stage volumes:
- G2925 new cover 1120240141129353/1125899906842624, remaining 5659765713271/1125899906842624, frontier21.
- G2928 pass1 new cover 11318617842981/2251799813685248, remaining 913583561/2251799813685248, frontier37.
- G2928 pass2 new cover 913583561/2251799813685248, remaining exactly0, frontier0.
Sum exactly1, not rounded. Validate dyadic widths (powers of two), center grid and chart bounds, depth equals sum split exponents, frontiers pairwise disjoint in interior, each later frontier in exactly one prior frontier, and volumes agree with open leaf sums. Each C++ resume additionally asserts exact reconstruction of the actual input box, subdivides it exclusively, and counts every leaf as certified or unresolved. All zero unresolved combines with exact quaternion coverage G2926. 3,809,018 rank tests, 1,904,860 validated leaves across the three *production* runs (pilot and separate boundary tests excluded), minimum displayed validated local sigma lower across cover 2.7612184890308392e-05. Choose rational uniform gamma=1/65536=2^-16≈1.52587890625e-5, deliberately below every certified lower value (large slack vs decimal display). Therefore the full compact 8x4 unweighted normalized secant matrix has rank4 and sigma_min>=gamma over BOTH charts and limiting boundaries. **Global four-plane static injectivity closed by computational interval certificate**, pending independent audit of code and arithmetic guards. Applies to all nonzero complex TT states, equal direction handled by full column rank of C0, distinct directions by rank4 identity. No phase floor. At coincident direction a=b yields identical state; zero tensor at different directions not distinguished by convention, excluded as original. This independently bypasses the G2915 ordinary secant ideal; no claim that ideal was Gröbner-eliminated.

By G2923, e,m d_chord <=K epsilon, K=64/gamma=4194304. Retarded common-clock loss A|omega|+B omega², A=13703839744/25, B=271790899200. Exact rational gamma floor and dyadic |omega|<=1/2147483648=2^-31≈4.656612873077393e-10 gives loss .25525396518525667, retaining >.7447 of static pair distance uniformly all pairs. More directly |omega|<=9/10^10 gives loss .49333845093462836, retaining >.5066; |omega|<=10^-9 gives loss .5481538615508992, still positive distance >.4518. The conservative half-retention width is thus at least 9e-10 dimensionless. This is the first explicit all-source four-plane interval with no phase floor in this static-based approach, superseding source-specific G2904 bound (different scope/method). It is a conservative mathematical bandwidth, not practical frequency, not apparatus noise or physics prediction.

**Decision:** Previously open unconditional four-plane static uniqueness and explicit uniform finite-frequency inverse band now have a completed computational certificate under stated hypotheses and arithmetic implementation. Independent audit mandatory before promotion to externally certified ledger theorem. Next gate: request fresh audit of generated polynomial tables, C++ outward roundoff guards, dyadic frontier partition and pair-distance transfer; independently rerun production chain. Then improve quantitative lower bound/width (min numerical ~.001 vs conservative certified 1.5e-5); do not overstate engineering significance. Earlier discriminant-12 caustic/finite-fiber geometry remains exact, full-response inverse shows caustic is resolved globally by even channels.

## Reproduction instructions

Use Python3/SymPy/NumPy/SciPy (numeric optimization only in G2916/G2930), g++ C++17, OpenMP, IEEE754 binary64 round-to-nearest, no fast-math/no FMA contraction. OPENBLAS_NUM_THREADS=1 for Python. Generate coefficient file with `python cone2919_polynomial_chart.py`; SHA256 6441d819d12254513618fb49adf6897fcc37f4e80ce0b99e022dd2b12e7f3054 (G2924 exact checks). Generate CSE header with `python cone2917_codegen_secant.py` (header also committed for affine pilot). Production chain, using output filenames exactly as below (stdout only; progress to stderr):
 
```
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math cone2925_targeted_rank.cpp -o cone2925_targeted_rank
OMP_NUM_THREADS=8 ./cone2925_targeted_rank 1000000 6 54 > cone2925_targeted_rank_results.txt
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math cone2928_resume_truncated_rank.cpp -o cone2928_resume_truncated_rank
OMP_NUM_THREADS=8 ./cone2928_resume_truncated_rank 100000 4 60 cone2925_targeted_rank_results.txt > cone2928_resume_truncated_rank_results.txt
OMP_NUM_THREADS=8 ./cone2928_resume_truncated_rank 150000 3 62 cone2928_resume_truncated_rank_results.txt > cone2928_resume2_rank_results.txt
python cone2931_combined_cover.py
```

Other cover runs: compile G2918/G2920/G2921/G2922 similarly (G2918 without required OpenMP); G2918 args 100000 48; G2920 args 500 6 54; G2921 args 500 /16000 /120000, then 6 54; G2922 args 3000 6 54 anti, 5000 6 54 diag, 60000 6 54 diag. All stdout deterministic (parallel order only affects stderr). Exact rational scripts G2923/24/26/27/31 verify algebra/accounting. G2930 numeric search conditional untrusted. Derived coefficient table regenerated rather than committed, no binary executables committed; hashes below for payloads.

## SHA-256 manifest

28a7ad390e5b6e03e6bf283d0185c8545493f110ec8afe36f154ca5a3565b4cc  cone2916_compact_secant.py
7c5f76142424a66fb78187b9342059f568d2fd2bfaa670e88cecd50beac4bfce  cone2916_compact_secant_results.txt
a09de84bfe18000107230da12731d773bc55b7d52fb031c56e871d8411ecd90c  cone2917_codegen_secant.py
bdd49dde04f2d30f9dd62134ffe360882d424cf9fdb37bde6bb593687ad9a463  cone2917_codegen_secant_results.txt
4d958a25161470532321431eaa55767a298523d82f3b0d36756888e80694fc63  cone2917_secant_eval.hpp
3f91516dea7dff7e1c8c1ae9babf6dcf69dd36102abf875fd04be09ac19d0721  cone2918_affine_rank.cpp
821ae1770bb6494a8533aa0d7ef24195f75ae923e98b12f2317624844171bdf5  cone2918_affine_rank_pilot.txt
58add82ca8fc9e0bfa2a5cd2d3f5b9d2cfa392ec0f97f072026b7b486ff26e98  cone2919_polynomial_chart.py
0891cff1b23c8d42226e05ff543427455e62b136deb93d9f35c757e04a6ba7e9  cone2919_polynomial_chart_results.txt
0a05464f887731fa8435f27d6781359f9c0604c2d9c3fcf10733fe47896ecaba  cone2920_polynomial_rank.cpp
caaf6be8554ff5042349c5b8e1bd6feed97e6e07847907e2f8fe3b0a5de5f18f  cone2920_polynomial_rank_pilot.txt
95987b45a7a06ad3587dc200f066f048b7133d58679e33bc5cd3963086b23672  cone2921_symmetric_rank.cpp
dc2878ad568868a2da644955806e2cdd812565801537f9d5ecab11e6363fd241  cone2921_symmetric_rank_full_results.txt
13f1029be6489d2bd3c7a86f1fcac57e534f0d424fad43976304320c393a4360  cone2921_symmetric_rank_pilot.txt
fadd3be9ec3b6a59193a33786d66707bed5e3a43b79e5ba5dab024dae1fbcc62  cone2921_symmetric_rank_results.txt
503a940e99f1aaeb910e5b83897ab49344b65bfdea2d9c8449e1185693e82ee1  cone2922_antipodal_results.txt
db9544c8c6077963c1a235d698ea8cc830852804c9ea4c0e880a217c29e5992b  cone2922_boundary_rank.cpp
8332f5872bfb43a49f0d197f3bc7f5eefee513678ad909bf0b9c554732abc09a  cone2922_diagonal_full_results.txt
31734261b196a9be656750ae570435a578aaf28c70f2e35c3b2ad3fa8a378dc4  cone2922_diagonal_results.txt
3b794815d74407e9fc503e2da5d4cd8bae9bffc1e8dedb26b45bb0060dddbfd2  cone2923_pair_bandwidth.py
ff0e797bf55571df0e4cbab589765db8c47b903bd2f52f71511b5faa28e19ede  cone2923_pair_bandwidth_results.txt
0b81199659508049205770c4e4c52f1d61f1778d5891a7f1f6b923043f1a27ba  cone2924_exact_chart_audit.py
db6d338f0001c8288163279c29b079c7ac75a8fba83559591843e1695b11fb17  cone2924_exact_chart_audit_results.txt
c21370bda433d8b581cbfbd046d660c78cd3b9a89ba5b6535411098c98631000  cone2925_targeted_rank.cpp
f4bc42f995b07601dc89e5fca866e14967dcc0a7a3295399f565ff0681b5000d  cone2925_targeted_rank_results.txt
ec3f5edd578f053532b65e8c0639ff61597119332cc27f5660e2091bf8d7144d  cone2926_quaternion_cover.py
1730759ca455c39c811a421d5096990c6791d52a2f8b6e9f56065d4c0875a79c  cone2926_quaternion_cover_results.txt
b00f6c78244fa992b3c9b35f77bd99de4d06f63d37008296cec4b07f9705e0c0  cone2927_exact_cover_summary.py
d413f29eebb50d05d4c5319efaf92aed2e0d225b2ee5dd3c351d411414dfd560  cone2927_partial_cover_summary_results.txt
90e269ecebf84374d2a71a7ab72b5629a52f614ae21ab5d51e1f0aef29280fbc  cone2928_resume2_rank_results.txt
fbece391a48b07a4c8c3844bb59ac14d60ace9c7fead07eade8cc7e49b44889c  cone2928_resume_truncated_rank.cpp
192d15fe984409091d0a08bfeda36e0b6c2a6e3b06bb647e48ba714dd15cd155  cone2928_resume_truncated_rank_results.txt
163429feb90bee5248f03b801b9d7c610a95c4f94d2865a7150fcea4552e60a1  cone2930_frontier_search.py
15fb4e84ba8440ab8d0dd3e2e4d4101ab335161845d72bf62a1e448b48ff956e  cone2930_frontier_search_results.txt
3b4eda579782c02d4c9fda2fa19db3ebc213792299c3d6a5e7b9a57279410cb9  cone2931_combined_cover.py
31d3c4f709a191a60f3445291d7520320d8a7a51e0500576aa2b4750a55c0870  cone2931_combined_cover_results.txt
b34ae3297bfb6f8c605142345d759a760d7c52cf3ad241dc97b50571f64b4a32  cone2931_combined_partial_results.txt
