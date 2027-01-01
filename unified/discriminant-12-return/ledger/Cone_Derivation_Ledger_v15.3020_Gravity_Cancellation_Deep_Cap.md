# Cone Derivation Ledger v15.3020 — Gravity G3124–G3142 — cancellation-aware Taylor products and deep-cap clearance

2027-01-01. Parent Gravity v15.2995, commit 596559ff03f087a3a5f35d0b7ce63458d68e38ec. External Audit Round 841/v15.2997 independently regenerated **all** legacy coefficients, both raw forests, every bound (particularly trace-free endpoint equivalence at s=0), and all exact partition/hashes, finding no mathematical or numerical discrepancy. The audited strict starting fraction is 101346721937387/140737488355328 = 72.01117706570912%, combined 72.01124859126351%. Sandbox v15.2996's 3D frame flex results are separate and also audited (pin-count explanation incomplete but conclusion holds); no transfer to this retarded-operator proof.

Scope fixed: frequency slab center .00688403902631572 ±1e-10; projected 32x4 retarded operator on two canonical charts; strict gain threshold .000377, fixed 1.2e-9 full-retarded remainder. Both R839 local reserve certificates unchanged. G_derived=FALSE. Global minimizer OPEN. Fresh computations await external audit.

## G3124 — 16-vertex concavity-shift control

Frozen G3119 source SHA256 b33ccb1fc3e271f404b1b7004bfb3cced59ff038af7688d4b625f78a7fece838, 66077 gain-open leaves. Fixed benchmark 224 roots, 32 per depth14–20, evenly spaced source ordering, cap96, maxdepth50, alpha=.5. For degree-two Hermitian H(h), let A_ii be its pure quadratic matrices. Exact identity: H(h)=multilinear interpolation of H at 16 vertices − sum_i A_ii (1−h_i²). If A_ii <= u_i I (nonnegative guarded Hermitian Gershgorin upper), all 16 vertex matrices with sum u_i subtracted suffice for strict positivity. Same remainder row penalties and threshold shift as R840. Fallback to unchanged 81 Bernstein controls on failure. Mode30 uses test, mode10 doesn't. Both certified exactly .18301308155059814 percentage points (pp, of whole normalized chart domain), 4066 tests; 0.917s baseline vs 0.967s with shortcut, 1702 shortcut hits / 2657 calls. Negative throughput result; not used in production. Source cone3124_build.py, generated C++ and benchmark results.

## G3125 — retain cubic/quartic cancellation

For degree-two real Taylor models x=P_x+r_x[-1,1], y=P_y+r_y[-1,1], write homogeneous polynomial pieces P=P0+P1+P2. Existing product keeps degree<=2, bounds discarded P1Q2+P2Q1+P2Q2 by product of L1 norms. New product explicitly collects the 20 cubic and 35 quartic coefficients by exact exponent index, and takes the L1 norm **after** collection. For each all-even quartic monomial h^e in [0,1], optionally add half its coefficient to the retained constant and charge half its magnitude to radius (identity a h^e = a/2+a(h^e−1/2)). Other discarded monomials are bounded in [-1,1]. Uncertain-input product remainder <= r_x||P_y||_1+r_y||P_x||_1+r_x r_y as before. Thus no approximated sign or assumed cancellation between remainders; grouping is on the deterministic polynomial portion. Retained coefficient rounding and all discarded coefficient evaluation, absolute sums and optional center transfers use the inherited guard 2^-43, with scale (||P_x||_1+r_x)(||P_y||_1+r_y); guarded polynomial norms. Under binary64 RN, no FMA/fast math, the number of sequential rounded operations along any convolution/centering/positive-accumulation path is <256 (each of 55 high coefficients has at most a few product terms; radius sum 55 and constant transfers 10), gamma_256 < 2^-44; the inherited guard with floor and outward step is deliberately larger, also covering underflow-scale absolute errors. No new unchecked reciprocal or non-polynomial operation.

Matched G3124 benchmark:
| mode | grouping | P pp | seconds |
|---|---|---:|---:|
|10|none|.18301308155059814|1.218|
|30|group cubic/quartic|.18886029720306396|1.894|
|50|also center even quartics|.18888413906097412|1.902|

Grouped mode reduces unresolved volume ~54.5% and tests 4066 to 3200, costing longer wall time. No blanket speed claim. G3125 narrow-order control: 192 matched roots at depth21–28 (24/depth), cap48. Modes 10/11/12/17/18 all pass the *entire* .0011399388313293457 pp sample, 204 tests and 198 P leaves. Order2/3/6 or 2/3/4/6 fallbacks on 6 failed order2 parents add zero hits; splitting is cheaper. Therefore choose cheap order2 for deep bulk; near true low-gain cells still need tailored tests later. All benchmark volume calculations exact, script cone3137_bench_account.py; no benchmark volume added to production.

## G3126–G3129 — main depth14 and depth15 production

Each selection on **current** frozen gain-open frontier, not the old original root list. G3126 all 3664 depth14 roots of G3119, 11.181640625% assigned volume, audited trace-free mode10, cap128, maxdepth50, alpha .5, OMP4. 234074 tests, P=116088 O=5562 L=0, 62.044s. Exact P=3555915/33554432 = 10.597452521324158 pp. Strict total 82.60862958703328%. Raw SHA e9fe243a949d9643927600305b60d203a6d40674da26d2e7e627dd6de000b58c, forest 8cb36fa9a9fe3a1f6a2fa856d82d75e368bbd379cbb34db573cc22ea0cb27a8f, G3127 frontier 556970458bfac59c02f04857803b8b4ed97e4f7883057dc9163ce2a5beaaf0fe (67975 leaves).

G3128 all 4235 depth15 roots of G3127, 6.46209716796875% assigned, same audited mode10 cap96 maxdepth50, alpha .5, OMP4. 153071 tests, P=76500 O=4306 L=0, 41.278s. Exact P=1048267/16777216=6.24815821647644 pp. Strict cumulative 88.85678780350972%. Raw SHA 043a9df31d3e4df829a9cdc4fd995f131d7e2e47d1a4aa3c30efe35e517803ae, forest f69bec13b18e96283bab95aa1008126917da984088534b8a4889cc64c6fbe4cd, G3129 frontier 97469d9473c6c62c211959d9c3563f4ed6612fd5ac51426928b3d52a224edd34 (68046 leaves). Local aligned collar now partially intersects gain-passed region (recompute open intersections; no longer assume full collar adds); separated stays entire open.

Generic exact partition updater cone3127_partition.py: parent JSON pins count, SHA256 and exact open volume. All input cells parsed exactly on 2^-60 lattice; explicit depth cohort equality with selected root indices/rows; for every raw leaf verify parent containment, valid P lower > threshold or zero O/L and L local inclusion. Exact recursive binary partition encode/decode matching per-root terminal multiset including no-split P; loadforest validates all roots and local leaves. New frontier untouched cells + O/L descendants only, unique, volume difference exactly P. Exact local intersection after each stage. No duplicate-counting between stages.

## G3130 — selective grouped products on hard shallow residuals

Grouped calculation cost reduced by invoking it only when the old discarded-product L1 bound exceeds .125 times the propagated input-remainder and roundoff scale estimate. This is an **algorithm selection heuristic only**: either branch is an independently valid enclosure. Mode70 uses selective grouping + even centering, mode90 tries the old evaluator then selective if it fails. Matched 142 previously stubborn depth11/12 G3119 roots (entire 2.099609375% assigned); cap128:
| mode | P pp | seconds |
|---|---:|---:|
|10|.8477926254272461|5.347|
|50|1.1110186576843262|10.966|
|70|1.1104464530944824|6.981|
|90|1.1104464530944824|8.584|

Select mode70 on this shallow cohort for geometric gain at fixed cap with nearly baseline volume/sec. Benchmark wall times indicative (some overlap with other work). Selective mode nearly preserves full grouping's coverage, so avoid blanket use everywhere. G3133 arithmetic control: 320 synthetic dyadic coefficient pairs, four modes, 1280 exact Fraction convolution residual tests. Independent exact polynomial convolution minus computed retained coefficients, all-even grouping via exact half constant shift, exact unknown-input remainder. Every bound <= computed output radius, maximum ratio per mode .9999999999992001/.9999999999996589/.9999999999996597/.9999999999996597. This validates tested instances, not by itself a universal roundoff theorem; the polynomial proof/guard argument above is load-bearing. Source cone3133_product_check.py, C++ probe generated from actual evaluator.

## G3131/G3135–G3136 — deep-cap obstruction

All 875 depth>=35 centers in pinned G3119 frontier, including all 336 depth50 cells, numerical full-order center SVD: minimum .002735253925534964 (7.25x threshold), maximum .06639001129508404, zero centers below threshold; all center points outside exact R839 collars. Noncertifying point diagnostic, not used as proof. Smallest depth50 center at chart2, (.119873046875,.00048828125,-.99176025390625,.9071044921875), well away from local neighborhoods. Old maxdepth50 guard skips depth50 before evaluate, so a legacy depth limit plausibly rather than truly low response.

G3132–G3134 shallow production first: all 142 depth11/12 roots of G3129 (same cell rows as benchmark), mode70 cap512 maxdepth50 alpha .5 OMP4. 40218 tests, P=19945 O=470 L=0, 16.290s. P=164479/8388608=1.960742473602295 pp. Strict cumulative 90.81753027711201%; combined 90.81760040132568%. Raw SHA 06a93179d926befc4f0cc34b70292648966b07814d39f5ef8b5b60b498ce6061, forest 88541f98d8cac06b78ae37e53ef3f63126a66572cd199991bae6237838de1e97, G3134 frontier 5d90d4f81853f3f10cf33009615e0c0ce1597787bcbe2d0ebc784699f77ee0e4 (68374 leaves).

Then G3135 assigned ALL 875 depth>=35 roots of G3134, depth set {35,36,37,38,39,40,50}, audited mode10, cap64, maxdepth60, alpha .5 OMP4. **All 875 passed at their own root, with no subdivision**, including all 336 formerly cap-skipped cells. Least whole-cell certified lower .0024437698235985046 > .000377; exact P=694293/140737488355328, 4.933248476390872e-7 pp. This closes the actual old deep-cap cells, not merely their sampled centers. G3136 resulting strict 90.81753077043686%; combined 90.81760089465052%. 67499 gain-open leaves. No claim that future descendants cannot reach deeper levels. 

G3136 hashes: raw 6e69b9178cea517eb0ae2cb0874d8407e91e14ee2caaa5656d1b787eb998f393; forest 84c51d18be70b65e753933c4fd978d89cc73feb106093c644d46c627d0f726c6; frontier 84a41db94be578cf6e2d552ba8d079d380e09dccea527da82aeac9e8c834da21.

## G3137–G3139 — depth16/17 final bulk cohort

All 11140 depth16 and17 roots of G3136, 6.1603546142578125% assigned domain, audited mode10, cap80 maxdepth60 alpha .5 OMP4. 181118 tests, 92664 P, 6930 O, 0 L, 47.997s. Exact P=4060685/67108864=6.050892174243927 pp. Raw SHA 7162ab8c7dc2ce5de0cc57f992bfd5fbf78f839c464add8426c0bbf09763d139; forest d621d95f4a469d6dea14961fa758a78cb086468cdf93992a1304365f46908bdd; G3139 frontier 604b2b15296bcb8934f2c3bef4bfb2c50cacb468bb7449aa8a4e1e3e071a67ea.

## G3140–G3142 — exact aggregate/restore, next-gate handoff

Exact strict calculation:
101346721937387/140737488355328
+ 3555915/33554432
+ 1048267/16777216
+ 164479/8388608
+ 694293/140737488355328
+ 4060685/67108864
= **33283736685/34359738368 = 96.86842294468079%**.
Gain-open 1076001683/34359738368 = 3.1315770553192124%, 63289 leaves. Combined resolved including only still-open portions of prior certified collars 96.86849280506124%, remaining 3.131507194938769%. Exact collar intersection aligned 16 leaves, separated 1, adds .00006986038044326211 pp, not the former full-collar addition. 609356 whole-cell evaluations in the five production cohorts. Strict addition +24.85724587897167 pp. Each new stage follows an exact SHA-pinned frontier, not a summation of overlapping benchmarks.

Restore compact forests from gzip/base64 shards via cone3140_restore.py; deterministic sequential rebuild via cone3140_replay.sh. Full numerical re-execution via cone3141_numeric_replay.sh (requires unchanged v15.2995/R841 legacy dependencies, compiled cone3108_probe and cone3117_tracefree_cover as in that audit). Raw records and larger frontier files regenerated, hashes pinned in individual partition JSONs; exact root selectors and index lists deposited. Compare table hashes and all five raw/forest/frontier SHA256s. No changes to old files. Benchmark timing indicative only; all volume results exact. 

Audit request: review G3125/G3130 grouped-product identity, even quartic constant shift and floating roundoff guard, G3133 exact Fraction convolution controls, then independently compile/reproduce all five production batches and compact partition replays. Check deepest cohort pass count and minimum lower explicitly, collar intersection updates after depth15 and depth16/17. No numerical center samples count as certificates. No claims of new physical model, response calibration, exact global minimizer or G. Followup: process depth18/19/20, address remaining low-depth stragglers with selective Taylor products and higher-order controls only where appropriate; continue maintaining exact open frontier and separate collars. 

G3140 compact rebuild completed successfully: all five JSON result objects compare exactly and the G3139 frontier SHA is byte-identical. Final frontier max depth 34; depth18–20 account for 2.65202522277832 pp of remaining strict-open volume.
