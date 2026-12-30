# Cone Derivation Ledger v15.2959 — Gravity: degree-eight full-retarded model, physical-coordinate hat PSD, exact frontier accounting (G3067–3075)

2026-12-30. Additive continuation from v15.2957 (a588fb756cf35b6471163b2681d0c37c50e7c86c). No new audit or G3041-SB exterior return on live ledger at start; R835 remains latest verified predecessor (G3047–3053). Preserve full-frequency slab, exact G3037 parametric branch and G3038 serialization, full retarded compact secant, frozen complex T, canonical charts and branch-specific lambda. No physical G/selector claim. G3059–3066 and these new gates await independent audit. During this run Sandbox v15.2958 (9fa9dd2b500def010ba862a4ad44563857b28140) landed; read before deposit. Its separate held-comoving clock-sign probe reports a clean negative and exact central-lapse cancellation (differential tail coefficient 280 -> 152.5632), and does not change this exterior construction. No clock-sign promotion or adoption of unreviewed stronger kernel assertions here. Deposit on current v15.2958 HEAD, additive only.

## G3067 — rigorous degree-eight Gram model at scale R=1/32

Change only DEG=6,N=210 -> DEG=8,N=495 and physical normalization scale R=1/64 -> R=1/32 in G3061 source. The same exact center/frequency/frame inputs feed the same analytic l1-tail operations, complete ordered low moments, checked Gauss polynomial high correction and bounded exponential remainder. Retain all degree<=8 monomials of the complex shifted Gram and determinant; output 5456 lines per branch (11 entries x 496). Run both using binary80 outward arithmetic, no FMA/fast math, increased stack limit (65536 KiB). About 5m15s each concurrently. Maximum omitted integral jet-tail bounds 1.6928176479e-31 aligned, 1.03684231322e-31 separated. No extrapolation from lower-degree model beyond its proven radius.

## G3068 — exact local/exterior disjoint accounting

Retrieve the pinned G3033-SB resumed frontier (v15.2934 commit 13618f1ef02660c4e81d26f7ed8e92df33876b43, payload cone3033_frontier_resume500.txt). All 19524 lines downloaded; SHA256 exactly 6691c2a386acee00d78b461b34f8015a9d54eb7c5fbc24b81cd9d921ec86d957, matching R833 and source manifest. Verify every leaf is in correct chart cube, positive halfwidths and exact product widths 2^-depth, unique, total open fraction 1022324124887951/1125899906842624. Disjoint partition provenance is the independently audited G3033 recursive tree. Intersect exact 2^-160 canonical collar boxes with each open chart-2 box; normalized intersection volume product of lengths/32 because two [-1,1]^4 charts. Verify the two collars disjoint, and each intersection sum <= leaf volume. Both G3066 collars wholly inside the open frontier (one leaf each); local resolved mass adds 0.0000014813851919194831 percentage points to 9.199377433570621% gain-excluded, yielding 9.199378914955814% locally-resolved-plus-gain-excluded. Local regions include the allowable minimizing branch points, hence not a uniform gain-threshold exclusion; preserve separate fields and do not add G3066 and G3075 again. Parameter domain volume, not Haar measure/probability.

## G3069 — determinant of retained H8 through degree twelve

Extend G3059's polynomial determinant calculation to degree 12, 1820 coefficients, by replacing input count 210->495, output DEG=12,N=1820, and using exact 4-bit-per-variable integer index map for exponent lookup instead of repeated linear search. Analytic entry remainders handled separately. If H=P8+E, E starts at degree 9; bound permutation telescoping remainder after factoring r^9 using d_ij(r)=weighted coefficient-l1 norm of P8 and E bound tau_ij r^9. Add explicitly retained degrees 9..12 of det(P8) and bound >12 tail. Intersection of low<=8 determinant coefficient intervals valid by identity of low coefficients. Take min with raw degree-eight det remainder cap. Preserve exact root constant/tangent zeros. All 2310 earlier shared complex coefficients per branch (4620 total) overlap after exact scaling by 2^degree.

At normalized radius 1:
| Branch | Raw degree-eight det tail | Refined coefficient cap tau(1) | Tightening |
| aligned | 4.754736873979443e-7 | 3.002695823749236e-9 | ~158.35x |
| separated | 1.8621272167974428e-7 | 1.1670186852875855e-9 | ~159.56x |

Corresponding physical error <=tau(r)||u||_inf^9; for quadratic growth use tau(r)r_cell^7 ||u||². At r=.5 new coefficient caps 1.5044036858809133e-9 aligned, 7.076196629695919e-10 separated. The 3x3 Gram corner remains uniformly positive at R=1/32 (B lower .3213997674378103/.5085346123556225). All calculations exact dyadic/rational after outward C++.

## G3070 — degree-eight localized hat matrix in curvature coordinates

Adapt G3065 to degree-eight retained polynomial (degree-six normalized curvature matrix), new scale, higher tail exponent. The polynomial substitution helper's degree setting is raised to eight only in this process. Retain exact dyadic V and Dp; greedy pair allocation and exact coefficient reconstruction unchanged. Additional aligned local normal budget: after global eta u_t² funded by negative normal linear coefficient -a, the residual on u_t<=0 funds any additional nonnegative coefficient delta<=a/r_t-eta where r_t bounds |u_t| on the cell. Choose min(a/r, a/r_t-eta) if r_t>0; subtract normalized negative rank-one matrix -delta (VDp)_{t,:}^T(VDp)_{t,:} from the tail penalty (i.e. add this PSD contribution to C). If r_t=0 no additional budget needed. This remains valid on actual feasible part of each cell; all comparison matrices tested at all cell vertices with exact interval LDL and interpolation remainder. No extra normal budget for separated.

At R=1/32:
- aligned rho=.625 fails depth-limited trial; rho=.5 passes 63 cells, 32 accepted, 0 discarded, depth 7, 153 vertices. Moving radius .015625 vs previous .009765625.
- separated rho=1 and .875 exceed 800-cell cap, rho=.75 passes 531 cells, 201 accepted, 65 disjoint, depth 12, 823 vertices. Moving radius .0234375 vs previous .015625.
These are valid interim results, improved below.

## G3071 — direct scalar annulus negative control

Use existing degree-six wide model, rotate scalar determinant polynomial with exact dyadic curvature frame, interval monomial range (even powers cross zero correctly), separate aligned inward linear contribution. Skip cell only when physical u interval wholly inside previous moving collar or disjoint. Otherwise test positive lower scalar determinant after localized analytic tail and fixed small quadratic growth. This removes requirement of a PD surrogate Q away from relevant ray, but direct scalar ranges retain enough cancellation loss to fail. At rho=.75 (2173 cells, 922 accepted, 17 inner, 142 disjoint at depth stop 32) and rho=.6875 (1565 cells, 640 accepted, 19 inner, 118 disjoint) interval lower remains negative on unresolved cells. No new collar certified; partial leaves not added to global coverage. Not proof of an actual negative determinant.

## G3072 — isolate effect of extra aligned normal budget at degree six

Same model as G3065, but extra cell-dependent nonnegative normal shift of G3070. rho=.75 and .6875 fail depth caps; rho=21/32=.65625 passes in 35 cells, 18 accepted, no discarded, 102 vertices, depth 5. Radius .01025390625 vs previous .009765625. Confirms the rank-one budget has measurable value independent of degree increase. Superseded by G3073.

## G3073 — physical-coordinate hat interpolation (avoid rotated box overcoverage)

Previous G3070 tessellates y boxes containing points not physically feasible even though each intersecting box's all vertices must be tested. Evaluate instead directly on exact physical u-cube (aligned t negative half-cube): C(V^-1 u). V is exactly a point dyadic matrix; independently invert using rational Gauss-Jordan with exact identity check. At each physical vertex compute exact rational y=A u (A=V^-1), enclose y by fixed-point intervals, evaluate C with those intervals, cache by vertex. No domain clipping or false exterior vertices.

Derive componentwise second derivative using chain rule:
    partial_{u_j u_j} C(Au) = sum_{i,k} A_{ij} A_{kj} partial_{y_i y_k} C(y).
Enclose y on the entire physical root box via interval A; compute absolute row bounds for each polynomial y-Hessian derivative from its monomials, multiply by |A_ij A_kj| and sum; keep exact rational rowwise bound D2[j,m]. For each physical rectangular cell with side lengths h_j,
    ||C(Au)-L_B C(Au)||_2 <= max_m sum_j h_j² D2[j,m]/8.
This is the same tensor interpolation proof as G3062 with the explicit chain derivative. At all 16 legitimate physical vertices test interval LDL for C minus locally bounded matrix tail, plus extra rank-one normal budget where aligned, minus (e_B+mu)I, mu=1/128. Exact binary splitting by greatest derivative-weighted interpolation error, constrained to side width >= max width/4, covers root when stack empties. The scheduling proposal affects efficiency, not soundness. Matrix margin and det growth conversion unchanged.

Final pass:
| branch | rho | processed | accepted leaves | max depth | unique vertices | max interpolation cap |
| aligned | 9/16=.5625 | 19 | 10 | 6 | 88 | .19685853462994557 |
| separated | 1 | 417 | 209 | 12 | 811 | .4477255561895298 |

Aligned .625 still failed limited depth (58 nodes, 20 accepted, 17 pending), no promotion. Separated now entire R=1/32 physical moving box, unlike G3070. No discarded leaves in either accepted partition. All arithmetic certified; failure not a negative mathematical sign result.

## G3074 — authenticated frontier stratification

Of 19524 open leaves, **1158 leaves at depth <=11 carry 793/1024 of total parameter volume = 77.44140625 percentage points**, or 85.28730757693226% of currently unresolved volume. Depth<=8 alone 128 leaves/25pp; <=10 736 leaves/67.138671875pp. Thus previous DFS task caps produce a heavily skewed frontier. For the broad-exterior G3041-SB return, consider priority by volume or independent shallower-box processing rather than equal per-leaf caps regardless of width. This is exact accounting, not evidence that these broad boxes already admit the target lower bound, and does not attempt the separate Sandbox assignment.

## G3075 — final fixed canonical collars, rigorous growth, disjoint frontier replay

Use exact G3051 transformation and growth rebase on G3073 with D=8,R=1/32. Positive corner bounds .6700331578842832 aligned / .5085346123556225 separated. Subtract full parametric root displacement, then dyadic bisection with exact canonical right-i chart involution. Verify every root position included, canonical boxes in [-1,1]^4 and mapped to homogeneous moving region. Keep earlier stronger growth constants inside their smaller domains.

| branch | previous fixed canonical G3066 | new moving radius | new fixed canonical | growth lower in homogeneous q |
| aligned | .009765618804359832 | .017578125 | .017578118804359832 | 10078887905444420515030282328811626603 / 2^160 (~6.89625e-12) |
| separated | .012584412056007615 | .03125 | .024830025071533673 | 29132892171328561546667912224793783936 / 2^160 (~1.99335e-11) |

Gain relative to G3066 ~1.8x / 1.973x. Relative to G3046 canonical 1151.9996x / 813.6303x. New fixed canonical widths represent ~58.59% / 82.77% of nominal .03 reserve halfwidth. Original reserve not closed in either branch.

Apply G3068 exact authenticated frontier intersection calculation again. Each new collar wholly in one open leaf; both collars disjoint. New total local-resolved contribution (including and superseding G3066, not adding twice) = 0.000021392345518142358 percentage points. Combined resolved (gain-excluded plus local candidate neighborhoods) = **9.19939882591614%**, remaining unresolved **90.80060117408387%**. Exact large rational numerators/denominators in JSON. Prior strict gain-excluded fraction remains 103575781954673/1125899906842624 = 9.199377433570621%. Local theorem establishes strict branch-wise growth inside collar, allowing branch itself; not a new uniform .000377 exclusion. Global crossing remains OPEN; broad exterior genuinely dominant.

## Next / audit

Independent audit requested: degree8 coefficient/tail proof including dyadic index map, G3070 normal budget, G3073 chain rule and exact inverse, root embedding and hash-pinned intersection accounting. Return to aligned residual annulus and separated canonical reserve gap (wider model or local centers rather than simply increasing cap). Broad frontier scheduling diagnostic G3074 is made available for Sandbox; no overlap with active G3041-SB assignment. No G/calibration/selector or Suzuki change. Negative controls and pending audit explicitly retained.

## Reproduction

From research-notes, retain all previous validated inputs including G3050 exact input files (regenerate from G3050 runner) and prior G3061/G3059 degree-six tables. Fetch exactly the pinned frontier payload from v15.2934; verify checksum before running any accounting.
```sh
export OPENBLAS_NUM_THREADS=1
sed -e 's/DEG=6, N=210/DEG=8, N=495/' -e 's/scale=0x1p-6L/scale=0x1p-5L/' cone3061_full_taylor6_wide.cpp > cone3067_full_taylor8.cpp
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3067_full_taylor8.cpp -o cone3067_full_taylor8
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3069_det_extension12.cpp -o cone3069_det_extension12
ulimit -s 65536
for b in aligned separated; do
 ./cone3067_full_taylor8 < cone3050_${b}_input.txt > cone3067_${b}_taylor.txt
 ./cone3069_det_extension12 < cone3067_${b}_taylor.txt > cone3069_${b}_det.txt
done
python cone3068_frontier_account.py cone3066
python cone3069_degree8_remainder.py
python cone3070_degree8_hat_psd.py
python cone3071_scalar_annulus.py
python cone3072_normal_budget6.py
python cone3073_physical_hat.py
python cone3074_frontier_depth.py
python cone3075_growth_rebase.py
python cone3068_frontier_account.py cone3075
```
Parallel log order, timings and heuristic frame last digits may vary. All acceptance tests exact/outward. New generated arrays (not committed) and authenticated input:
89936ae7b2e7e4ac34f46fefb94f27cc9d742d228c22f4e6a4b2968c33e2a258  cone3067_aligned_taylor.txt
b3d634f326381e7f8a4d410444a0c0ab2dadbca20476c246778877d8d1eafbe3  cone3067_separated_taylor.txt
4894bedeffcc3f146dd14f5bd101286966cf9d7ebeb98aa63fa4366c4e31defb  cone3069_aligned_det.txt
475ec7cbc54ba57e8b5d784420bbb451c04b85c96d8f1b39aa01a4defa2f065e  cone3069_separated_det.txt
6691c2a386acee00d78b461b34f8015a9d54eb7c5fbc24b81cd9d921ec86d957  cone3033_frontier_resume500.txt

Source, certificates, results:
9d06418e550e22def893c479597a0e528bd2c284606e703485c58ff097860072  cone3066_frontier_account.json
255fd9463e3d351f765831a60770c927822a86c77c9f32b9b10774683fc7228d  cone3067_aligned_run.log
4f99296cf1bcb0440a9d00f71000bcfc95e443b37a690f55dd12b9763fcf0b73  cone3067_full_taylor8.cpp
26d4ae475ddb139880fc7fe44f8b7a322966362aeed06f805787109f27a0a920  cone3067_separated_run.log
3a8da1fbe49625ca3d84d41187f2e17501d847cdb4095b171ea897ec9e98609a  cone3068_frontier_account.py
65ea5376fcf2c200661303c144d34352e74f03de4f5155a8a37ec21293d71170  cone3068_frontier_account_results.txt
608a76642e5647f8066e373274595432444895d3154a10bd5ba186309cd58df3  cone3069_degree8_remainder.py
cc61cc6a11ffb3eb34d5fab32d8c3f89bfd4ccc6197cf37bbfc1bd195ac481be  cone3069_degree8_remainder_results.txt
67763084c88374eca420b0a98615cde40043a880e926aaae9af0710d3f694895  cone3069_det_extension12.cpp
38e538d8bb27fea202c7d049da1745229e945df00421fff4226f93f9c2fa908b  cone3070_aligned_certificate.json
220bc8d1205182f482c1e0cd05d22d334ccf12c2b8057465c9f23703cc66178d  cone3070_degree8_hat_psd.py
cef1114e6fa61026a400a6990e041d5493ade0bc0c03710578ff9cfd93ace865  cone3070_degree8_hat_psd_results.txt
1e4670a7c0a129c97a7036ef99721ced6da7deb74b7507bbc5fcb6c284ec6376  cone3070_separated_certificate.json
b54de3bf4d17d98a9151f69c05036266b425016fae33b52c9a2ccf988436dd93  cone3071_scalar_annulus.py
9c11051e168390e3de28ca741b5efab48a6f177045403187aba8690b9e7ef019  cone3071_scalar_annulus_results.txt
c750c497705d65f61c4a4111cc693f637faebeecc4b866a40cd8dfc9825e1418  cone3072_aligned_certificate.json
089f167e259de4d8f9312a6d6e97f5826bef93741e99ac9c5c70600a786ab53d  cone3072_normal_budget6.py
cd2be6c6c0b6964d287ba9e06b4ace5475190b9a1e2d7640568c6dbe0ed5d4c6  cone3072_normal_budget6_results.txt
6dd581b86f26bca9060d5cfe57eda1829214690591f581646e4d5c567b395b7f  cone3073_aligned_certificate.json
1fab5e5defa9f23706a6fb6e898afff7f0dffaf6c044b7554477f61899d499e4  cone3073_physical_hat.py
9ed525608e1ed932d285910fdc1d2618f685d6c1e83c55714df55abbcf7c46fa  cone3073_physical_hat_results.txt
b5925fd88fa0823fbcf55baef1d9a276df20740081b0cd37f143c74084b23bdc  cone3073_separated_certificate.json
a0012a56afa56e2c0dcfab946db737167b30a0e0a21e9065afa99188e644c130  cone3074_frontier_depth.py
6a34c185708d44c9dac5fbf8877fbed1f1b7f7e0717af96f326f44fd2168d697  cone3074_frontier_depth_results.txt
e78e6e2e3e96fa60e4a2ef56beab901f6b6c9051257dec0486bae91c508fdbad  cone3075_aligned_certificate.json
d7f4ec78f9719e880edb0e2fd3efeaf155c56ef3645a3305a0c285650711b28d  cone3075_frontier_account.json
1ba8eca4e23aa854639574521842b3d87821159fd313597cf70da042ecdd4eb0  cone3075_frontier_account_results.txt
9e6bf9077159f3ff4219d88108ca9b85599a70a7c4699c9c398b8c28ea54dc38  cone3075_growth_rebase.py
e207ae7a93fd0db6460470000194944f2ed62ef980e420eeb139e2e5cea64eff  cone3075_growth_rebase_results.txt
330f602fd4dd9297313f712bd49398f72acdba306faad9a6ba8309b83b9566bd  cone3075_manifest_files.txt
c3ecad20053de7f9da91fefee509f61cf7b6e8f371e2618b1bd180e1e7b4daa5  cone3075_separated_certificate.json
