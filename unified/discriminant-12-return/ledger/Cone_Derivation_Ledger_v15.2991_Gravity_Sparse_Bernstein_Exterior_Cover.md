# Cone Derivation Ledger v15.2991 — Gravity: sparse-order Hermitian Bernstein exterior cover crosses 50% (G3097–3108)

2026-12-31. Additive continuation of v15.2989 (d04a74a236b3d0ba444f4314b68b30838cbfea62). During this run Audit R839 v15.2990 (aee6fe250d3b23fe66f1e380d8764b2818f912bb) landed; read it before deposit. It confirms both original local reserves, exact containment and disjoint local accounting, no mathematical/numerical errors found; deep legacy table regeneration and pre-G3041 lineage were outside its scope. Resolve the latter retrieval issue explicitly: G3033 old frontier is at commit 13618f1ef02660c4e81d26f7ed8e92df33876b43, research-notes/payloads/sandbox_retarded_polynomial_cover_v15_2934/cone3033_frontier_resume500.txt (relative to unified/discriminant-12-return/), Git blob 3a6650600c1e23c6b7fe37a46cb49d5378b09343; fetched metadata and local git hash agree, SHA256 6691c2a386acee00d78b461b34f8015a9d54eb7c5fbc24b81cd9d921ec86d957. This is the source to re-run G3086's older-parent containment check. No changes to local branch certificates, frequency slab, two charts, gain threshold .000377, full-retarded tail, physics or calibration. G3096-SB remains a proposed parallel benchmark, not a result folded into this entry.

**Headline:** strict gain-only exclusion rises from 18.909023526051527% to **50.27661156926442%** on two disjoint, explicitly assigned root cohorts of the hash-pinned G3041-SB frontier. Both new partitions fully verified by exact rational geometry; numerical exclusion inequalities await independent audit. Combined strict gain exclusion + local-resolved volume 50.2766830948188%, open 49.7233169051812%. Global crossing and G_derived remain OPEN/FALSE.

## G3097–3098 — exact projected order decomposition and uniform omitted-order bound

Regroup G3027 projected moment coefficients keeping frequency order j, before rounding to 2^-60. Same exact rational projection, orthogonal signed ray basis, actual outward frequency interval, z^2 reduction using k.k=1, and order-six retarded error <1.2e-9. 2368 coefficient rows with frequency order; SHA256 of regenerated cone3097_projected_orders.txt d4d35bb6effea389f5f5c65fed57ae60ae0318525969a0d5d06f7f2df21d7a98. Full aggregate of 1390 coefficient intervals includes every original G3027 interval (max extra endpoint widening 3 units on 2^-60 scale). This is not a change of the physical model.

Uniform bound for omitted projected-order operator: in each orthogonal rotation/roll let m,d,q be the orthonormal frame, c in [0,1], s=sqrt(1-c^2). On the interval xi in [-s,s], k=c*m+xi*d and p=c*d-xi*m have norms <=1, are orthogonal to q, and each component derivative in xi has absolute value <=1. The plus tensor p_i p_j-q_i q_j and cross tensor p_i q_j+q_i p_j each have magnitude <=1 (Cauchy on row vectors of the orthogonal/subunit two-column frame) and derivative magnitude <=2. A term f=k_x^a k_y^b k_z^c E_ij therefore has |f|<=1 and |f'|<=a+b+c+2. Formal parity decomposition f(s)=f_even(s^2)+s*f_odd(s^2) gives |f_even|<=1 and |f_odd|<=a+b+c+2 via the mean-value bound, including s=0 by continuous polynomial derivative. This directly bounds the two parity columns without dividing by a possibly vanishing s. For each residual row and real/imag component sum absolute omitted coefficient intervals with weights 1 and monomial degree+2; sum their squares, multiply by 8 (4 rolls x 2 tensor polarizations), then take an upward exact dyadic sqrt. This is a Frobenius and hence operator norm bound across both charts and entire frequency slab. Add the full-retarded tail separately.

| Retained order | Coefficient rows after grouping | Bound on omitted A6 part |
|---|---:|---:|
| 0 | 17 | .9607011613906686 |
| 1 | 81 | .03475707413859071 |
| 2 | 217 | .0007534829129865481 |
| 3 | 450 | .000011387868031424372 |
| 4 | 744 | 1.3141333239739122e-7 |
| 5 | 1055 | 1.2197542515954285e-9 |
| 6 | 1390 | 0 |

The order-2/3 bounds are useful despite their conservatism; do not infer that the physical high-order terms vanish, nor apply lower-order results without subtracting the corresponding error. For any order n, sigma_min(Afull)>=sigma_min(An)-tail_n-1.2e-9 by the singular-value perturbation bound.

## G3099 — sparse evaluator and matched order benchmark

Generate from audited G3028 Taylor algebra, using same degree-2 interval/Taylor operations and QR proposal, sparse monomial scheduling, and loading grouped order-specific coefficient intervals. At order n subtract its full omitted-order norm cap and 1.2e-9 with upward guard. Mode 0/1/2 = order 6/2/3 only, mode3 = 2,3,6 cascade. Match cap64, max depth50, 96 fixed roots sampled deterministically by chart/depth strata 9..16 of G3041-SB frontier, 4 threads. Sample parameter volume 2.3345947265625%. All benchmark terminal records exact per-root partitions, not combined with later resume volumes.
| Mode | Passed volume (% of whole domain) | wall s |
|---|---:|---:|
| full order6 reference | .1870572566986084 | 4.616 |
| order2 | .18066465854644775 | 1.164 |
| order3 | .18698573112487793 | 1.798 |
| cascade 2,3,6 | .1870572566986084 | 4.516 |

No benefit from cascade over full on this benchmark: many failures evaluate every order. Order2 3.96x faster with 96.58% of reference accepted volume; order3 2.57x faster with 99.96%. Reference uses the order-decomposed wider coefficients (not claiming byte-identical old G3028 re-run). Same fixed threshold.

## G3100 — actual-D bound and Hermitian degree-two Bernstein certificate

For D=1+sum three quaternion chart coordinates squared, use exact-box lower D_lo>=1 via downward-rounded sums of squared max(0,abs(center)-halfwidth). In G3028 inverse identity, omitted cubic remainder bound ||h||^3/x0^3/D_lo rather than ||h||^3/x0^3, h=D-x0. Retain the same polynomial and outward guards. This is independent of gain contraction.

For fixed QR-proposed Q,T, write sym(Q^* An T)=M(h)+F(h), with M the full complex Hermitian midpoint polynomial degree<=2 and the entry error bound Et from G3028 contraction-first arithmetic (sum weighted Taylor tails + same 2^-35 roundoff allowance using full coefficient mag/r bound). Diagonal imaginary parts are zero by Hermiticity; the upper triangle suffices. For Hermitian F with |F_ij|<=Et_ij, F >= -diag(sum_j Et_ij), by 2|x_i x_j| <= |x_i|^2+|x_j|^2. This preserves distinct diagonal budgets, not one pessimistic maximum-row scalar. Let den bound ||Q|| ||T|| from G3028 and request=up(.000377+1e-12). Subtract diagonal row-tail budgets and a guarded gamma>=den*(request+tail_n+1.2e-9) from M. If this shifted Hermitian polynomial is PD then sigma_min(Afull)>=request: PD implies T invertible, and ||Q^* An T x||>=gamma||x|| after entry-error allowance, hence the norm inequality. Request is certified explicitly, not rounded up from merely a strict >threshold claim.

Tensor Bernstein exact representation on [-1,1]^4 at multidegree(2,2,2,2): univariate 1,h,h^2 coefficient triples (1,1,1),(-1,0,1),(1,-1,1); mixed monomials tensor products. Check all 81 control matrices with outward binary64 interval arithmetic and Hermitian LDL/Schur elimination (each pivot strictly positive, real diagonal square bounds, conjugate offdiagonal update). Positive Bernstein weights imply PD throughout the physical cube. Test 16 corners first; skip expensive test if center diagonal cannot exceed penalty (only negative shortcut). Existing norm test remains first; no accepted certificate weakened. No appeal to numerical LDL signs without interval proof. Modes7/8 actual-D order2/3, modes10/11 actual-D plus Bernstein order2/3.

Matched benchmark:
| Mode | Exact accepted volume % | wall s |
|---|---:|---:|
| 7 | .18933117389678955 | 1.401 |
| 8 | .19540190696716309 | 1.880 |
| 10 | .37273168563842773 | 1.410 |
| 11 | .37671327590942383 | 1.953 |

The new mode10 roughly doubles accepted volume vs full reference and runs 3.27x faster. Mode11 slightly more coverage but lower volume/sec. This supports mode10 for broad exterior.

## G3101 — best-first priority control, no certificate change

Explore independent root trees; children inherit estimated parent Hermitian error e. Priority log2(max(e,1e-30))+alpha*(child depth-root depth) ascending, ties lower depth then insertion order. Nonfinite e receives 1000. Queue priority only; same split score incl anisotropy constraint, width/cap/depth and certified tests. All terminals retained. Mode10 alpha=0,.25,.5,1 matched cap64: accepted percentages .37273168563842773,.38040876388549805,.39620399475097656,.24665594100952148 respectively; wall 1.363,1.301,1.171,1.152s. Depth-penalty 1 negative; .5 best measured volume/sec. Use .5 for both cohorts. No optimization based on unrecorded cases.

## G3102–3105 — two disjoint resumes and exact complete partition certificate

Pin v15.2969 frontier at commit 57d3c4ddfc1ff841089724f63e536275f6501aae, relative path research-notes/payloads/sandbox_shifted_basis_cover_v15_2969/cone3041_resume500_frontier.txt, Git blob 3fac92ff4b8d6a16873048461f91aa04bf793e6a, SHA256 3cf71c927d3cb044676f8062833436e93bf93afd0176c8210519b62fa0b8f16f. Save explicit zero-based root index assignments (not only open outputs); select all original depth<=11, then all original depth12,13, no overlap. Both runs mode10 alpha=.5, max depth50, fixed target, 4 threads.
| Cohort | Roots | cap per root | tests | P | O | added fraction | wall s |
|---|---:|---:|---:|---:|---:|---:|---:|
| G3102 depth<=11 | 1243 | 128 | 157289 | 74795 | 8942 | 572575/4194304 | 42.405 |
| G3104 depth12,13 | 2940 | 96 | 240461 | 116017 | 11367 | 743077/4194304 | 64.521 |

No L/reserved terminals (the local reserve classifier would keep them gain-open, not double count). Both min accepted request .00037700000100000005. Input cohorts exactly 1743/4096 and 1057/4096 of whole two-chart domain. Terminal records include assigned root index, P/O/L, chart, depth, centers/halfwidths in hex, verified lower gain. Raw SHA256:
- G3102 28d4fcc1a4b5de4aaea6caef2ae6b1a0cafa08f7db0a958361c2906e63a46f91
- G3104 7db33a98f3f57ae1e607414b4b459100c2bd1a267bb7dd115619eb717f6877b6

G3103/G3105 exact reconstruction: verify each terminal lies in its assigned root, positive widths, correct dyadic volume, P lower>threshold, L containment; recursively reconstruct full binary midpoint partition from terminal boxes (each leaf exactly equals its node; both children present for internal node), decode again and compare terminal multiset. This proves every assigned subtree is fully represented including wholly accepted roots (addresses the earlier missing-assignment risk for THIS resume only). Preserve all untouched source roots. Compact forest text per source-root index, certified minimum P gain, preorder split axis (0–3) or P/O/L terminals is deposited in gzip base64 text shards. Decode, check raw forest hashes, rebuild the full gain-open frontier byte-identically using only original frontier and compact forest; raw multi-megabyte runner outputs regenerated for numerical audit. G3106 exact benchmark partition and full coefficient containment checks all pass. G3107 independent compact restore/rebuild succeeds.

New gain-only fraction:
    26612084783083/140737488355328 + 572575/4194304 + 743077/4194304
    = 70758040352747/140737488355328 = 50.27661156926442%.
Open 69979448002581/140737488355328 = 49.72338843073558%, 58210 leaves. New frontier SHA256 78c8a3ed5cd6d08c637eb9761b14a777c658025fb1a28982be1c07200dcc5410. No new claims about unassigned roots. Intersect prior R839-confirmed canonical collars with new open partition exactly: aligned intersects 3, separated 1; volumes both wholly open, local-resolved addition .00007152555438368847 percentage points. Combined resolved 50.2766830948188%, remaining 49.7233169051812%. Parameter volume not Haar probability; strict gain only distinct from local minimizing branches. No global crossing theorem.

## G3108 — sampled order difference control

128 points (center and alternating box corner of 64 selected passed cells across the two cohorts) plus 4 t=+/-1 endpoint probes across both charts. Compare pointwise order2 vs order6 interval component enclosures via exact rational Frobenius upper; max 4.637993228934384e-6 vs uniform analytic cap .0007534829129865481. Sampled numerical order6 min singular value .018015612852714184 on passed cells. Non-certifying diagnostic only; primary proof is uniform coefficient tail and interval Bernstein test, not sample SVD. The uniform tail is conservative.

## Replay, handoff, and scope

Regenerate G3027 upstream products as in earlier ledger; use cone3011_retarded_moments_n6.txt and G3027 source. Deposit hashes/compact forests, not full raw generated tables. Retrieve hash-pinned v15.2969 frontier into cone3086_sandbox_frontier.txt. Run:
```sh
python cone3097_projected_orders.py
python cone3098_order_tail.py > cone3098_order_tail_results.txt
python cone3099_build.py
python cone3100_build.py
python cone3101_build.py
for b in cone3099_sparse_cover cone3100_bern_cover cone3101_bestfirst; do
 g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math $b.cpp -o $b
done
python cone3102_select.py
export OMP_NUM_THREADS=4
# matched benchmark:
for m in 0 1 2 3; do
 case $m in 0) n=full;;1) n=order2;;2) n=order3;;3) n=ladder;;esac
 ./cone3099_sparse_cover $m 64 50 cone3099_benchmark_roots.txt cone3099_bench_${n}_records.txt
done
for m in 7 8 10 11; do ./cone3100_bern_cover $m 64 50 cone3099_benchmark_roots.txt cone3100_bench_m${m}_records.txt; done
for a in 0 .25 .5 1; do ./cone3101_bestfirst 10 64 50 cone3099_benchmark_roots.txt cone3101_bench_a${a}_records.txt $a; done
python cone3106_bench_account.py
./cone3101_bestfirst 10 128 50 cone3102_selected_roots.txt cone3102_records.txt .5
python cone3103_partition.py
./cone3101_bestfirst 10 96 50 cone3104_selected_roots.txt cone3104_records.txt .5
python cone3105_merge.py
# OR restore/rebuild without numerical runner:
python cone3107_restore.py
python cone3105_merge.py --rebuild
python cone3108_probe_build.py
g++ -O3 -std=c++17 -fopenmp -ffp-contract=off -fno-fast-math cone3108_probe.cpp -o cone3108_probe
python cone3108_probe.py
```
Independent audit requested: rederive omitted-order Frobenius bound especially parity endpoints, exact aggregation, G3100 actual-D remainder and row-tail Bernstein/interval PD certification, full-root partitions, fixed threshold, two-cohort disjointity, compact regeneration. R839 independent local closure unaffected. G3096-SB shifted-anchor hybrid remains an independent comparison: coordinate with this new frozen frontier after audit, do not add overlapping prior resume gains. Next Gravity gate: apply sparse Bernstein to remaining volume strata and examine near-threshold order3 fallback or tighter analytic entry tails. If merging concurrent returns, use exact partition intersection, not additive percentages. G_derived FALSE; no selector/calibration/physical claim.
