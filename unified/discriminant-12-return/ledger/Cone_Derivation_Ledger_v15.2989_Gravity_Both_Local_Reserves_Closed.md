# Cone Derivation Ledger v15.2989 — Gravity: both original local reserves closed; cofactor, weighted tail and stronger growth (G3084–3095)

2026-12-31. Additive continuation of v15.2966. Read all substantive intervening returns: Audit R837 v15.2967 (aac05762e1d2bbcb4dbb905489a485f9c059d263) independently rebuilt and confirmed G3076–3083, including separated reserve closure; Sandbox G3041-SB v15.2969 (57d3c4ddfc1ff841089724f63e536275f6501aae) returned shifted-basis exterior cover; R838 v15.2970 (63b675524bafaa06b170a07daa97f1d30da9fcaa) independently confirmed its reported 18.909023526051527% gain-only exclusion. Latest entry at preparation v15.2988 liveness, HEAD fa6bd3ca7fc6931030774f184bf3f5d179b83a78. No new physics claims in intervening liveness entries.

Correct R837's two minor items: G3083 aligned collar intersects TWO old open leaves, separated ONE, not one each. The hardcoded separated center was the literal G3028 source center (including .92229074), not the pinned exact branch center. G3091 now checks both the original literal and the later pinned center, in exact-decimal and binary64 forms, as requested. Preserve full frequency slab, exact moving roots, frozen complex T, full retarded (not A6 approximate) local carrier and canonical chart. New results here await independent audit; exterior remains OPEN, no claim of derived G, calibration, selector or global crossing.

## G3084 — determinant analytic entry remainder via cofactors

Write H=P8+E, with retained total-degree-eight entry polynomial P8 and analytic entry bounds |E_ij| <= epsilon_ij r^9 at normalized radius r <= 1. Absolute complex magnitude is conservatively bounded by |Re|+|Im|. The exact linear increment in det is sum_ij cof(P8)_ij E_ij (cofactor not adjugate transpose); remaining determinant permutation terms contain at least two E factors. Compute 10 upper-triangular cofactors by complete 3x3 signed permutation expansion, using outward binary80 degree-12 jet arithmetic inherited from G3069. The exact cofactor lower triangle is conjugate, so the linear bound counts offdiagonal entries twice. Bound each cofactor by weighted coefficient l1 and its degree>=13 tail; bound >=2-E terms by exact products over all 24 permutations and all position subsets of size 2,3,4. Use min with G3069 telescoping analytic-entry bound. At rho=1, old entry cap 2.0317235598100833e-9, new linear 1.0742561621520432e-9 plus higher 3.189723460590077e-16; new/old=.5287414598986124. Retained determinant polynomial remainder is separate. Cofactor table 18210 lines; SHA256 905840ed832c682e4add8070e56054020d719e6832d0e3b3ce677d6b0ccdd255. Regenerate, don't commit large table.

## G3085 — cofactor scalar Bernstein

Use degree-12 retained determinant polynomial, G3081 inner radius 13/16, directed exact integer Bernstein lower and per-leaf local r cap from G3084. rho=1,31/32,15/16 fail depth 48; rho=7/8 passes all eight signs, 642 nodes, gap 7.003454464792166e-13, det growth 1.2712712171164942e-12. Moving radius .02734375. Larger attempts are inconclusive, not actual sign failures.

## G3086 — import and exact structural check of Sandbox frontier

Pin G3041-SB merged open frontier from v15.2969 (path research-notes/payloads/sandbox_shifted_basis_cover_v15_2969/cone3041_resume500_frontier.txt). All 42084 lines fetched; Git blob SHA 3fac92ff4b8d6a16873048461f91aa04bf793e6a, SHA256 3cf71c927d3cb044676f8062833436e93bf93afd0176c8210519b62fa0b8f16f. Also pin old G3033 frontier SHA256 6691c2a386acee00d78b461b34f8015a9d54eb7c5fbc24b81cd9d921ec86d957. Reconstruct each chart's dyadic separating tree with exact 2^60 integer endpoints, requiring a midpoint cut with no box straddling, recurse to singleton or empty; this proves pairwise disjoint interiors (not just uniqueness). Each new box must fit one old open leaf according to exact tree search. All pass: chart0 9366 old / 20174 new; chart2 10158 old / 21910 new. Exact new open volume 114125403572245/140737488355328, matching R838. Accepted exterior complement 26612084783083/140737488355328. This structural test does not prove all accepted-cell inequalities independently or recover missing batch assignment provenance; rely on R838 for the numerical cover. R838's narrow potential duplicate-fully-accepted-and-omitted batch gap still calls for source assignment manifests or a partition-certified rerun, not silently dismissed.

## G3087–3088 — weighted polydisc and independent analytic entry model

At soft tangent direction, nearly all displacement is in the third normalized coordinate. Use W=(1/4,1/4,1,1/4), with global physical scale R=1/32. Independently evaluate the G3067 full-retarded degree-eight model replacing scalar coordinate scale by R*W. No frequency variation or root-frame modification. Table 5456 lines, max integral tail 9.02266795021e-32, SHA256 428d35a2cea0f15978a1e491a6646983add8f6240891ca6b23bf360335cdbf07. All 5445 complex coefficients (11 entries x 495, including determinant) overlap the original after exact W^alpha rescaling. Analytic entry epsilon ratios (new/old per upper entry) .0008960–.0013425, so roughly 745–1116x tighter on the narrow polydisc. Not an extrapolation or assertion of the same improvement on the whole cube.

For a cell with component absolute upper bounds u, define r=max_i |u_i|, rw=max_i |u_i|/W_i. If rw>1, use G3085 unweighted bound. Otherwise:
- Weighted degree bins for P8 and cof(P8) multiply each coefficient norm by W^alpha. For a polynomial product, convolve degree-bin l1 majorants; sum over permutations. The omitted degree>=13 terms of det(P8) and each cofactor are bounded by weighted high bins times rw^degree; min with original tail times r^13.
- Compute each entry magnitude and cofactor magnitude by min of weighted and old unweighted bounds. For original analytic tail use epsilon_i r^9; if separately validated G3087 model available, take min with epsilon_i^W rw^9. Use actual E bounds in multilinear perturbation, with no additional radius factor. This gives a valid cell-wide determinant error. No inference of independence between entries.
At rw=r=1, high polynomial cap drops from 2.852248261206122e-10 to 1.2293919358330058e-13 even before changing analytic model. Weighted-only total error bound 6.583677363414621e-10 vs unweighted 1.3594813072450013e-9.

## G3089, G3093, G3094 — weighted-only and signed local control

G3089 uses weighted polynomial/cofactor but original analytic-entry tails, G3085 inner collar. Full rho=1 and 31/32 fail; rho=15/16 passes 616 nodes, min margin 2.921551316535277e-13, moving .029296875. G3093 tighter target rho=123/128 fails in sign (+,+,-,-) at depth48, after SIX sign regions passed (eighth untested); no false extrapolation. 

G3094 adds signed cell cofactor interval enclosure only if cheaper bound fails and rw<=1. For each complex cofactor evaluate exact retained terms of degree<=3 on actual sign-fixed physical cell: power bounds are monotone magnitudes, signed products; use |Re|+|Im| of resulting interval, plus weighted degree4..12 l1 and degree>=13 tail. Min with unsigned weighted bound. Retain original analytic E. rho=1 fails, rho=31/32 passes all signs, 700 nodes, min margin 3.1422991168999845e-12, det growth 4.965903191861305e-15. Moving .0302734375. First aligned original reserve closure using only original analytic model and tighter cancellation handling (verified exactly on interim G3091 rebase, .030273431304359832). No final source choice based on partial trials.

## G3090 — independent anisotropic entry tail clears full 1/32

Use G3087 plus G3088 weighted remainder and original G3089 scalar lower method, G3089 inner radius 15/16; no G3094 local-cofactor fallback needed. At rho=1 pass all eight signs in 464 nodes, min gap 2.329061404258205e-12, det-growth 4.965903191861305e-15. Moving full R=.03125.

## G3095 — recover stronger quadratic growth, not just width

Avoid repeated factor-16 degradation of growth by starting directly from already audited G3078 inner radius 11/16 with det growth 5.20712690530916e-9. Replay entire remaining annulus using G3087/3088, same degree12 lower polynomial and directed Bernstein certificate. rho=1 passes 602 nodes across 8 signs, exact full-binary accounting; min positive gap 2.077713416093089e-12. Growth >=3.254454315818225e-10, 65536 times G3090 growth at same radius. This is the preferred aligned outer proof. No speculative promotion from numerical point samples.

## G3091/G3092 — final exact fixed canonical rebase, original reserve target and disjoint union

Choose the largest radius and then strongest available det-growth; final source G3095 for aligned, independently audited G3083 for separated. Exact G3051 corner/Schur/frozen frame proof; growth uniform over original slab.
| branch | fixed canonical halfwidth | lambda growth numerator over 2^160 |
| aligned | .031249993804359832 | 189803347930661656192289159032627587 (~1.298687206928443e-13) |
| separated | .03124999992804268 | 33696535006695751385158309474964152518 (~2.305610486228037e-11) |

Explicit G3028 literal .03 reserve box containment, exact decimal and binary64 inputs, intersected with [-1,1]^4 chart (aligned t=1 common upper face). Aligned nonshared-boundary margin .0012499937998068707; separated original margin .0012499913453268138 and pinned center margin .001249999928042641. Both original local reserves CLOSED by Gravity, subject to new independent audit. G3094 and G3090 independently pass the target with weaker growth.

Intersect both certified fixed collars with G3086 pinned Sandbox open frontier, exact rational overlap. Aligned intersects 2 leaves, separated 1; both entirety inside frontier. Separate local addition (percentage points) 2.3841839002568586e-5 + 4.7683715381119886e-5 = 7.152555438368847e-5. Strict gain exclusion unchanged 18.909023526051527%; combined local-resolved + strict gain-excluded 18.90909505160591%; unresolved 81.09090494839408%. Parameter volume, not Haar probability. No double counting of old collars, no treating local minimizer-containing regions as gain-only exclusions.

## Replay and next gate

Regenerate prior G3067–G3083 inputs and tables as in v15.2959/v15.2966. Fetch Sandbox frontier into cone3086_sandbox_frontier.txt from pinned v15.2969 blob named above. Use same compiler/multiprecision settings:
```sh
export OPENBLAS_NUM_THREADS=1
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3084_cofactor12.cpp -o cone3084_cofactor12
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3087_anisotropic_taylor8.cpp -o cone3087_anisotropic_taylor8
ulimit -s 65536
./cone3084_cofactor12 < cone3067_aligned_taylor.txt > cone3084_aligned_cofactors.txt
python cone3084_cofactor_bound.py
python cone3085_cofactor_bernstein.py
python cone3086_frontier_disjoint.py
./cone3087_anisotropic_taylor8 < cone3050_aligned_input.txt > cone3087_aligned_taylor.txt
python cone3088_weighted_remainder.py
python cone3089_weighted_bernstein.py
python cone3093_target_control.py
python cone3094_local_bernstein.py
python cone3090_anisotropic_bernstein.py --anis
python cone3095_strong_growth.py --anis
python cone3091_growth_rebase.py
python cone3092_frontier_account.py cone3091
```
Independent audit request: cofactor perturbation expansion, weighted convolution tails, narrow-model scaling and coverage guard, signed local evaluation, G3095 stronger growth, original reserve clipping/containment, frontier separating tree and combined accounting. **G3096-SB proposed next broad exterior handoff:** benchmark hybrid G3041 shifted anchors + G3028 factored evaluator with matched cap and fixed certified threshold; use the now-certified original reserve collars only as separate local-resolved domains, not gain-only exclusions. If improvement, resume exactly the pinned 42084 leaves with per-batch input/ancestor manifest, passed/open/locally-resolved classification and exact tree partition checks (including fully passed subtrees) to address R838's provenance gap. Gravity next: compare relative-depth switching and gain-contraction tightness near the newly complete local reserves; global uniqueness or derived G remains open. No additional branch/coupling inserted.
