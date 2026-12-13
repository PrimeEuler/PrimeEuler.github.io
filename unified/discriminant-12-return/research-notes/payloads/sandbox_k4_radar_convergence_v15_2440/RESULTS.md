# RESULTS — v15.2436 sandbox request: radar convergence, matched
q_even / T_free / Q_k, mask check, linearized variants (2026-12-12)

Request executed: the "Sandbox next request" of Gravity v15.2436
(gates 2541–2543 return), in its stated priority order: (1) curvature
convergence at the radar event before more shooting, with the
top-shell mask/refinement check; (2) radar length refinement
N24/N32 × (x,y,z) × L ∈ {.01,.005,.0025}; (3) matched q_even and free
radar differential at the same event; (4) strict amplitude-linearized
variants. Event throughout: origin (source centre), t_i = 1.02,
A = 0.1, κ = C = 1. Frozen sources byte-identical to the
v15.2405/v15.2428/v15.2433 deposits; all new code additive. The full
prescribed metric is a comparator, not a nonlinear Einstein solution.
No new G, no quarter selector.

## Frozen-source hashes (SHA-256)

- src/runner_core.py: ceb452e1a5340d5eabf8e8b2e0c0f4de13feca9df77445e9500e7ab7e1a5577f
- src/runner_core2.py: 23816e326b47251b8bb86e4886999b4588f3af9e61b71e3de87d7bca0d934e70
- src/k4_common_full_metric_assembly_v15_1347.py: 324d02169b3791f7bf07efa7a8c65450a4c5c7ddb48951880811355b59c995f5
- src/runner_core_mask.py (LABELED VARIANT, mask line only):
  d8695a8216d6601dc0a158a103fa7fddda55f0f95907814839569b967ecd6673
- src/runner_core2_mask.py (LABELED VARIANT, mask line only):
  c4e8097a9216c7c681458f8b7fb94fd5143555e4aaf4ec390d92720add20d1bd

Reproduction anchor: the step-1 extractions at N24/N32 (nt25) and
N48 (nt17) reproduce the deposited gate-2534 full_A7 E^R and Ric at
every event bit-exactly (max diff 0.0); parent rows match the
deposited v15.2403 rows.

## Step 1 — E^R convergence at (origin, t = 1.02), FULL operator

full_A7 route (full curvature operator on the assembled metric,
Fornberg width-7; NOT the v15.2428 linearized branch). E^R diagonal
and local radar coefficient c_i = −4 E^R_ii/3:

| N (nt) | E^R_xx | E^R_yy | E^R_zz | tr E^R | c_x | c_y | c_z |
|---|---|---|---|---|---|---|---|
| 24 (25) | −0.02160888 | +0.06823532 | −0.00245235 | +0.044174 | +0.02881185 | −0.09098042 | +0.00326980 |
| 32 (25) | −0.02090061 | +0.03922973 | +0.00785758 | +0.026187 | +0.02786748 | −0.05230631 | −0.01047677 |
| 48 (17) | −0.01919023 | +0.00092493 | +0.01818578 | −0.000080 | +0.02558697 | −0.00123324 | −0.02424771 |
| 64 (9)  | −0.01915390 | +0.00466356 | +0.01704591 | +0.002556 | +0.02553853 | −0.00621808 | −0.02272788 |

Successive changes: E^R_xx +0.00071, +0.00171, +0.00004 (settled at
≈ −0.0192); E^R_yy −0.02901, −0.03830, +0.00374; E^R_zz +0.01031,
+0.01033, −0.00114. tr E^R = Ric_00 identically (checked to 1e-16)
and → ~0. Verdict: **the y/z local predictions do NOT stabilize in
the N24–N32 regime** (the regime of the gate-2540 radar); the
sequence bends sharply at N48 and the N48→N64 increments are an
order of magnitude smaller than N32→N48 — convergence onset, not a
certified continuum limit. No continuum value is claimed for
E^R_yy/E^R_zz; residual N48→N64 variation is 0.0037 (yy) and
0.0011 (zz).

Time axis (separate): at fixed N24 the deposited gate-2534 files give
identical E^R for nt = 17/25/49 (differences < 1e-7), and N32 nt49 =
nt25 — the mixed-nt sequence above is a band (grid) sequence, not a
time-stepping artifact. N48 nt25 and N64 nt13 were OOM-killed
(RUN_LOG); N48 is delivered at nt17, N64 at nt9 (peak 5447 MB).

Linearized branch (record only): lin_A7 deviates from the full
operator by up to 4.2e-3 in E^R_zz (N48) — the known trace-term
defect of that branch (v15.2433); it is not used for any headline.

## Step 1b — top-shell mask/refinement check

Production mode audits (gate-2538 machinery, full-grid residual
δG − κ(δT_solid + T_Maxwell), t = 1.06; power in the audit's
normalization, shells in |q|):

- N24: total 0i power 1.6232e-9, 99.9% in k∈[6,9), argmax k = 6.95,
  R00 ≤ 3.9e-12 (deposited gate-2538 result, re-read).
- N32: total 6.1293e-10 (×0.38 of N24); distribution 0.0% below
  k = 6, 58.0% in [6,9), 40.7% in [9,11), 1.3% in [11,14);
  argmax mode q = (−8, 0, −3.5), k = 8.73; R00 ≤ 5.8e-12.

The residual peak follows the retained band's upper edge as N grows
and its total power falls. A fixed physical feature at k∈[6,9)
would have stayed at the same k with comparable power at N32.

Labeled band-variation experiment (production mask untouched in the
headline runs): runner variants with an added spherical cut k ≤ 6 at
N24 (src/runner_core_mask.py, src/runner_core2_mask.py; diff vs the
frozen runners is exactly the mask line plus header). Findings:

- The variant's gate-2538 closure residuals are ~1e-2 in ALL
  components at ALL events including t = 1 (origin t = 1: 1.22e-2,
  vs production ≤ 2.5e-7). Cause identified, not hidden: the
  comparison's Maxwell stress (work/maxwell.py) retains the
  PRODUCTION band, while the variant evolution excludes k > 6 — a
  band-mismatched comparison. The excluded shell carries O(1e-2)
  stress at the sample points.
- Variant mode audit (t = 1.06): 0i power 1.7330e-8 — 10.7× the
  production N24 value — 100% in [6,9) with argmax k = 6.04, i.e.
  piled at the variant's own new band edge.
- Variant E^R at (origin, 1.02): (−0.01839580, +0.07995845,
  −0.00652248) ≠ production N24 — the removed shell carries genuine
  field content; the variant is a different truncation of the same
  equations, not the same field cleaned.

Conclusion: the evolved 0i excess is band-edge-localized under both
independent tests (N-refinement and band variation), its power
decreases with N, and a band-mismatched source manufactures a 10×
larger, again band-edge-localized residual. This supports the
truncation interpretation Gravity asked to have checked rather than
assumed. It does NOT prove continuum vanishing (power fell ×2.6,
not to zero), and point curvature itself remains band-sensitive
through N32 (step 1). The production mask was preserved for every
headline number.

## Step 2 — radar length refinement (gate-2539 evaluator, gate-2540 protocol)

c_i(L) = δΔτ_i/L³, background-subtracted (analytic FLRW shooter,
same preparation; Δτ_bg = 2L, axis-1 spot check identical to axis-0
at 7e-15). Intercept = least-squares fit c(L) = c0 + c1·L² over
L = .01/.005/.0025. Local = same-grid −4E^R_ii/3 from step 1.

| grid | axis | c(.01) | c(.005) | c(.0025) | intercept | local | frac @L=.01 | frac @intercept |
|---|---|---|---|---|---|---|---|---|
| N24 | x | +0.027723 | +0.028275 | +0.028546 | +0.028547 | +0.028812 | −3.78% | −0.92% |
| N24 | y | −0.087210 | −0.089132 | −0.090066 | −0.090075 | −0.090980 | −4.14% | −1.00% |
| N24 | z | +0.001198 | +0.002282 | +0.002789 | +0.002801 | +0.003270 | −63.37% | −14.35% |
| N32 | x | +0.027064 | +0.027470 | +0.027670 | +0.027671 | +0.027867 | −2.88% | −0.70% |
| N32 | y | −0.050177 | −0.051260 | −0.051788 | −0.051793 | −0.052306 | −4.07% | −0.98% |
| N32 | z | −0.012472 | −0.011421 | −0.010934 | −0.010921 | −0.010477 | +19.04% | +4.24% |

The gate-2541 finite-L discrepancies on x (−3.78% N24, −2.88% N32
at L = .01) are finite-arm corrections: under L-refinement the
intercepts close to ~1% of the same-grid local predictions on x and
y at both grids. The z coefficients are near-cancellations at both
grids (local c_z is the small difference of larger terms); their
finite-L corrections are the largest in relative terms (N24 z:
−63% at L = .01, −14% at the intercept; N32 z: +19% → +4.2%) while
remaining small absolutely (≤ 4.7e-4 in c). Minus arms at L = .01
are bit-identical to plus arms on every axis and grid: the radar
odd sector vanishes at the origin. The N24/N32 x-arms at L = .01
reproduce the gate-2540 Δτ bit-identically
(0.02000002772281012 / 0.020000027063881928).

True null norms (per-arm values in the outputs; no blanket floor):
over the 24 production arms, max |null_end| (outgoing leg) =
1.37e-13, max |null_end_ret| (return leg) = 2.64e-13; shooting
residuals ≤ 1.7e-16. On the arm Gravity flagged: this run's N32
x-arm at L = .01 has null_end = 1.368904989362818e-13 at a
bit-identical Δτ to the deposited gate-2540 arm, whose file records
8.29e-13 (and out_resid 1.3e-24 vs this run's 1.1e-16) — the
deposited arm's internal settings are not fully recorded in its
file; this run reports its own true values (RUN_LOG).

Grid axis: c_x intercepts move N24 → N32 by −3.1%, tracking the
local predictions' own grid drift (+0.028812 → +0.027867); per-grid
agreement (~1%) is the meaningful statement until step 1's sequence
settles at N ≥ 48.

## Step 3 — matched q_even, T_free, Q_k at (origin, t = 1.02), N32

q_even from finite-length Jacobi bundles (Born evaluation along
background rays, FULL-mode curvature along the rays; vertex
t_i = 1.02; nt = 49 — see RUN_LOG for the nt reduction), intercepts
from the same L²-linear fit. T_free from the step-2 radar
intercepts, T_free/L² = (c_a − c_b)/2 over the screen axes.
Q_k = q_even − T_free/4. All quantities at the same event, grid,
and (for T_free) arms. Nothing is combined with the t = 1 Jacobi
numbers or the offcenter source benchmark.

| axis k | q_even (Jacobi) | q_even local | T_free (radar) | T_free local | Q_k measured | Q_k local |
|---|---|---|---|---|---|---|
| x | −0.001724 | −0.001773 | −0.020436 | −0.020915 | +0.003385 | +0.003456 |
| y | −0.004120 | −0.004334 | −0.019296 | −0.019172 | +0.000704 | +0.000459 |
| z | +0.005799 | +0.006106 | +0.039732 | +0.040087 | −0.004134 | −0.003915 |

Controls: background (amp = 0) Jacobi q ≡ 0.0 exactly; q_odd ≡ 0
bit-exactly on all axes (origin symmetry). Component deviations:
q_even intercepts −2.8%/−4.9%/−5.0% vs local; T_free −2.3%/+0.6%/
−0.9%. Q_k absolute deviations: 7.1e-5 (x), 2.5e-4 (y), 2.2e-4 (z);
Q_y is itself a near-cancellation (−0.004120 vs T_free/4 =
−0.004824). Measured Q closes: Σ Q_k = −3.5e-5 (local Σ = 0
identically). The q_even intercepts carry the largest deviation;
their likely source is the ray time sampling (17 nodes along the
rays vs 49 in gate 2536, forced by the runner's memory scaling —
RUN_LOG) on top of the Born evaluation shared with gate 2536. This
is a matched single-event comparison at the ~1e-4 absolute level in
Q, not a continuum statement. (Linearized-mode Jacobi intercepts,
record only: x −0.001618, y −0.004410, z +0.005983.)

## Step 4 — strict amplitude-linearized variants

Curvature: centred ε-difference (ε = 1e-3) of the FULL operator
along (g − g_bg) — the strict linearization of the same observable.
|max(E^R_full − E^R_εdiff)| over components at (origin, 1.02):
1.85e-4 (N24), 1.33e-4 (N32), 1.02e-4 (N48), 9.8e-5 (N64) — the
h-nonlinear part of E^R is ≤ 0.3% of the largest component and
shrinks with N; crucially the ε-difference sequence drifts with N
exactly as the full sequence does, so the step-1 N-drift lives in
the linear field's band content, not in operator nonlinearity.

Radar: λ-scaled evaluator (metric = g_bg + λh exactly — the metric
assembly is linear in the snapshot fields; λ = 0 reproduces FLRW
bit-exactly), N24, L = .01, λ = ±0.5, c_lin = (δΔτ(+λ) −
δΔτ(−λ))/(2λ)/L³ vs full c: x 0.027728 vs 0.027723 (+0.017%),
y −0.086988 vs −0.087210 (−0.26%), z 0.001263 vs 0.001198 (+5.4%,
the cancellation axis again). The even-in-h part of δΔτ is ≤ 0.3%
on x/y at this amplitude.

## Convergence bookkeeping (axes kept separate)

- Grid/band: step 1 table (E^R), step 1b (0i residual), per-grid
  radar-vs-local agreement ~1% (x/y).
- Time: E^R nt-independent at fixed N (< 1e-7, nt 17/25/49);
  radar snapshots nt = 25; Jacobi nt = 49.
- Length: c_i(L) monotone in L on every arm; intercepts from the
  stated L²-linear fit; largest finite-L corrections on the
  near-cancellation z axes.

## What remains open

- Continuum limit of E^R_yy/E^R_zz not certified: N48→N64
  increments are ~0.001–0.004. A further doubling (N96/128) exceeds
  this environment's memory for the frozen runner as written
  (∝ nt·N³ spline stack); it would need the streamed/chunked
  source-series variant as a separate equivalence-checked gate.
- q_even intercept accuracy is limited by ray time sampling
  (17 nodes); tightening Q_k below ~1e-4 needs denser ray sampling
  or the disk evaluator along rays.
- Radar at N ≥ 48 not attempted (no N48 snapshots; per-arm
  evaluator cost grows ~N³ in the field dot products).
- No identification with v15.2401's T_free coefficient beyond the
  matched local/integrated comparison above (mirror preparation
  caveat of gates 2540/2541 stands).

## Audit handoff note

Deposit order: payload first, then the ledger entry. Snapshot .npz
binaries are NOT in the payload (261 MB for n24+n32; mask24
snapshots likewise local); their meta.json files are deposited
(outputs/snaps_*_meta.json) and regeneration is one command per
grid (code/snapshots.py; code/snapshots_mask.py for the variant).
All other raw outputs are deposited, including every step-2 arm
file with its true null norms and the failure-adjacent step-1
outputs. RUN_LOG.md records all failures (two OOM kills in step 1,
two in step 3, one tag KeyError, one analysis indexing bug caught
and fixed before deposit) with before/after numbers.
