# Cone Derivation Ledger v15.2921 — Gravity: global 9e-5 floor, certified stationary root, and weak-collar localization (G2987–3001)

2026-12-29. Additive continuation from Gravity v15.2900 (a181925). External Audit Round829 v15.2919 (1bf6cc9) confirmed G2975–2986, all 17 note files and global 8e-5 certificate, zero errors; latest liveness v15.2920 (f2ea2bd). Audit noted the previous v15.2900 number collided with an earlier liveness file; we preserve both older files and use next free version v15.2921, checking the live branch and version at commit. Same normalized compact four-plane/eight ideal readouts, actual squared weights and signed TT direction/amplitude model. No physical gravity measurement, strain sensitivity, real detector calibration or G claim.

## G2987, G2989–2990, G2993–2994, G2997 — FULL global floor 9e-5

Use Round829-confirmed componentwise nonsymmetric inverse cover G2976, no change to matrix, weights or acceptance proof. Target 9e-5 (downward-reported accepted lower strictly above rational target). Exact dyadic volume accounting:
- G2987 start depth6, 128 tasks, cap10000 depth62: 807926 tests, 403932 accepted (51826 componentwise), 190 open frontier boxes, remaining 11674377/134217728.
- G2989 resume190 →760 tasks, cap20000 depth64: 380437 tests, 190579 accepted (87708 componentwise), 39 frontier, remaining 6928575073/8796093022208.
- G2990 resume39 →312 tasks cap80000 depth64: 429212 tests, 214745 accepts (208830 componentwise), 34 frontier, remaining 672471757/562949953421312.
- G2993 resume34 →272 tasks cap160000 depth64: 415325 tests, 207792 accepts (207739 componentwise), 13 frontier, remaining 22825975987/1152921504606846976.
- G2994 resume13 →104 tasks cap200000 depth64: 284162 tests, 142133 accepts (142116 componentwise), no unresolved.
G2997 exact Fraction accountant: each frontier dyadic, inside chart, disjoint interiors, unique containment in preceding frontier; depth histogram and frontier volume match, summed covered fraction exactly1. Total 2,317,062 tests, 1,159,181 accepts, 698,219 by new componentwise method. Minimum guarded local lower 9.0000018214328285e-5. FULL global floor g=9e-5, pending new external audit. This upgrades audited 8e-5, ninefold over earlier 1e-5. No inference of minimizer location from this global positivity cover.

With previous audited retarded perturbation <= (6|omega|+129600 omega²)||y||, |omega|<=6.5e-6 gives exact retention >=.5058266666666666 of static norm. Improvement 1.1016949x vs audited 5.9e-6 half-band, 8.02469x vs 8.1e-7, 7222.22x first 9e-10. Model-normalized omega, not hertz.

## G2988 — Exact Krawczyk-style contraction certificate for boundary stationary root

At t_q=1, split actual weighted Gram G=C_raw^T W C_raw, with lambda candidate smallest squared gain. Let A=(G-lambda I)[1:,1:], b=G[1:,0], w=(1,-A^-1 b), n=w^T w. Define scalar Schur S=G00-lambda-b^T A^-1 b. If A positive and S=0, G-lambda I positive semidefinite rank3 by congruence, hence lambda the simple smallest eigenvalue. F=(S_x,S_y,S_z,S) where S_i=w^T G_i w, S_lambda=-n. At fixed lambda, w_i=(0,-A^-1 (G_i w)[1:]), w_lambda=(0,A^-1 w[1:]), so exact Jacobian upper-left S_ij=w^T G_ij w - 2((G_i w)[1:])^T A^-1 ((G_j w)[1:]), cross S_i,lambda=2((G_i w)[1:])^T A^-1 w[1:], last row (S_i,-n). Normal S_t=w^T G_t w. These formulas hold throughout any box where A positive.

Exact fixed-point interval arithmetic with integer endpoints in units 2^-160; addition exact, multiplication min/max endpoint products rounded by integer floor/ceil, division endpoint rational min/max rounded outward, inclusion preserved. Polynomial table integer coefficients collapsed in t_q=1, normal derivative coefficients summed with t exponent; derivative polynomials for all spatial first/second derivatives computed exactly; f=(64D^4)^-1, f_i/f=-8q_i/D and f_ij/f=80q_i q_j/D²-8 delta_ij/D. Exact rational weights enclosed outward. A positivity via 3 leading principal minors, cofactor inverse with interval determinants. No numerical eigenvalue/inverse assumption.

Five mpmath Newton proposals at point intervals produce dyadic center c, then arbitrary dyadic preconditioner R proposed by midpoint Jacobian inverse. Verify F(c), and J(X) interval on box X=c+[-r,r]^4. Let rho=||I-R J(X)||_infty bounded by exact nonnegative row sums, d=||R F(c)||_infty. If rho<1 and d+rho r<r, map M(u)=u-R F(u) is a contraction mapping closed box strictly into itself, by mean value. Unique fixed point, and R nonsingular because R J(c) invertible by residual <1; thus F=0. Radius error <=d/(1-rho), independently rounded upward on fixed grid. The exact arithmetic tests, not the Newton proposals, certify. At root A positive, Schur zero, simple eigenvalue lambda, S_i=0 implies lambda_i=0. Tangential Hessian lambda_ij=S_ij/n at stationary point. PD via Sylvester. S_t<0 implies lambda_t=S_t/n<0. Thus strict constrained local minimum on t_q=1 with t_q<=1: nearby tangent perturbations raise lambda, nearby t<1 raises lambda by monotonicity and continuity.

Trials r=2^-28,2^-32 fail contraction and Hessian test (rho55.77,3.48585), reported, not promoted. r=2^-36 closes: rho<=.217865847, d/r~5.56e-28, PD S_ij and S_t<0. Exact coordinate center numerators /2^160:
  98208910140780244045311656518183243949759793921
  -137895060289957536521543800801452517069929334704
  -1043538560321641388184626306665492938847538906121
  12264890914660835361042139303793539892424
Root infinity-distance numerator <=15110060014 /2^160. Exact sigma bracket with denominator 10^32:
  9160774480423575633192279039 <= scaled sigma <= 9160774480423575633192279040
(non-strict enclosure verified by exact squared comparisons). Approx sigma*=9.160774480423575633192279039e-5; this certified point provides global upper witness, not proof of global attainment. Combined global bracket ratio upper/lower ~1.01786383116 (less than 1.8% gap relative lower). Exact root uniqueness only within contraction box in (x,y,z,lambda) at t_q=1.

## G2991–2992, G2996, G2998–2999, G3001 — Global complement of audited weak collar

Chart2 outer collar B from G2970 center (17,-25,-183,255)/256, halfwidth 1/256 each, t_q∈[127/128,1], depth32. Exclusion partition generated exactly from roots of both charts, cyclic split to depth6, then split only cells containing B to depth32; discard B only. 153 included boxes, disjoint interiors, no interior overlap with B, exact combined chart relative volume 1-2^-33=8589934591/8589934592. Closed boxes cover complement of B (shared faces allowed). Same G2976 method at rational target 9.1609e-5 > new strict local root gain. For threshold proof no extrapolation from sampling or omission of other weak basins.
- G2992 initial complement 153 tasks cap10000 depth64, 924026 tests, 461942 accepts (106395 componentwise), 295 frontier, remaining 190468992213675/2251799813685248.
- G2996 resume295→1180 tasks cap20000 depth64: 760989 tests, 380821 accepts (280263 componentwise), 342 frontier, remaining 22843390604082745/36893488147419103232. 185 depth64-open boxes; incomplete, honest depth-cap failure.
- G2998 generate depth88 variant by replacing only MAXD=64 with MAXD=88 in G2939 source (storage and cap), and switching G2976 include. No changes to acceptance or rounding. Dyadic split ratio16 permits max width/min width<=32, so width exponents near depth88 remain <=26 (well below exact binary64 dyadic center/width precision limit); all actually accepted depths <=70. Resume342→1368 tasks cap40000 max88: 746704 tests, 373997 accepts (369140 componentwise), 78 frontier, remaining 29306572163829/4611686018427387904.
- G2999 resume78→624 tasks cap150000 depth88: 312546 tests, 156585 accepts (156497 componentwise), zero unresolved. 
G3001 exact cover accounting on complement and explicit initial partition: 2,744,265 tests, 1,373,345 accepted, 912,295 componentwise; minimum guarded lower 9.1609004952128575e-5, all covered fraction exactly8589934591/8589934592, no unresolved. Certified strict local root inside B (coordinate interval inclusions checked), upper<target. Therefore **every global minimizer in the two-chart representation is contained in B, up to the established chart symmetries**. Compactness and continuity guarantee existence. No claim it is the precise stationary root or that all minima have t_q=1, since uniqueness outside contraction box within B has not yet been established. B contains 2^-33 of two-chart coordinate volume (not intrinsic sphere measure or physical probability). Maximum pair separation in B 2 acos(255/256) approx10.13186 degrees. All this new cover pending audit.

## G2995 — Exact root frame and deviation from planar fold

Map chart2 root through quaternion ratios (w,x,y,z)=(q0,q1,1,q2), rotation matrix rational /D. Fixed-point intervals enclose m,d,q columns. Mean direction m≈(-.9823826756407367,-.18688025014330212,.00022518286811511472), tangent d≈(-.060885461589495544,.31891994610665353,-.9458239944843667). Exact signs m_x<0,m_y<0,0<m_z<.0003. Diagnostic angle to negative x ~10.77078 degrees, elevation ~.012902 degree above xy plane. Hence the certified local root is close to but not exactly on earlier planar fold. This is a mathematical direction-frame diagnostic, not optical hardware angle or physical detector tolerance.

## G3000 — Tangent curvature and normal increase at the actual root

Replay fixed interval eval with sharply contracted root enclosure. H=S_qq/n at root, exact shifted H-3e-6 I leading principal minors positive; approximate .1423922676792,.0001466738964133,6.6001962653e-11. Normal lambda_t=S_t/n exact rational brackets (-5.474928e-7,-5.474927e-7), approximate -5.474927756446383e-7. IFT implies a smooth local tangent-stationary branch as t varies (H invertible), differentiating stationary optimized lambda gives same lambda_t at endpoint since lambda_q=0. With t_q=2cos(alpha)-1, optimized local branch squared gain rises A alpha²+O(alpha^4), A=-lambda_t>0. This strengthens earlier point-only G2977/G2982 to exact stationary root, not all collar points.

**Decision:** Global floor 9e-5 closed, global minimum bracket against rigorously certified strict local root <1.8% relative to lower bound. Global minimizer now confined to exceptionally small, previously predicted weak collar. Mathematical open gate: rigorously exclude every additional low stationary branch throughout B, including interior t<1, or certify a uniform Schur convexity/normal derivative region and complementary exclusions. Only then promote exact root to global minimum. No physical experimental claims. Independent audit G2987–3001 requested.

## Reproduction

Use existing G2919 table and G2976 executable compiled per v15.2900. Python3 mpmath (Newton proposal only), integer fixed-point interval exact tests. OPENBLAS_NUM_THREADS=1. Run:
```
OMP_NUM_THREADS=9 ./cone2976_componentwise_cover 10000 6 62 0.00009 16 > cone2987_global_9e5_results.txt
python cone2988_stationary_krawczyk.py > cone2988_stationary_krawczyk_results.txt
OMP_NUM_THREADS=9 ./cone2976_componentwise_cover 20000 2 64 0.00009 16 cone2987_global_9e5_results.txt > cone2989_global_9e5_resume_results.txt
OMP_NUM_THREADS=9 ./cone2976_componentwise_cover 80000 3 64 0.00009 16 cone2989_global_9e5_resume_results.txt > cone2990_global_9e5_resume2_results.txt
python cone2991_exclusion_partition.py > cone2991_exclusion_partition_results.txt 2> cone2991_partition_summary.txt
OMP_NUM_THREADS=9 ./cone2976_componentwise_cover 10000 0 64 0.000091609 16 cone2991_exclusion_partition_results.txt > cone2992_complement_results.txt
OMP_NUM_THREADS=4 ./cone2976_componentwise_cover 160000 3 64 0.00009 16 cone2990_global_9e5_resume2_results.txt > cone2993_global_9e5_resume3_results.txt
OMP_NUM_THREADS=4 ./cone2976_componentwise_cover 200000 3 64 0.00009 16 cone2993_global_9e5_resume3_results.txt > cone2994_global_9e5_resume4_results.txt
python cone2995_stationary_frame.py > cone2995_stationary_frame_results.txt
OMP_NUM_THREADS=9 ./cone2976_componentwise_cover 20000 2 64 0.000091609 16 cone2992_complement_results.txt > cone2996_complement_resume_results.txt
python cone2997_cover_accounting.py 0.00009 global cone2987_global_9e5_results.txt cone2989_global_9e5_resume_results.txt cone2990_global_9e5_resume2_results.txt cone2993_global_9e5_resume3_results.txt cone2994_global_9e5_resume4_results.txt > cone2997_global_accounting_results.txt
python cone2998_build_deeper.py
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math cone2998_componentwise_generated.cpp -o cone2998_componentwise_deeper
OMP_NUM_THREADS=9 ./cone2998_componentwise_deeper 40000 2 88 0.000091609 16 cone2996_complement_resume_results.txt > cone2998_complement_deeper_results.txt
OMP_NUM_THREADS=9 ./cone2998_componentwise_deeper 150000 3 88 0.000091609 16 cone2998_complement_deeper_results.txt > cone2999_complement_resume2_results.txt
python cone3000_stationary_curvature.py > cone3000_stationary_curvature_results.txt
python cone2997_cover_accounting.py 0.000091609 complement cone2992_complement_results.txt cone2996_complement_resume_results.txt cone2998_complement_deeper_results.txt cone2999_complement_resume2_results.txt > cone3001_complement_accounting_results.txt
```
Generated C++ files and executables not committed. Numerical proposal center may vary across mpmath versions; exact proof checks always rerun. SHA256 new artifacts:
1b27f7e531dc19721b653cf84c56fdfc5c7e4c1bba24b8af3f2ba531cf5bb9c7  cone2987_global_9e5_results.txt
7a446d654b7b051ed6fb65b0def41871bcf1cb6a476458878b7496ee559f5090  cone2988_stationary_krawczyk.py
19b0d2933ec12198b80439673016f582e099839148428d9289206f2d8e919aba  cone2988_stationary_krawczyk_results.txt
555677b75e9a8228066e16c85e643ff0376c12130a25698567ed509c0d328b9a  cone2989_global_9e5_resume_results.txt
111f25dd57fa191c93b9dabcb28ad8c4f1746225a6146517bf031fab129451b6  cone2990_global_9e5_resume2_results.txt
0ac21d8a31a875d0eaaa480fcd469eb3860157d0607183ee8690bcee0e46a08f  cone2991_exclusion_partition.py
bafc8a8cf4d3023478cbbf24b1dee6fb167e6df75f6768ec50c06cdb2e2a1c01  cone2991_exclusion_partition_results.txt
4fde49bfed9fe4d2f782719e82e6c556a3e15f0db3f085d203365eca001dd6a7  cone2991_partition_summary.txt
93579b0e41d51781b1125072db1c055b83667fcb2e3ef0c418762b37dbe6fd36  cone2992_complement_results.txt
1f4b1c8f6a256eed7f0f5f3311b731c1cf3ccd35e7ef508e6fe967159d24d6b2  cone2993_global_9e5_resume3_results.txt
7b12d7fe0bec331082a4bb1ff1daffbb0147ad0f44d0e846ba6b41776e2f0d1a  cone2994_global_9e5_resume4_results.txt
11e084f903ad15f226f62d054c8669ef744643111c0be398d73c746dea98f5d3  cone2995_stationary_frame.py
48261b3a5928cf9e723a541ab07430182a5b6ace4356b17d04fdbcf9c71f5013  cone2995_stationary_frame_results.txt
3c0d9a68d83e0ac3d3fd5cc2f1663ac1e6d0eaa810f7084d995d224ca28881e0  cone2996_complement_resume_results.txt
a6c060fa2f59182a5d4d8de2bbfeccf19df2c2eca465ed7424d0cbacc6acdcb6  cone2997_cover_accounting.py
4a468a5476b94fb2b5b3fa5d7443439ea1f4e52a9961f8efb9458a0d4e43e9b3  cone2997_global_accounting_results.txt
3654e7f97fe330e60fc80ba06d39af71eeb4531da6a3c09ae62ac070cc795e04  cone2998_build_deeper.py
3c5695fa489855f9f92669ad9dc75a78225275aa7c4ff6179b9342f97dab7af0  cone2998_complement_deeper_results.txt
89f7fef5bc94dfb9f3a3465b284228a3f86acec2861fb8aea561f3100dc12e9b  cone2999_complement_resume2_results.txt
215b3761963829fcd40399886700d66bafecd2d167dfc55b15c4985923e4e273  cone3000_stationary_curvature.py
2cfba010b1f5f8647088b705e172682b626fa83ebc450e88eb243ed3246b7f7d  cone3000_stationary_curvature_results.txt
78ed49c21a9b9fa0c163c6bef795331cd1fd15eb5734f6cce5f7c067589f2ccd  cone3001_complement_accounting_results.txt
