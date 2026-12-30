# Cone Derivation Ledger v15.2966 — Gravity: direct canonical reserve closure and scalar Bernstein aligned growth (G3076–3083)

2026-12-30. Additive continuation of v15.2959. Independent Audit R836 v15.2960 (095d7896872a3d3330eb74a3fee8fcd712843584) reproduced G3054–3075, the ledger sweep and Sandbox clock-sign probe with no discrepancies. Live head at deposit preparation 3a0ecccd8425d8d48f386e383a957fab9ed30d4c (v15.2965 liveness); intervening entries are liveness only, not new scientific gates. This new work awaits independent audit. Preserve the full frequency slab, exact parametric roots, complex shifted Gram, full retarded compact secant, frozen T congruence, and branch-specific eigenvalue. No physical G or selector claim.

## G3076 — direct canonical separated root model

Instead of developing the separated carrier in the noncanonical homogeneous chart and inscribing a smaller canonical collar under F, apply the exact chart involution F(x,y,z,t)=(-y/z,x/z,-1/z,t) to the moving root box. Use the G3019 chart-swap identity A(F(q))=A(q) diag(1,1,-1,-1); flip rows 2 and 3 of the frozen T (zero-indexed). This preserves the shifted Gram congruence at matched physical points and the branch lambda/frequency slabs. Max root-center component displacement in canonical coordinates <= 7.195731845806653e-11. Reuse G3067 degree-eight full-retarded model, physical scale 1/32, and G3069 determinant extension through degree 12, with the new exact input. All 5456 Gram output lines and 1821 det output lines present after a workspace interruption. Maximum integral jet-tail cap 1.12112421714e-31. Generated table SHA256:
- cone3076_separated_taylor.txt: 3d9e23397b491e0065c6c673df24bdb399b84fa2b9e1d6578f2dc933dd0e310f
- cone3076_separated_det.txt: c2e66f9f21d56b47f727a4f52872b3f505dd428e0a9d62790d5b35c7930ed02e

## G3077–3078 — directional positivity and exact lower orthant polynomials

At vertices of a physical u-cell, instead of requiring positivity of the entire surrogate curvature matrix, test x^T(C(v)-T-(mu+e)I)x>0 for all x=Dp^-1 V^-1 u in the cell's interval enclosure. The centered quadratic expansion keeps exact squared intervals. Positive hat interpolation weights imply the same bound for actual x at the interpolated u; e covers matrix interpolation error. PSD leaves remain accepted by G3073. Aligned rho=.75 and .6875 fail the cell caps; rho=.625 passes 143 cells (57 PSD, 15 directional leaves), depth 22, 432 vertices. Moving radius .01953125, det growth >=8.568982275400575e-9.

Partition physical u into eight sign orthants (aligned u_t<=0). Before any curvature frame construction, replace each uncertain monomial coefficient by the lower endpoint if the monomial is nonnegative on that orthant, upper if negative. Thus the exact endpoint polynomial is a pointwise lower bound on the retained determinant. Recompute frame independently for each fixed endpoint polynomial. For directional fallback subtract scalar remainder tau(r)*r_cell^9 and add the remaining normal budget min(a*l-eta*l^2,a*h-eta*h^2) on |u_t| in [l,h]; this minimum is valid by concavity. PSD path unchanged. rho=1,.875,.75 fail caps, rho=11/16 passes all orthants in 52 cells / 30 PSD leaves (no directional leaves needed on this final successful trial), moving radius .021484375, minimum det-growth >=5.20712690530916e-9.

## G3079 — scalar Bernstein annulus

Use the G3078 moving collar as inner certificate. For each sign region, substitute u_i=sign_i*r*x_i, x_i in [0,1]. Choose lower endpoint signed coefficients, round down to 2^-240 integer fixed point, and subtract a quadratic growth requirement old_growth/16 times physical R^2 ||u||^2. Convert tensor power -> Bernstein with exact nonnegative rational binomial factors and common denominator 2^240*lcm(C(d,k))^4. Midpoint de Casteljau floors only downward; positivity of every lower coefficient over a leaf bounds the polynomial itself. Compare to an upward-rounded analytic error tau(r)*r_cell^9. Skip only cells wholly in the previous moving certified collar. Partition identity n=2(accepted+inner)-1 in each orthant. No reliance on auxiliary all-directions curvature positivity outside the old collar.
rho=1,31/32,7/8,13/16 fail at depth 44. rho=3/4 passes all signs, 624 nodes, positive minimum gap 6.9501081215720766e-12, growth 3.254454315818225e-10, moving radius .0234375.

## G3080 — direct canonical separated growth at full 1/32

Run unchanged G3073 physical-coordinate hat PSD test on G3076 direct canonical model. rho=1 passes in 861 nodes / 431 leaves, depth 15, 1456 vertices, max interpolation allowance .393102722808549, normalized tail .3218971445486635. Exact growth >=5.7278427618962866e-8. No canonical radius reduction via old homogeneous coordinate enclosure.

## G3081 — explicit degree-12 Bernstein scalar bound

Use G3069 full determinant of retained H8 through degree 12, intersecting low <=8 coefficients as before and retaining degrees 9..12 directly rather than treating as error. Exact root constant and tangent linear zeros follow from G3037; analytic entry error starts at 9. The scalar error now bounded by (err_entry(r)+ptail*r^4)*r_cell^9, where err_entry is the independent permutation telescoping bound with true entry remainder. Higher-degree polynomial remainder starts at degree 13, so using r^4 rather than r_cell^4 is conservative. Same directed Bernstein math with DEG=12 and inner G3079 radius. rho=1,31/32,7/8 fail depth 48. rho=13/16 passes all signs in 518 nodes with min positive scalar gap 3.8710041564514503e-13 and det growth >=2.0340339473863907e-11. Moving radius .025390625. Larger trials failing are not evidence of actual determinant negativity.

## G3082 — independent cross-chart low-jet consistency check

From original homogeneous H8, evaluate the exact interval chain rule at canonical root enclosure for F. For normalized physical displacement scale R, C'_j=sum_i C_i J_ij and second derivative coefficients use sum_{i,l} D_il J_ij J_lk + R sum_i C_i F''_{i,jk}; divide by 2 for pure second Taylor coefficients. All 165 complex constant, first and second coefficient overlaps (including determinant) pass. This is a consistency check, not a replacement for exact G3019 symmetry and full independent audit.

## G3083 — exact fixed canonical reserve and frontier account

Rebase by G3051 exact corner, Schur and frozen frame bounds. For separated use canonical root/center directly, with no second F map. Exact fixed dyadic box width and eigenvalue growth:
| Branch | fixed canonical halfwidth | lambda growth coefficient lower bound |
|---|---:|---:|
| aligned | .025390618804359832 | 16066387048235168147367061960940628 / 2^160 (~1.09931e-14) |
| separated | .03124999992804268 | 33696535006695751385158309474964152518 / 2^160 (~2.30561e-11) |

The exact full original G3028 separated nominal .03 box is contained, including both source-decimal and binary64 versions of its center and halfwidth, with extra minimum margin .0012499913453268138. **Separated local reserve closed by this lane, pending independent audit.** Aligned remains at 84.6354% of nominal radius; it is not closed. The two fixed collars disjointly intersect the exact hash-pinned G3033 open partition, one leaf each, wholly open. Gain-only exclusion unchanged 9.199377433570621%; local-resolved addition 0.000058074136510460955 percentage points, combined resolved 9.199435507707133%, open 90.80056449229286%. Do not conflate the local reserve result with global minimizer proof or add old collar volumes again.

## Replay and handoff

Use previous G3067–3075 sources, generated tables and pinned frontier. From research-notes with Python numpy and mpmath, same compiler settings and large stack:
```sh
export OPENBLAS_NUM_THREADS=1
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3067_full_taylor8.cpp -o cone3067_full_taylor8
g++ -O3 -std=c++17 -ffp-contract=off -fno-fast-math cone3069_det_extension12.cpp -o cone3069_det_extension12
ulimit -s 65536
python cone3076_canonical_input.py
./cone3067_full_taylor8 < cone3076_separated_input.txt > cone3076_separated_taylor.txt
./cone3069_det_extension12 < cone3076_separated_taylor.txt > cone3076_separated_det.txt
python cone3077_directional_hat.py
python cone3078_orthant_hat.py
python cone3079_scalar_bernstein.py
python cone3080_canonical_proof.py
python cone3081_degree12_bernstein.py
python cone3082_canonical_replay.py
python cone3083_growth_rebase.py
python cone3068_frontier_account.py cone3083
```
Audit request: rederive chart-swap frozen T, low-jet chain rule, directional/orthant lower proof, directed Bernstein conversion and split, analytic remainder separation, exact original reserve containment and disjoint frontier accounting. Next Gravity gate: cofactor-preserving analytic entry remainder for aligned determinant; radius deficit concentrated near soft tangent direction at t=0, not a global matrix-PSD failure. Broader gain-only exterior remains separate Sandbox G3041-SB. No independent audit yet for G3076–3083.
