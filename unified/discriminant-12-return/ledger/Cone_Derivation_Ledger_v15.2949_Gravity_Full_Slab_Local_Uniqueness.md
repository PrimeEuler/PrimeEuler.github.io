# Cone Derivation Ledger v15.2949 — Gravity: correction to threaded root serialization, projected/rotated Schur jets, full-slab local uniqueness (G3034–3040)

2026-12-30. Read and integrated Sandbox return v15.2934 (13618f1) and External Audit R832 v15.2932 (ae5ea29), R833 v15.2935 (f85deb5). R832 independently reproduced G3021–3032 and found zero errors; R833 confirmed Sandbox construction/negative benchmark/frontier, with one terminology correction (power interval enclosures are not tight exact ranges on sign-straddling boxes). A new, independently discovered serialization issue in G3025 is corrected and replayed below; prior source not silently modified. Latest liveness v15.2948 (138a99f), no newer substantive audit at initial check. Same normalized four-plane full retarded compact secant. No physical calibration/experimental or dimensional-gravity claim. Global transition remains OPEN.

## Sandbox return disposition

G3033-SB successfully constructed the D^10 two-chart numerator (19481 monomials, 3652832 nonzero coefficients; independently regenerated and hashed in R833). Its global monomial-range cover was materially worse than G3028's factored Taylor model: matched cap300 0.0027788% vs 1.778543% accepted; ~1.45x slower per box. Resume added only 0.00647974 percentage points despite 571000 further tests. Combined exact accepted relative chart parameter volume 103575781954673/1125899906842624 = 9.199377433570621%, unresolved 90.80062256642938%. No reserved leaves yet. Keep validated accepted boxes and polynomial construction; do not rerun independent global monomial ranges at larger caps. Correction per R833: monotone-corner recursive power enclosure is valid but not necessarily tight when a coordinate straddles zero.

## G3034 — exact frequency-ordered projected polynomial moments

Re-use G3011's exact moments n=0..6 and G3027's exact weighted orthogonal ray basis, but retain frequency powers separately, combining cancellations as exact rational numbers BEFORE division by sqrt(3 norm^2). The normalized row projection of each monomial in signed D is its exact weighted inner product per parity. Also export the eight-by-six per-parity signed-ray residual projection weights h_i(n) W_i / sqrt(3 <h,h>), enclosing square roots by integer isqrt at 2^-160. Reduce k_z²=1-k_x²-k_y² exactly and collect rational coefficients (same sphere identity as G3027). Multiply coefficients by (-i)^n/n! (real signs, imaginary selector n%2). Exact numerator rational accumulation followed by outward dyadic square-root division gives 2367 nonzero ordered coefficients, per order 17,64,153,297,447,608,781. Independent reconstruction over the frozen frequency slab overlaps every G3027 exported coefficient interval; max midpoint difference 8.674e-19. Generated table deterministic, regenerate rather than commit (~795 KiB); SHA below.

## G3035 — full projected operator jets with high-order correction and fixed right metric

Use G3022's degree-two scaled interval jet algebra (variables x,y,z,t,omega with scale 2^-8), but evaluate low-frequency moment polynomial after exact orthogonal ray projection. Aggregated complex frequency-polynomial coefficients are interval jets, not frozen point/constant frequency. All compact parity coefficients are evaluated in a+b s, s²=1-c²; no division by separation.

Recover the exact full retarded integral with high-order correction: alpha times exp terms n=7..16, and -i omega beta times exp terms n=6..16. The alpha Taylor polynomial and beta Taylor polynomial formerly integrated by G3022's ten-node rule (degree <=19 in segment coordinate) equal the sum of these high terms and the exact ordered moments n<=6. Preserve G3022's uniform jet-tail enclosure for omitted exp terms n>=17 in both factors, using the asserted submultiplicative parity jet norm; no approximation omitted beyond that bounded tail. High terms are integrated separately on each signed ray then projected with the matching G3034 orthogonal row functionals. Thus output has the same full weighted Gram as G3022 (32 normalized orthogonal output rows), no projection loss. Fixed complex right matrix T is applied to the residualized transfer *before* Gram formation, then all 21 coefficients of T* G T enclosed. Exact rational inputs, binary80 outward primitives and full derivative scaling follow G3022. This removes both early low-moment projection cancellation and the worst weak-mode cancellation in forming the Gram.

## G3038 — threaded decimal precision defect discovered and corrected (executed before final G3036–3040 certificates)

G3025's Python function dec(a)=str(Decimal(a)/Decimal(S)) set Decimal context precision=200 in the importing main thread, but G3025 system() evaluates both branches via ThreadPoolExecutor. Worker contexts default to precision 28. A point decimal can therefore be rounded before it reaches binary128 parsing: a one-ulp outward binary128 conversion does not by itself certify the original dyadic endpoint. Even though the discrepancy is tiny compared with the reported bracket width, it was not explicitly bounded, so the old *exact integer brackets* should be superseded. R832's byte replay did not detect this input-serialization issue. It is not evidence of a different physical or mathematical crossing.

New cone3038_exact_decimal_replay.py uses localcontext(precision=200) for EVERY conversion and asserts exact equality of the serialized decimal rational with a/2^160. Worker probe confirms old conversion not exact and new conversion exact. Original G3025 source preserved; wrapper replaces its conversion function only in the replay process. Frozen original G3025 joint center, same binaries, same formulas and exact Krawczyk checks rerun. At radius bits 46 all conditions pass again:

    contraction 0.0021798726560438558
    displacement 1.589224247816317e-08
    both Hessians PD; normal and slope difference strict, unchanged at reported precision
    corrected omega interval (divide both integers by 2^160):
    [10061034308410260386601111025819224464172637434,
     10061034308410260386642459781187633689823709796]
    corrected lambda interval (divide both by 2^160):
    [207303712688110460610237082511894384037737,
     207303712688110460771755658169742921737239].

The corrected intervals are ~0.022% wider about the identical center; they support the same displayed omega=.00688403902631572 and lambda=1.4184295617123158e-7. Root existence, uniqueness in original box, strict local minima and transverse equality all independently re-established by exact input replay. Use corrected exact bracket/error numerators in all new work. New G3036–3040 use the exact conversion wrapper; G3037 supersedes the narrower G3030 parametric result. Request Audit review of this correction; do not silently rely on earlier exact integer brackets.

## G3036 — rotated Schur scalar and first explicit local collars

For each branch let T be a fixed binary-rational proposal from the eigenvectors of the full center Gram (strong columns divided by sqrt(lambda_j-lambda_center)). Do NOT assume unitary T or replace metric with I. Verify K=T* T positive definite by exact interval leading-minor checks, so T invertible. Write H=T* G T - lambda K, B=H_tail,tail positive definite, and v=(1,-B^-1 H_tail,0), S=H00+H_0,tail v_tail. Then n=v* K v>0. Schur derivatives at fixed lambda:

    S_i=v* H_i v
    S_ij=v* H_ij v - 2 Re[(H_i v)_tail* B^-1(H_j v)_tail]
    S_lambda=-n
    S_i,lambda=2 Re[(H_i v)_tail* B^-1(K v)_tail].

At S=0, eigenvalue is simple smallest by PSD rank3 under invertible congruence. Verify all Gram first/second-jet interval entries at each frozen point overlap the independently computed old G3024 full binary128 Gram jets transported by T*·T. New long-double projected/rotated center jet interval widths <=1.01e-14, old transported widths <=1.13e-22, max midpoint discrepancy <=1.78e-15. The new advantage is much tighter box variation, not higher point precision.

On common G3030 frequency halfwidth 2^-44, use corrected root bracket + |d lambda/d omega|<3e-5 from G3030 (root-box containment unaffected by corrected errors; G3037 replaces this small slab proof), test geometry cube halfwidths 2^-18,2^-21,2^-24,2^-27. Aligned t restricted inward [1-r,1]; separated xyzt unrestricted within its homogeneous chart. Validate positive tangent Hessian via congruence to identity as in G3030 and strictly negative normal S_t/n for aligned. Both pass at 2^-27=7.450580596923828e-9 (aligned residual .939736, separated .233291; earlier wider attempts fail). Larger than branch root box and useful preparatory local result. Final full-slab collars in G3039 supersede these preliminary smaller-slab tests.

## G3037 — full frozen frequency slab parametric continuation

Rather than computing a new center residual, leverage the corrected exact G3038 joint root enclosure. For each branch fix dyadic preconditioner R (numerical inverse of midpoint Jacobian of stationary Schur equations including lambda). Unknown x=(xyz,lambda) for face and (xyzt,lambda) for interior; frequency separate. Choose scaled radii from twice estimated coordinate-wise frequency derivative and width; verify exact root box containment. On target rectangle bound E=I-R D_x F, M=R D_x F, V=R F_omega (full interval). Since F(x_*,omega_*)=0 at exact corrected root, mean-value bound for all omega in slab:

    |R F(x0,omega)|_i <= sum_j |M_ij| delta_j + |V_i|(h+delta_omega),

where delta are corrected joint root coordinate error radii, h=max distance of slab endpoints from frozen center. Scaled contraction norm + scaled displacement <1 exactly in Fraction; no point-residual approximation needed. Validate B>0 and positive tangent Hessian, negative aligned normal, slopes by fixed metric formulation.

Both branches pass first trial, entire frozen slab .00688403902631572 +/- 1e-10 (exact rational endpoints included, outward fixedpoint representation in boxes JSON).
- aligned: contraction <=.389046, scaled displacement <=.500428, Hessian congruence residual <=.403392; coordinate radii ~5.6964e-10,4.4083e-10,6.19564e-9,lambda radius 5.87179e-15; normal strictly negative.
- separated: contraction <=.001124, displacement <=.500899, Hessian residual <=.000965; radii ~1.42571e-11,4.26110e-12,3.72266e-11,7.19574e-11,lambda radius 8.20283e-16.
- common slope difference enclosed approximately [2.5256492365e-5,2.5258520853e-5], strictly positive, so exactly one equality of these two stationary branches throughout slab, the corrected G3038 root. Both remain strict local minima. Frequency halfwidth 1e-10 is ~1759.2 times the prior G3030 common 2^-44. Scope: not global crossing. Exact radii, frequency and slopes (2^-160 numerators) in cone3037_wide_parametric_boxes.json.

## G3039 — strict minimizer inequalities on full slab and explicit collars

To prove more than stationary root uniqueness, fix omega in full slab and lambda=the corresponding branch value (within exact G3037 lambda radius). For entire geometry collar B remains PD and Schur scalar S(x,lambda,omega) has positive definite tangent Hessian (congruence test). For separated branch, S has stationary zero at exact branch and is strictly convex on convex collar, so S>0 at every other geometry in collar. For aligned branch, S(x,1) strictly convex stationary zero on face; S_t<0 throughout collar implies S(x,t)>S(x,1) for t<1. Hence S>0 at all other geometries. By invertible congruence and Schur positivity, G-lambda I is positive definite there, i.e. strictly larger smallest eigenvalue than the branch's. This proves unique minimizing geometry *within each collar* uniformly over slab, not just isolated stationary point. Entire parametric root box is inside each collar (asserted).

Separate wider trials fail; successful collars:
- aligned halfwidth 2^-27 with one-sided t; congruence residual <=.940089, normal slope in approximately [-2.022774e-6,-1.998038e-6]. Max stationary branch displacement bound 6.195641e-9 < radius 7.450581e-9.
- separated homogeneous halfwidth 2^-25 = 2.9802322387695312e-8; congruence residual <=.933265, max displacement 7.195732e-11 < radius.
At fixed each omega, both strict constrained local minima and strict minimizers in these boxes. Common transverse crossing from G3037.

## G3040 — canonical separated collar for exterior integration

The separated homogeneous center has z<-1. Right-i quotient rechart F(x,y,z,t)=(-y/z,x/z,-1/z,t), an involution (G3019). Exact dyadic interval evaluation of canonical center and inverse images shows canonical chart2 box of halfwidth 2^-26 around mapped center (-.03992269345652078,-.11944161553886179,.9222907314172841,.9117158202393219) lies wholly inside G3039's homogeneous halfwidth 2^-25 collar; full parametric root box maps inside this canonical collar. All canonical coordinates remain in [-1,1]. Aligned canonical radius 2^-27 unchanged. Exact centers provided as 2^-160 intervals in results. Thus collars usable by exterior cover, although much smaller than the proposed .03 reserve neighborhoods.

## Next steps

Global exterior still OPEN (R833-confirmed 9.199377% excluded). Do not confuse full local frequency slab with global coverage. Broad exterior cover outside .03 reserve boxes can use the frozen .000377 gain target, but a fixed threshold above branch gains *cannot* close arbitrarily close to these much smaller certified collars. Need stationary/Schur-sign exclusion in the intermediate annuli using the exact retarded derivative evaluator, and broad exterior acceleration via **shifted/subdivided local polynomial basis** preserving coefficient cancellation (not independent monomial ranges). Can hand back to Sandbox the G3033 second-stage local-translation method, preserving prior accepted volumes and measuring benchmark. Gravity retains local annular exclusion. No further global claim.

## Reproduction / manifest

G3011 moment n6 table from v15.2930, G3021 constants, G3022 and G3024 binaries built with prior flags, G2988/G3025/G3030 dependencies unchanged. New scripts with thread-safe exact decimal serialization, exact interval/Fraction tests; numerical midpoint proposals may differ, thread output ordering may vary (separate face runs concurrent), no proof relies on byte-identical proposal ordering. Replay G3038 **first** to produce corrected root bracket for G3036. G3036 final outputs generated after correction and use corrected bracket. Initial G3037 transform loader stopped on rounded decimal strings generated with worker context 28; fixed the input serializer and reran, not used as results.

```sh
export OPENBLAS_NUM_THREADS=1
python cone3038_exact_decimal_replay.py > cone3038_exact_decimal_replay_results.txt
python cone3034_ordered_projected_moments.py > cone3034_ordered_projected_moments_results.txt
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3035_projected_rotated_jet.cpp -o cone3035_projected_rotated_jet
python cone3036_conditioned_schur.py > cone3036_conditioned_schur_results.txt
python cone3037_wide_parametric.py > cone3037_wide_parametric_results.txt
python cone3039_full_slab_collars.py > cone3039_full_slab_collars_results.txt
python cone3040_canonical_collar.py > cone3040_canonical_collar_results.txt
```
SHA256 generated order-moment table (regenerate, not committed) and new research artifacts:
```
b7fd2fbb6ace4653eb4b8dd758713352ea4253c3cf6a666dd27ebf353daddddf  cone3034_ordered_projected_moments.txt
9d6ed09cbbb01783c9bb9e7d7c896863ed8913dd7a8b1e46cd38cc7f1b57db45  cone3034_ordered_projected_moments.py
7f33361ed25f2e0aa75a7d433b2fe33684abb90404f8d740c6efe33b01114d01  cone3034_ordered_projected_moments_results.txt
563575e3afd9d2b83875753f1dbb4db8a0a95366f95e742fdf30ed9bd349acd0  cone3035_projected_rotated_jet.cpp
4c0c23617458e9fc53bcc92db19de97f4806c749ae302039cc437b5ebf19107f  cone3036_conditioned_schur.py
558d6aba8062d0fdb6b202ed3a5d6449a0d19d9455658dbabf22a5987976504d  cone3036_conditioned_schur_results.txt
ac1f4c4753e20fa65cab68644e980f8b3d2a7394e9cb6a051d2f444334464a8c  cone3036_transform_aligned.txt
26170e6ad3382c7a4926e217b1612fccfa1396c45338db4a0fd110dc8caef0d0  cone3036_transform_separated.txt
427d87299c6859c6e4affade40eb6940d2457019ad1ba53a3e2658de45342b0c  cone3037_wide_parametric.py
8fffa80b699fe78347c0b07952c6ab6990a08fd28aea9c8574bec80e93900338  cone3037_wide_parametric_results.txt
b180a965514b0b7d053ab3e33b24bc32aa1bf7488003708131aeedf7391860b5  cone3037_wide_parametric_boxes.json
342ee0b9e5f0cc61529ed3a1722ca5bfff76870a81cb336623c3a2df0f01e22f  cone3038_exact_decimal_replay.py
389aca176d0b48951ae7a24de60b3657a6a11080b0d2236d2124113f7aba258c  cone3038_exact_decimal_replay_results.txt
05e9e91deace4aaad13559e7484b6558b402889f2c7b0bb56984f7fd7b950252  cone3039_full_slab_collars.py
649a06cac1b234530ed996beca8752104e26432b1809d35329613ec7874c35b1  cone3039_full_slab_collars_results.txt
7dcea746dbafbabe691b01dfcc53a900a9449108f874bbb313c2ed72fe262d85  cone3040_canonical_collar.py
d82592874b350204e89fd901ddec3060248e7f8c49eb662e089797c24e6c3965  cone3040_canonical_collar_results.txt
```
