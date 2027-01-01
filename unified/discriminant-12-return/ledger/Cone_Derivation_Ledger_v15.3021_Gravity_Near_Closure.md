# Cone Derivation Ledger v15.3021 — Gravity G3143–G3156 — fine-cohort clearance and exact collar scheduling

2027-01-01. Parent Gravity v15.3020 (e261ac526fcf4bb723ceeb22cb83d71e7e307987). External Audit R841/v15.2997 is the last observed substantive independent gravity audit; it verified the preceding 72.011% strict coverage and trace-free AM–GM machinery. v15.3020 and the present gates remain pending external audit. No replacement of old files.

Scope remains the fixed retarded projected 32x4 operator on two canonical charts, frequency slab .00688403902631572 ±1e-10; threshold .000377, full-retarded remainder 1.2e-9. Local growth theorems and exact R839 collars unchanged. G_derived=FALSE. No physical calibration or global minimizer assertion here.

## G3143–G3145/G3147: clear all medium and fine cells

Frozen G3139 starting frontier SHA256 604b2b15296bcb8934f2c3bef4bfb2c50cacb468bb7449aa8a4e1e3e071a67ea, 63289 gain-open leaves. Strict 96.86842294468079%, combined 96.86849280506124%. Every cohort selected by exact depth predicate on the **current** frontier, not a sampled subset. All production runs alpha=.5, maxdepth60, OMP4. Mode10 is unchanged audited trace-free order2.

| gate | assigned roots | mode/cap | tests | P/O/L | exact P (whole domain fraction) | cumulative strict % | combined % |
|---|---:|---|---:|---|---|---:|---:|
|3143/44 (18–20)|25302|10/64|115051|66356/7641/0|28251773/1073741824|99.499574341462|99.49964256943547|
|3145/47 (>=21)|45534|10/96|191557|107312/22438/29|8104802043/2199023255552|99.86813806731334|99.86819637732555|
|3148/51 (<21)|94|70/4096|143060|60303/22548/0|175669203/137438953472|99.99595423482788|99.99600295380269|

G3143 assigned 2.6520252227783203 pp, 29.463s; G3145 assigned .3713458398124203 pp, 54.958s. G3148 assigned .12907981872558594 pp, 60.182s. Mode70 uses preceding selective grouped Taylor product certificate; not a statistical approximation. Remainder L is kept in gain-open, not counted in strict exclusion; exact intersections with both collar boxes are added only to the remaining open portion. After G3151 strict excluded fraction 2198934288235/2199023255552; gain-open fraction 88967317/2199023255552; 45015 leaves. Combined unresolved .003997046197315061 pp, not zero. All raw, compact forest and frontier hashes and exact local intersections in partition JSONs.

## G3146: direct matrix-square comparison (alternative)

Let Q and T be the fixed binary matrices used in the preconditioned lower certificate, with T invertible (triangular nonzero diagonal in the QR construction). For every complex vector u,
```
||A_n T u||^2 = ||Q u||^2 + 2 Re <Q u,(A_n T-Q)u> + ||(A_n T-Q)u||^2
             >= 2 Re <Q u,A_n T u> - ||Q u||^2.
```
Consequently if Hermitian H = Herm(Q* A_n T) satisfies H - (Q*Q + tau^2 T*T)/2 positive definite, then ||A_n v|| >= tau ||v|| for v=T u. Choose tau = outward(requested + retarded remainder). Compute actual fixed matrix products with outward interval arithmetic, using existing entrywise Taylor remainder and outward row sums. Prove all 81 degree-two Bernstein controls of the retained H-polynomial minus Gram and row penalty strictly positive using interval PD; then the desired operator bound follows by nonnegative partition of unity, with the inherited tail removed. The original scalar certificate is attempted first. New Gram branch is an alternative sufficient condition, never used in production. Code cone3146_gram_build.py, generated cpp. Independent audit requested for the Gram branch; numerical yield alone cannot validate it.

## G3149/50: matched near-collar controls and center diagnostics

Exact class I = entire cell contained in one exact local collar; X = positive partial intersection; E = zero positive intersection (mere boundary touch not counted as a volume). Exact canonical endpoints derived from the stored integer/2^160 collar bounds; assert separate boxes disjoint. Reconcile each class's volume and intersection sum with the exact partition JSON. Closure criterion is no X or E leaves, not a rounded coverage percentage.

In G3147, E=22443, X=89, I=29. Select all 117 depth>=21 intersecting cells (29 I and 88 X), plus up to 64 closest exterior cells to each collar (in exact max-coordinate separation), plus 128 stratified remaining exterior roots. Total 373 roots, common cap48 and alpha=.5. Mode10 baseline order2: 6181 tests, P volume .000028460681278374977 pp. Mode11 order3: 5499 tests, P .000029468118611930549 pp. Mode30 order2+Gram: 8 extra Gram hits in 4131 calls, P .000028460695489229693 pp, negligible change. Mode31 order3+Gram zero hits; mode37 cascade order2/3+Gram same P volume as order3; mode38 cascade adds 7 order4 passes and zero order6, P .000029471665641267464 pp, much higher work. No practical case for Gram or uniformly higher orders from this benchmark. Timings not compared due to overlapping computation. No benchmark contributes production coverage.

G3150 independently sampled the full-order SVD at the 373 centers (not a proof). Class I minimum .001013464, X .000561767, E .000514613; none below .000377. A proposed outward point-upper test is included for any below-target exterior sampled center, but not triggered here. This does NOT imply absent low-gain points within any unpassed cells.

## G3152/53: exact collar-aware scheduling

Replace legacy approximate .03 scheduling reserve with inward-rounded binary64 representations of both exact R839 canonical boxes. Each inward endpoint checked against exact rational; outward round each dyadic cell endpoint then clamp to its known canonical domain [-1,1], including aligned face at t=1. A reserve L requires the entire outward cell contained in one inward box and chart2. Old order2 and order3 gain certificates unchanged. Mode20 selects order3 only near either approximate local center (all four center coordinate deltas <= .15), order2 elsewhere. Selection is heuristic only, neither branch relies on proximity for the mathematical certificate. G3153 partition loader on raw records and compact trees checks every L membership independently in exact rational coordinates, not float scheduling decisions. L remains in gain-open through replay; exact local intersection accounted separately. 

## G3154/55: full residual production sweep

All 45015 G3151 leaves, depths21–42, SHA 4a54579d272eaeef1ac975dddee2185ddfa6bc7f4e1fed9206f23e7acb07b962. Mode20 cap64 maxdepth60 alpha=.5 OMP4. Tests 489282 (order2 309058, order3 180224); P=220487 (144536/75951 by order), O=93060, L=263. Minimum passed lower .00037700000100000005, wall155.830s. Added P=296108405/8796093022208 = .0033663628187241557 pp. New exact strict fraction 8796033261345/8796093022208 = 99.9993205976466%; gain-open fraction 59760863/8796093022208 = .0006794023533984728 pp. 93323 gain-open leaves. Exact intersection with old local boxes adds .0000328688065332305 pp (639 aligned and 281 separated leaf intersections). Combined 99.99935346645313%, exterior still .0006465335468652422 pp. Exactly E=92403 X=657 I=263. Therefore no set closure, even though rounded percentages may look like 100%. The combined unresolved volume relative to v15.3020 is reduced by a factor ~4843. Raw  f3a854ac530e6d028ad491a366c3ac275806a8a3c2731c18f907288109464125; forest 310253762fa2741e184e96ea71f414cb1b488709aeb952bf751155e5a2d7713c; frontier 855624f17219cc0e4eed69d9cd8df8b754f1dc37cabf939ca6c26b68198c2730. Total 938950 whole-cell tests on four production runs.

## G3156: compact exact replay and next gate

All four exact partitions retained in compact gzip/base64 forest shards; raw records, selected root rows/indices and generated frontier files are regenerated, pinned by SHA256. Rebuild sequentially from G3139 with cone3156_replay.sh; full numerical production via cone3156_numeric_replay.sh. Restore and rebuild uses the exact depth predicate for all assignments, checks every leaf including L, and verifies JSON equality. External audit request: re-execute four production runs, validate new inward-bound containment branch (canonical boundary t=1 included), compare raw, forest, frontier hashes and all local intersections. Benchmarks negative for Gram; if reviewing alternative separately, verify norm-square proof and interval arithmetic. Do not count diagnostic samples or any I leaf twice.

Next gate: diagnose E and X residuals separately, rank by exact cell volume and depth, test actual center gains solely as numerical diagnostics, then improve scheduling and anisotropic splitting/interval certificate as warranted. Continue until no exterior cells remain or a verified outside low-gain counterexample overturns threshold choice. Set cover closure and separate global minimum/crossing theorem still open. G_derived=FALSE.

G3156 exact residual profile: all 93323 gain-open leaves are chart2 (depth22–45). Chart1 is entirely strict gain-excluded, by completeness of the inherited partition of both canonical chart domains. Chart2 combined resolved 99.99870693290627% of its own equal-volume chart domain. Largest remaining exterior volume cohorts on chart2: depth31 E 4139 cells/.00009636860340833664 pp; depth30 E 1875/.00008731149137020111 pp; depth32 E 6229/.0000725151039659977 pp; depth29 E 602/.00005606561899185181 pp; depth33 E 9147/.00005324254743754864 pp. Exact chart/depth/class profile in cone3156_residual_profile_results.txt. These are the priority strata for next scheduler tests. No volume assigned to the profile itself.

G3156 compact replay PASS: all four reconstructed JSON objects equal the originals, final exact collar class account reconciles, and all 16 generated-file SHA256 checks pass (four root index lists, four root row files, four original numerical raw record files, and four regenerated frontiers). This is internal structural replay, not an independent numerical recomputation of the P bounds.
