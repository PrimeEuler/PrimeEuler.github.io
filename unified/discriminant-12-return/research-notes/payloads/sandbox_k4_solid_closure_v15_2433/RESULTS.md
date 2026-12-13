# RESULTS — Gates 2538–2540 sandbox run (2026-12-12)

Handoff executed: Gravity v15.2431 (Gates 2538–2540), parents
v15.2428/v15.2429 (payload `sandbox_k4_curvature_apparatus_v15_2428`).
Frozen sources byte-identical to the v15.2405/v15.2428 deposits;
all new code is additive. κ = C = 1, η_s = 3/4, a = t/√3 throughout.

## Frozen-source hashes (SHA-256)

- src/runner_core.py (frozen, unmodified):
  ceb452e1a5340d5eabf8e8b2e0c0f4de13feca9df77445e9500e7ab7e1a5577f
- src/k4_common_full_metric_assembly_v15_1347.py (frozen parent):
  324d02169b3791f7bf07efa7a8c65450a4c5c7ddb48951880811355b59c995f5
- src/optics_v152403_reference.py:
  8af1d2e05dd1309accd25cc97bbdbd5c50aac75caab220828388eaffb09dc167
- src/runner_core2.py (additive: frozen runner with ONLY the `_emit`
  callback extended to also pass P, Ṗ, f, ḟ):
  23816e326b47251b8bb86e4886999b4588f3af9e61b71e3de87d7bca0d934e70
  Parent-row equality vs the deposited Gate 2535 rows is exact (0.0)
  at N16 and N24 — the extension changes no evolution output.

## Gate 2538 — solid closure of δG = κ(δT_solid + T_Maxwell)

π reconstruction with parent conventions (v15.833/v15.1314/v15.1315/
v15.1318): scalar φ^I = x^I + ∂^I P ⇒ π^long_i = ∂_iP (runner state
`p` ≡ P); vector φ^I = x^I − f^I (MINUS, v15.1318) ⇒ π^trans_i = −f_i
(runner state `v` ≡ f); π_i = ∂_iP − f_i, π̇_i = ∂_iṖ − ḟ_i.
δT_solid from the independent variation of
F = C(det M)^{1/3}(1 + η_s J), J = tr(M²)/(tr M)² − 1/3
(code/solid.py; analytic δF_,M by centred ε-difference on the matrix
function; cross-checked against ε-differences of the exact T to
2e-10, the finite-difference floor). δG by Route A: centred
ε-difference (ε = 1e-3) of the FULL curvature operator on ε-blended
metric series — see the Route B finding below.

Self-checks of the solid variation (all at the functional level):
background T from the exact functional vs diag(3,−1,−1,−1)/t² ≤ 9e-16;
scalar δρ vs the v15.1314 formula 1.3e-18; δp_x − δp_z vs v15.1315
3e-11; vector δT^0_y, δT^y_z vs v15.1318 ~1e-19; δT_solid STF vs
(4η_sF0/9)U^STF exact to ~4e-19 at the events; Gravity's U/w formulas
reproduce the functional's δT to 6.6e-10 ONLY with the full perturbed
tetrad (background-legs-only differs by 9.4e-4 — frame terms, not an
error).

Residuals R = δG − κ(δT_solid + T_Maxwell), background tetrad, Route A
(max |component| over all 10; full per-event tables in the outputs):

| config | t = 1 (all points) | origin, evolved | offcenter/generic, evolved |
|---|---|---|---|
| N16 nt25 | ≤ 2.5e-7 | ≤ 3.9e-8 | ≤ 6.4e-4 (0i only) |
| N24 nt25 | ≤ 1.7e-7 | ≤ 2.3e-8 | ≤ 1.5e-3 (0i only) |
| N32 nt25 | ≤ 2.5e-7 | ≤ 2.2e-8 | ≤ 1.5e-3 (0i only) |
| N32 nt49 | ≤ 1.4e-6 | ≤ 2.0e-8 | identical to nt25 at evolved slices |
| N32 amp 0.05 | ≤ 2.8e-7 | ≤ 3.3e-8 | exactly ¼ of amp 0.1 |

At every evolved offcenter/generic event the entire excess over
~6e-6 sits in the 0i momentum components; all other components are
≤ 6e-6 pointwise at all events and grids. Mode audit on the full N24
grid (outputs/g2538_modeaudit_n24.json): at t = 1.06 the momentum
residual power is ~100% in the top shell k ∈ [6,9) (longitudinal
4.3e-10, transverse 1.19e-9, total 1.62e-9 in the audit's power
normalization; low/mid shells ≤ 1e-26), while R00 ≤ 3.9e-12 and
spatial ≤ 2.5e-10 on the whole grid. A wrong sign or coefficient in
δT would pollute all k (cf. the v15.1314 no-solid negative controls,
~1e-3 at all modes); concentration in the top shell identifies the
evolved 0i residual as high-k truncation of the assembled
representation, not a source mismatch. nt49 ≡ nt25 at evolved slices
excludes time-stepping as its origin; amp 0.05 = ¼ × amp 0.1 confirms
the quadratic (second-order-in-source) response.

Background first, as required: G_bg = κT_solid,bg from the functional
exactly (≤ 9e-16). With δT_solid included, the Gate 2535 "background
residual" is exactly κδT_solid's metric (δF) part — the matched
comparison is the expected null. No selector, no G.

Two defects found and fixed during the run (full detail in RUN_LOG):
(1) the inherited linearized-δG assembly (Route B: curv.py linearized
Ricci + G = Ric − ½R·g_bg) omits the −½Rsc_bg·δg term and its
linearized Rsc omits tr(δg⁻¹·Ric_bg); Route B deviates from Route A
by up to ~1.2e-2, concentrated in trace/diagonal-common parts —
a finding about the v15.2428 evaluator's linearized branch (its
STF/Q-type differences are insensitive, consistent with Gate 2535's
1e-9 null). Route A is authoritative here. (2) The Maxwell physical
stress used the mask-zeroed source (k = 0 removed), dropping the
homogeneous mean density; fixed by ρ_c = eval_at(r) + src["R"]. Before
the fix the t = 1 residual was exactly a⁻⁴R̄ = 9·source_mean
(7.3656e-5 at N24), point-independent and 00-only. The same omission
existed in the prior run's Gate 2535 T construction, where ρ̄ was
absorbed inside its stated ≤ 7e-3 residual.

Recorded observation (not investigated; closure holds): the π
history norms stored in the Gate 2538 outputs at t = 1.08
(max|P̂| = 1.0206025503154374e-06, max|Ṗ̂| = 2.1644611915314502e-05)
have mantissas matching v15.1314's reported 1.0206025393452533e-4 /
2.164461201399428e-3 with a ×100 reporting-normalization difference.

## Gate 2539 — memory-bounded arbitrary-event evaluator: PASS

DiskEvaluator (code/evaluator.py + code/snapshots.py): the frozen
reconstruct (runner_core2) emits one compressed .npz per RK node
(25 nodes; 20.6 MB at N16, 78.5 MB at N24 on disk); evaluation at an
arbitrary event loads only a 5-node Lagrange stencil (no full
coefficient history in memory), derivatives by Fourier multipliers
and stencil time differentiation; extrapolation is refused
(ValueError). Verification (outputs/g2539_verification.json,
g2539_continuity_fix.json):

- parent rows vs deposited Gate 2535 rows: 0.0 (N16 and N24)
- node reproduction vs the curv point pipeline: metric values exact
  (0.0 at t = 1, ≤ 3e-21 interior); Ricci at nodes ≤ 2.2e-9 interior,
  4.9e-6 at the boundary node t = 1 (one-sided stencil difference)
- off-node (t = 1.01/1.03/1.05) vs a direct nt = 41 run whose nodes
  land on those times: metric ≤ 1.5e-12, Ricci ≤ 2.4e-9
- stencil-width sensitivity (5 vs 7 nodes, same t): ≤ 6.2e-12 in g;
  FD consistency of the returned time derivative: 3.7e-10 at dt = 1e-4
- tetrad/null normalization at off-node events: Gram error, null
  norm, |g·g⁻¹ − I| all ≤ 3.3e-16
- memory: evaluator-only peak RSS 177 MB (three evaluators loaded);
  the full verification process (including two frozen runner runs)
  peaked at 1484 MB. The frozen source series did not OOM at
  N16/24/32 in this stage, so the contingency sub-gate was not needed.

## Gate 2540 — Fermi mirror / null-shooting radar: apparatus verified; L³ coefficient converged at N24/N32 (N16 under-resolved)

Construction (declared; code/radar.py): central observer = timelike
geodesic through the vertex, initial velocity = slice-normal tetrad
leg e_0, Fermi frame = parallel-transported tetrad; mirror prepared
on the spacelike geodesic with initial tangent = tetrad leg e_a to
proper length L, initial velocity = parallel-transported u (zero
Fermi relative velocity by construction), then free geodesic; ideal
redirecting transponder; observable = central proper time Δτ between
emission at the vertex event and reception. Vertex: origin point,
t_i = 1.02 (interior node). Background subtraction: analytic FLRW
shooter with identical preparation at the same t_i.

Controls (outputs/g2540_controls.json), run before the field:
- FLRW: Δτ = 2L exactly — deviation ≤ 7e-15 at L = 0.01 and 0.0025,
  on +x, −x, +y arms. An independent 1D radial reduction with
  hand-coded Christoffels agrees to its own discretization error
  (1.0e-6 at L = 0.01, 1.7e-8 at L = 0.0025, shrinking ∝ step⁴).
- Static harmonic potential (ε = 1e-3): measured (Δτ − 2L)/L³ =
  −1.3333333e-3 (x), +1.3333333e-3 (y) at both L values. The first
  analytic prediction (−ε/3) assumed a held mirror and was wrong for
  this apparatus; the corrected prediction including the free
  mirror's geodesic fall during the round trip is ∓4ε/3, matching
  the shooter to ~1e-8 relative. Shooting residuals ≤ 2e-16,
  null-norm drift ≤ 3e-14 throughout.

Field (outputs/g2540_field_*.json, g2540_summary.json): δΔτ =
Δτ_field − Δτ_bg is a pure L³ effect on every arm (successive
halving ratios 7.86–7.95 ≈ 8; no O(L) Born term survives the
apparatus cancellations):

- N16: c_x ≡ δΔτ/L³ = −1.06e-3 (+x and −x bit-identical; the odd
  sector vanishes at the origin vertex), c_y = −1.48e-2;
  x−y differential at L = 0.01: +1.38e-8.
- N24 (+x, L = 0.01): δΔτ = +2.77e-8, c_x = +2.77e-2.
- N32 (+x, L = 0.01): δΔτ = +2.71e-8, c_x = +2.71e-2.

Grid sequence for c_x at L = 0.01: N16 −1.1e-3, N24 +2.77e-2,
N32 +2.71e-2. N24 → N32 moves by 2.4%: the coefficient is converged
at the N24/N32 level within ~2.5%, and N16 is simply under-resolved
for this curvature-level observable (its spectrum truncates at
k < 8, cutting the k ∈ [6,9) shell that the Gate 2538 mode audit
showed carries the relevant content). The N16 L³ law and vanishing
odd sector stand; the N16 coefficient values do not. Converged
headline (N32): c_x = +2.71e-2 at the origin vertex; the x−y
differential is available at N16 only (+1.38e-8 at L = 0.01) and is
reported as under-resolved pending N24/N32 y-arms. No
identification with the v15.2401 T_free coefficient is claimed: the
mirror preparation here is the Fermi-transported transponder of
v15.2426, and the identification was not part of the staged pass.
Nothing Born-approximated or local is relabeled as radar.

Gate 2537 optical diagnostic from the Gate 2538 samples
(outputs/g2540_optical_diag.json): A(n) = Ric_00 + Ric_nn ∈
[1.78, 2.08] at the sampled events (background 2/t² dominates),
A − κ(T_00 + T_nn) ≤ 1.7e-7 everywhere; J(n) = Ric_0n = 0 at the
origin (symmetry), up to 9.1e-3 at the generic point at t = 1.06,
with J − κT_0n reproducing exactly the known high-k 0i residual
(≤ 1.5e-3).

## Audit handoff note

Deposit order: payload first, then the three return entries staged
by gate (2538, 2539, 2540). Snapshot .npz binaries are NOT in the
payload (281 MB total); their meta.json files are
(outputs/snaps_*_meta.json, including parent rows) and regeneration
is one command per grid (code/snapshots.py). All other raw outputs
are deposited. The two evaluator defects found in this run (Route B
linearized-δG assembly; Maxwell mean density) are documented in
RUN_LOG with before/after numbers; the Route B finding concerns the
v15.2428 payload's linearized branch and is flagged for Audit's
attention rather than silently superseded.
