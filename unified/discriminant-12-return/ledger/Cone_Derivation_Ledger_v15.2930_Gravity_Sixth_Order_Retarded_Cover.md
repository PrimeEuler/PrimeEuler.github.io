# Cone Derivation Ledger v15.2930 — Gravity: sixth-order retarded cover and explicit local continuation (G3027–3032)

2026-12-29. Additive continuation of Gravity v15.2929 (4253ab1). Initial and pre-ledger HEAD checked: R831 is still latest substantive external audit (verified through G3020); G3021 onward pending external audit. Same dimensionless ideal normalized four-plane compact secant. Neither dimensional gravity calibration nor physical instability is claimed. Global transition remains OPEN.

## G3027 — exact orthogonal moment compression and order-six uniform tail

G3011's exact symbolic moment generator rerun to n=6, D-degree 5,7,9,11,13,15,17 and term counts 50,119,230,394,621,921,1304; f0 and f1-12f0 exact checks retained. Each signed ray pair is equivalently decomposed into even and odd responses in n=D² with G3021's rational W_j. Exact monic weighted Gram-Schmidt on 1,n,...,n^5 per parity, with all cross-inner-products exactly zero and positive norms. Degrees 0,1 span nuisance space; degrees 2–5 span the orthogonal residual. With h_i(n) these latter polynomials, the normalized row functional on D^d uses <h_i,n^((d-j)/2)> / sqrt(3 <h_i,h_i>) if d has parity j and otherwise zero. Eight rows per plane, stacked over four rolls, is an isometric realization of the full 32-dimensional output. No extra projection loss. Coefficients computed for every moment through degree 17 in D, combined with (-i omega)^n/n! in fixedpoint 2^-160 intervals on the exact rational slab

    omega in [172100973157893/25000000000000000,
              172100978157893/25000000000000000]
          = .00688403902631572 ± 1e-10.

Use k_z²=1-k_x²-k_y² to reduce all projected polynomial monomials; this is exact on each endpoint direction and in compact parity algebra. 1390 coefficient interval rows, exported as integer endpoints /2^60. Each coefficient enclosure includes its full omega-slab variation. Corrected first generation range from d<14 to d<18 before proof/survey; no results using the incomplete table. Regenerate the moment table from G3011; generated SHA included below.

Generalize the audited G3016 remainder (same G2873/G2876 bounds U=6, alpha magnitude 48, beta magnitude 72, respective chord Lipschitz 60 and 144, phase chord Lipschitz 6). Taylor remainder for exp on imaginary axis uses integral remainder; derivative wrt real u uses corresponding order-one-lower remainder. For truncation after moment N (alpha exponent degree N, beta exponent degree N-1), define

    r_E = 48 U^(N+1)/(N+1)! + 72 U^N/N!
    r_k = 60 U^(N+1)/(N+1)! +
          (48*6+144) U^N/N! + 72*6 U^(N-1)/(N-1)!.

Same compact parallelogram/secant and whitened plane constants as G3016 yield ||A-A_N|| <= 24(r_E+r_k)|omega|^(N+1), including alignment by analytic continuity. For N=6 exact constant 11197440/7, upper at slab endpoint 1.1719902918062325e-9, rigorously <1.2e-9 (exact Fraction comparison). This is a uniform bound over the full two-chart domain, including exact antipodal t=-1. No restrictive local jet norm hypothesis on 1-c² needed for this operator-value bound.

## G3028 — degree-two Taylor-model box lower bounds

Each real scalar represented as degree<=2 multivariate polynomial in normalized local h in [-1,1]^4 plus uniform absolute remainder. Quaternion chart coordinates are dyadic centers plus dyadic halfwidth h. Rational rotation denominators are D=q.q>=1; expand inverse by exact identity around fixed binary center D0, 1/D=1/D0-delta/D0²+delta²/D0³-delta³/(D0³ D). Remainder bounded using D>=1. Truncated multiplication transfers degrees 3,4 and operand residuals into error using coefficient L1 norms by degree. Evaluate moment polynomial in parity algebra a+b s with s²=1-c², so no division by separation including t=±1, and apply orthogonal polynomial projected component rows from G3027. Frequency coefficient intervals include entire slab; Taylor variables only geometry. No numerical quadrature for the cover.

For lower bound propose complex Q (32x4) and T (4x4) by center modified Gram-Schmidt with reorthogonalization. Independently enclose symmetric/Hermitian part H=Herm(Q* A_N T) on each box using all Taylor coefficients plus guarded remainder; bound ||H-I|| by maximum row-sum of symmetric entrywise absolute-error bounds. If e<1, injectivity of T follows and for every unit vector u, ||A_N u|| >= (1-e)/(||Q|| ||T||); use guarded norm ceilings from fixed binary64 Q,T Gram, no assumed orthogonality. Subtract uniform 1.2e-9 retarded operator error. This is a full-rank positive lower bound, not a stationary search. The cover uses proposed split axis from linear Hermitian coefficient sizes with max anisotropy factor four. Reserved branch neighborhoods (chart2 halfwidth .03 around each proposed center) may be skipped only when wholly contained; none were reached in budgeted runs.

Arithmetic validation implementation: IEEE binary64 FE_TONEAREST, no fast math/FMA, exact dyadic box splits and input table scaling with one outward ulp after conversion; polynomial sums/products and L1 norms guarded with 2^-43*(1+absolute magnitude bounds) plus outward nextafter (well above gamma for <=30 elementary operations); complex Hermitian sums with 256 weighted terms per coefficient guarded by 2^-35*(1+accumulated magnitude+residual), including weight rounding and contraction. Gram norm ceilings similarly guarded. Uses platform IEEE sqrt and library complex abs/hypot with errors within guard; audit should independently inspect rounding guards and platform behavior. Numerical Q/T, split decisions and replay do not by themselves establish a bound. Thread-local parity relation and matrix; no shared model state under OpenMP.

Probes (G3028): at chart0 (x,y,z,t)=(.27,-.18,.61,.7), box halfwidth .016 lower .04753 and width .032 lower .001375; width .064 fails (Hermitian error>1). Chart2 same coordinates width .016 lower .01736, width .032 fails. Illustrates cover cost and dependency limits. The method is not efficient enough to claim full cover.

## G3029 — first budgeted cover and independent replay

Independent direct G3014 (24-node Gauss) numerical replay on 32 points across both charts, including exact aligned/antipodal endpoints, random points, both minima: max Gram entry discrepancy 2.054e-15, max singular discrepancy 2.693e-15. Point Taylor model includes slab coefficient error (maximum per-entry remainder 5.60e-10). Two truncated gains .000376620440458792 and .000376620440460813. Agreement supports representation, does not substitute for interval proof.

Target gain .000377, 128 initial dyadic tasks (depth6), cap300 tests per task, max depth50. 38,400 tests; 18,620 accepted, 1,288 open leaves; exact accepted relative two-chart parameter volume 149195/8388608 = 1.77854299545%; exact open volume complementary. No reserved leaves. Min accepted lower .00037714482989388445. Budget exhausted; no global lower claim. Frontier saved for reproducibility.

## G3030 — explicit parametric local continuation and transverse order

Use G3025 Schur system independently for aligned and separated branches, treating frequency as parameter rather than another unknown. Binary128 point residual evaluated at stored joint center. Fix dyadic midpoint-inverse preconditioner R and choose anisotropic box radii from enclosed coordinate frequency derivatives. For slab |omega-omega_center|<=h, contraction checks are scaled ||I-R D_x F|| and center displacement ||R F(center,omega_center)|| + h ||R F_omega||, with latter enclosed by mean value along frequency at fixed coordinates. Exact row sums and inequalities in Fraction. Congruence P (dyadic numerical eigensolver proposal) verifies positive tangent Hessian by ||I-P^T H P||<1 instead of raw determinant cancellation. Strict negative normal derivative for aligned branch remains required. Verified boxes contain the exact joint-root coordinate enclosures from G3025.

Aligned branch derivative approx (2.84820,2.20414,-30.97820,2.93589178e-5), separated (.0712853,.0213055,.1861327,-.3597866,4.10141120e-6), in respective homogeneous chart coordinates followed by lambda. Wider tested slabs fail contraction/Hessian requirements. Aligned success at h=2^-44: strict contraction norm <=.180878, displacement <=.250126, Hessian congruence residual <=.178882, face normal strictly negative. Separated success at h=2^-36: contraction <=.166365, displacement <=.269662, Hessian residual <=.123862. Exact checks, display rounded outward generously. Common explicit halfwidth 2^-44=5.684341886080802e-14 around dyadic G3025 center. Uniform slope difference enclosure approximately [2.5248594370e-5,2.5266418848e-5], strict positive sign. Together with exact equality root interior to common slab, proves unique transverse crossing of these two local branches throughout that slab (exactly one equality; both remain strict local minimizers). Does NOT exclude third branch globally or prove uniqueness of all stationary points elsewhere. Width is a certified lower bound on branch-continuation range, not physical bandwidth.

## G3031 — longer budgeted global exclusion

Same validated Taylor cover, cap2000 per each of 128 tasks; 256000 tests, 127493 accepted, 1142 open leaves, no reserved leaves. Min accepted lower .0003770342893765531. Accepted relative chart volume 789663899/8589934592 = 9.192897693719715 percent; complementary unresolved relative volume 7800270693/8589934592. Parameter chart volume, not Haar measure or probability. Cap exhausted; coverage incomplete. Frontier preserved. Both capped runs are independent fresh covers from root and percentages must not be added. The current direct Taylor-model re-evaluation is too costly for global proof at required levels; optimize restriction rather than repeatedly inflating arbitrary caps. Recommend common-denominator chart polynomial (degree <=20 in quaternion chart, at most degree 10 in t) and inherited translated coefficient restriction machinery, or more efficient local high-order Taylor models with static part evaluated separately. Near the candidate minima, use stationary exclusion or preconditioned Hessian continuation rather than brute gain-only boxes.

## G3032 — verified uniform feasible upper and exact cover accounting

Use G3028 matrix mode at fixed feasible aligned coordinates, numerical smallest right singular vector proposal, then exact binary rational representation of each coefficient midpoint, radius and complex vector component. For each output row bound real and imaginary parts of product by |center|+sum of entry error times respective component magnitude. Exact sum of squares and exact vector norm squared. Result polynomial squared-gain ratio bounded by ~1.418431544721046e-7; exact inequality ||A_N v||/||v|| < .0003767-1.2e-9. Thus full true gain at this feasible point < .0003767 uniformly over G3027 slab. With lower threshold .000377, every accepted box strictly excludes a global minimizer for every frequency in slab, not merely at the crossing. Certified gap in accepted boxes >3e-7 absolute gain from this upper comparator. Exact dyadic accounting passes for both covers: tree identity leaves=128+tests-accepted; positive in-cube widths, product widths=2^-depth, unique saved open boxes, exact sum accepted+reserved+open=1 and frontier volume/counts match. The larger run excludes 9.19% of chart parameter domain; 90.81% not yet excluded. No global transition theorem.

## Reproduction and manifest

G3011, G2988, G3014 and G3025 dependencies unchanged, Python3 SymPy/NumPy/SciPy/mpmath, GCC C++17 OpenMP binary64. G3024 and G3022 prior interval executable builds as in v15.2929. Numerical proposals may vary by platform; independent validator must replay actual exact/guarded checks, not compare rounded sample values.

```sh
export OPENBLAS_NUM_THREADS=1
python cone3011_retarded_moments.py 6 > cone3027_moments6_build_results.txt
python cone3027_projected_moments.py > cone3027_projected_moments_results.txt
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math cone3028_taylor_cover.cpp -o cone3028_taylor_cover
./cone3028_taylor_cover probe > cone3028_probe_results.txt
OMP_NUM_THREADS=7 ./cone3028_taylor_cover 300 6 50 .000377 .03 > cone3029_partial_cover_results.txt
cp cone3028_frontier.txt cone3029_frontier_300.txt
python cone3029_projection_replay.py > cone3029_projection_replay_results.txt
python cone3030_parametric_branches.py > cone3030_parametric_branches_results.txt
OMP_NUM_THREADS=7 ./cone3028_taylor_cover 2000 6 50 .000377 .03 > cone3031_partial_cover_results.txt
cp cone3028_frontier.txt cone3031_frontier_2000.txt
python cone3032_upper_and_accounting.py cone3029_partial_cover_results.txt cone3029_frontier_300.txt cone3031_partial_cover_results.txt cone3031_frontier_2000.txt > cone3032_upper_and_accounting_results.txt
```

SHA256 (generated moment table regenerate rather than commit; projected interval table and frontiers included):
```
96553dcfb361f0509c35fa1df2fea9d9f20285ec59a274dd6929203cb9af0c1b  cone3011_retarded_moments_n6.txt
798e62c8486760233ec24dbf605844ba6e5a119005cc0e1356598f6b45fc9abc  cone3027_moments6_build_results.txt
3636ac9fbeb14c73c9239c832dc3531badb7b0493c3537c918d3f0af38081762  cone3027_projected_moments.py
fcdc7add8bbd169ff8b5ea40078b5736eb5ef433d60d882adef2117fc4f31f84  cone3027_projected_moments_results.txt
6bf6e0bb995ce75cbbe99ede4926785ba01c00d700f4ab34ed3a91d143d8383e  cone3027_projected_moments6.txt
e4b2d1e26f1948630aea3edd4ec8c43c638c63f584d55113400e8237d40768f8  cone3028_taylor_cover.cpp
6396bfb12f964c4dde79dff02c4539759a242421d562522e8fa2fc6f415e6a67  cone3028_probe_results.txt
eab498d4687708f73f9b0ecb5d6cc3d08427fbceb2b8cde6919120ff8ea76e4e  cone3029_projection_replay.py
ecdc0f6fa2fe293f77eb59831afecade175e6f1f42241e5bb61cbcf71c154670  cone3029_projection_replay_results.txt
1629e2073157d5c690a23873287df598b30a5e5edaab1845172dc4c0e0a757e5  cone3029_partial_cover_results.txt
e99ae0441fd3f78a2ae1ac7901e1b9a7536b354f895ba5ac4ea62f78846e7848  cone3029_frontier_300.txt
cb51096a8bfd9cc6f4e3906f908b7b319c5fe8c7d76d4913e0303fdb9a5d0147  cone3030_parametric_branches.py
3234146efe97a9f1f3c3a8a2e5695e2b301113754cee5d6c3054b92f10f77b0a  cone3030_parametric_branches_results.txt
cbc4f7129297dd33d083e03312c6af6a148435d169f58066bf40671c1fd24cc1  cone3031_partial_cover_results.txt
9437262ce80eac21185452919db3b421cf4a2ab10d5e9e5373c2c2995f0fb938  cone3031_frontier_2000.txt
2d06260f3168e6ef59a492f0577e03524184639bb0e916ba6b0d49723d62a097  cone3032_upper_and_accounting.py
bcb0decd4845b87015bf61a07a4a28dbb61c6851809a8f00882ec874e97512aa  cone3032_upper_and_accounting_results.txt
```
