# Cone Derivation Ledger v15.2995 — Gravity G3109–G3123 — AM–GM and trace-free polarization tail; continued exact exterior cover

2026-12-31. Parent Gravity v15.2991, commit 5f10650befb213d0445b26f20160a0d02ac0a3e0. External Audit Round 840/v15.2993 (276a41a4d9fe1907d2285476aaabeb9b1a9c13f5) independently regenerated the complete symbolic chain, both raw numerical forests, Hermitian Bernstein certificate, exact disjoint accounting, and former legacy lineage. No mathematical/numerical errors. R839 local collar certificates remain unchanged. Sandbox v15.2992 skeleton-flex result is separate (basis-dependent peak claim flagged by R840); no transfer of its conclusions into this gain certificate.

**Scope.** Same fixed retarded-frequency slab centered at 0.00688403902631572 with radius 1e-10, projected nuisance-orthogonal 32x4 operator, two canonical charts and threshold 0.000377 (strict guarded lower bound). Neither model selection nor physical calibration changes. G_derived=FALSE. Global minimizer still open. New results are internally verified and await independent audit.

## G3109 — weighted AM–GM in the interpolation ball

Use the unchanged exact coefficient table cone3097_projected_orders.txt, SHA256 d4d35bb6effea389f5f5c65fed57ae60ae0318525969a0d5d06f7f2df21d7a98. With orthonormal m,d,q, write k=c m+xi d, p=c d-xi m, c in [0,1], s=sqrt(1-c^2), xi in [-s,s]. Both k and p have norm <=1, are mutually orthogonal and orthogonal to q. At endpoints xi=+-s, both unit. At s=0 use the derivative continuation.

For exponent e=(a,b,c) of nonnegative integers and degree L=sum(e), weighted AM–GM gives the exact sharp squared monomial maximum M_e^2=prod_{e_i>0}(e_i/L)^e_i (M_0=1). For partial derivative component i, bound by e_i M_{e-e_i}; along xi with unit k' use the Euclidean gradient bound G_e=sqrt(sum_i e_i^2 M_{e-e_i}^2). Each original plus/cross tensor entry has abs<=1, derivative abs<=2 (operator norm bounds). A monomial times such an entry therefore has even endpoint average <=M_e and absolute odd divided difference <=G_e+2M_e by the mean value integral. This is valid despite no interior unit constraint; the interpolation ball is exactly where the majorant holds. Group omitted coefficient intervals across orders with identical monomial, row, component and real/imag index; no nonrigorous cancellation. Sum scalar magnitudes per residual row/real-imag/parity, then Frobenius using 4 rolls times 2 polarizations. Square roots are upward integer dyadic bounds at 2^-80 (final at 2^-60). Source cone3109_amgm_tail.py.

## G3110 — native monomial control

Regenerate the coefficient table before any k_z^2 elimination using the exact projection from cone3097. In this case native table is actually byte-identical to reduced table, 2368 rows and same SHA256; no hidden improvement from changing the monomial representation. This is a negative control, not an additional win. cone3110_native_tail.py.

## G3111–G3114 — fixed benchmark, first exact production forest, negative denominator control

On 160 frozen stratified roots of the gain-open G3105 frontier (32 evenly spaced source-order roots per depth 10 through 14), cap96, maxdepth50, alpha=.5, OMP_NUM_THREADS=4, g++ -std=c++17 -O3 -fopenmp -ffp-contract=off:

| Method | New P volume (percentage points of total chart domain) | seconds |
|---|---:|---:|
| R840 old scalar tail, order2 | .8980989456176758 | 3.588 |
| AM–GM tail, order2 | .9139895439147949 | 3.321 |
| AM–GM tail, order3 | .9195566177368164 | 4.874 |
| AM–GM tail, order1 | .6133377552032471 | 2.678 |
| AM–GM order1 then2 | .9139895439147949 | 4.773 |
| AM–GM order2 then3 | .9195566177368164 | 5.833 |
| Homogeneous rational denominator clearing, order2 | .6195545196533203 | 5.046 |

Timings indicative only; dyadic benchmark volume recomputed exactly in cone3120_bench_account.py. Mode10 selected on throughput rather than cherry-picking largest bound. G3114 negative: replace each rotation numerator by g*M with arbitrary fixed positive binary64 g=1/D_center, multiply each term by (gD)^(L-degree-2) for common exponent L=max degree+2, so homogeneous projected matrix is B=(gD)^L A_n. Bound scale_hi >= sup(gD)^L with guarded Taylor norm and upward products. Same proof using B and denominator norm factor; actual performance worse because denominator scale and polynomial remainders enlarge enclosures. Not used in production.

G3112 production frozen independently of benchmark: every G3105 frontier root at depth<=12 (1187 roots, total selected volume 20.4345703125%). AM–GM order2 mode10 cap256, maxdepth50, alpha=.5. 257943 tests, 126896 P leaves and 5338 O leaves, 0 L; wall 69.041s. Strict new volume 624373/4194304 = 14.886212348937988 pp. Exact complete per-root encode/decode and leaf volume/uniqueness verification G3113. Strict total 91708521723883/140737488355328 = 65.1628239182024%; gain-open 49028966631445/140737488355328; 62361 leaves. Combined resolved incl unchanged local collar intersection 65.1628954437568%. Raw SHA256 20d421b0b99a41b977b9bba70cb4ee8fe9f749e3ddf58d3ff831cd1999aafdaf; compact forest cc1ab6a82b283aabd29d57acd3458d793d7184cd008412f35db17a902abbdb6e; new frontier d91c9228d8cf74e3b8f69b47a7a13f03da5ae0ed1ee9349b4cbf5da3e6465069.

## G3115–G3116 — joint polarization and trace-free quotient

For each omitted monomial, row and real/imag index form a real symmetric coefficient tensor C, with diagonal xx,yy,zz=0 and offdiagonal xy,xz,yz carrying half their polynomial coefficient. The vector of its two polarization contractions is F=(p^T C p-q^T C q, 2 p^T C q). The two coefficient tensors H1=pp^T-qq^T, H2=pq^T+qp^T are Frobenius orthogonal and each has norm <=sqrt(2) throughout the interpolation ball. Consequently ||F||_2 <=sqrt(2)||C||_F. Its derivative F'=2(p'^T C p, p'^T C q) has norm <=2||C||_F by Bessel (p,q orthogonal and each norm<=1; p'=-m unit). For monomial e multiply the joint even bound by M_e and the derivative bound by G_e sqrt(2)+2 M_e times ||C||_F. Sum over monomials for each row, real/imag and parity via triangle; now Frobenius factor is only 4 rolls because polarization already jointly bounded. Exact dyadic sqrt bounds throughout.

At the two physical endpoints, both polarization contractions annihilate I (p and q unit orthogonal). Replace C by C_tf=C-tr(C) I/3 **before** taking its polynomial extension along xi. The endpoint values and their even and odd divided differences are identical; at s=0 the derivative also agrees (p.p'=0 there). Off-endpoint contractions need not equal the unprojected polynomial, and equality there is not used. Exact maximum squared norm over diagonal coefficient interval rectangle: max_{a,b corner} 2(a²+b²-ab)/3; offdiagonal contribution sum coeff²/2. This is a convex quadratic, hence a corner suffices; use separately outward coefficient bounds. Take minimum of independently valid scalar, tensor and tracefree bounds. No changes to retained sparse evaluator or full-retarded remainder 1.2e-9.

| Order | R840 scalar uniform | G3109 AM–GM | G3115 joint tensor | G3116 trace-free |
|---:|---:|---:|---:|---:|
|0|.9607011613906686|.5033372804352546|.3269780521500124|.3111712156755818|
|1|.03475707413859071|.011263908605501728|.007607313090408938|.0071320932456963885|
|2|.0007534829129865481|.00015405383122906856|.00010616608015159151|.000099130397562288|
|3|1.1387868031424372e-5|1.5567314241814179e-6|1.0868007706927793e-6|1.0124912713342649e-6|
|4|1.3141333239739122e-7|1.2496698678469975e-8|8.817445524590684e-9|8.191207797117461e-9|
|5|1.2197542515954285e-9|8.287386749072922e-11|5.902487439785054e-11|5.469165138133336e-11|
|6|0|0|0|0|

Order2 improvement 7.60x. This is a bound improvement, not 7.60x larger physical gain.

## G3117–G3119 — deeper matched control and second exact production forest

224 frozen stratified roots from G3105 depth14–20 (32 per depth), cap64, alpha=.5. Trace-free order2: .17868280410766602 pp in 1.274s; order3: .17894506454467773 pp in 1.766s; order2->3: same .17894506454467773 pp in 1.975s. Order2 remains best throughput on this deeper benchmark; higher order does help some individual cells (13 hits upon order3 fallback). These benchmark runs do not contribute to production volume.

G3118 assigned every depth13 root of **updated** G3113 gain-open frontier. Disjoint from all already-passed cells by exact construction even if a root is a descendant of an earlier evaluated root. 1341 roots, 8.184814453125% total assigned volume. Trace-free order2, mode10 cap160, maxdepth50, alpha=.5, four threads. 168470 tests, 82377 P, 5057 O, 0 L, 45.383s. 

Exact G3119 partition passes: strict new volume 1148963/16777216 = 6.848353147506714 pp. Raw SHA256 e76cdca3cdb57383b32672e40c56a8406c750721215eb5c6342191f4c2ffeb8d. Forest SHA256 9fac93593a9854ca8d4ef2dfa00b6a775d8421f230019bba3a28ed954245157c. New frontier SHA256 b33ccb1fc3e271f404b1b7004bfb3cced59ff038af7688d4b625f78a7fece838, 66077 gain-open leaves.

## G3120–G3123 — exact accounting, compact replay and handoff

Strict total from independently audited base:
70758040352747/140737488355328 + 624373/4194304 + 1148963/16777216 = **101346721937387/140737488355328 = 72.01117706570912%**. New coverage 21.734565496444702 pp. Gain-open 39390766417941/140737488355328 = 27.98882293429088%. For both runs, every assigned root complete even when wholly accepted, encode/decode multiset identical, P>threshold, O/L retained, total before-minus-after equals exact added P volume, no new duplicate leaf. All new evidence consists of computed guarded lower bounds, not sample confirmation.

Local collars recomputed by exact rational intersections against updated frontier: aligned touches 3 leaves, separated 1; entire prior local collars remain gain-open, hence they add the same 0.00007152555438368847 percentage points, with no double count. **Combined resolved 72.01124859126351%, remaining 27.988751408736498%.** This is volume in the specified canonical chart cover, not an experimental physical probability or a proof of global minimum.

Compact forests available as gzip/base64 shards, deterministic reconstruction cone3121_restore.py and cone3121_replay.sh; source files and exact result/manifest SHA256 deposited in research-notes. Raw numerical records, large reconstructed frontier and coefficient tables are regenerated rather than directly committed; raw and frontier hash pinned. Full numeric replay commands cone3122_numeric_replay.sh; legacy dependencies already audited in R840. The replay uses the same target, modes, alpha and cap, not a physical fit. See cone3113_partition.json/cone3119_partition.json for exact local intersection fractions and combined totals. Timing is not a reproducibility requirement.

**Audit request:** independently check AM–GM derivative and trace-free endpoint-representative proofs (especially s=0 and joint polarization factor 4), exact table regeneration, both benchmarks including negative homogeneous test, two successive full roots/terminal-record/forest reconstructions with exact before-after volumes. R840 audited old base only; this entry is fresh pending audit. **Next:** resume from G3119 frozen frontier, initially all remaining depth14 roots; benchmark targeted order3/4/6 fallback on narrow, near-threshold cells. Keep local reserves separate. No derived G, no conclusion that our two local minimizers exhaust global parameter space, no new experimental claim.
