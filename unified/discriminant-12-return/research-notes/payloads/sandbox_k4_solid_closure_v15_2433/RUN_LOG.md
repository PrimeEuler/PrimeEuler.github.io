# RUN_LOG — Gates 2538–2540 sandbox run (2026-12-12)

Run directory (local): ~/workspace/d12/lane_b/sandbox/runs/2026-12-12-v152431-solid-closure/
(payload code/ and outputs/ are byte copies of work/ and outputs/ there;
snapshot .npz directories outputs/snaps_n16|n24|n32 are local-only,
281 MB total — regenerate with code/snapshots.py, see below.)

## Environment

- Linux, 4 cores (1.5 allocated), ~6–8 GB RAM available to jobs.
- Python 3.12, numpy 1.26.4, scipy 1.11.4.
- Frozen pipeline: src/ copies byte-identical to the v15.2405/v15.2428
  deposits (SHA-256 in RESULTS.md). runner_core2.py is additive: the
  frozen runner with only the `_emit` callback extended to also pass
  (P, Ṗ, f, ḟ); parent rows reproduce the deposited Gate 2535 rows
  exactly (0.0) at N16/N24/N32.

## Launch commands (from work/, with ../src and . on sys.path)

- Gate 2538:        python3 run_gate2538.py            -> outputs/g2538_<tag>.json (n16, n24, n32, n32nt49, amp05; checkpointed)
- Gate 2538 audit:  python3 mode_audit.py              -> outputs/g2538_modeaudit_n24.json
- Snapshots:        python3 snapshots.py 16 25 0.1 ../outputs/snaps_n16
                    python3 snapshots.py 24 25 0.1 ../outputs/snaps_n24
                    python3 snapshots.py 32 25 0.1 ../outputs/snaps_n32
- Gate 2539:        python3 run_gate2539.py            -> outputs/g2539_verification.json (+ snaps_n16)
- Gate 2539 fix:    python3 run_gate2539_continuity.py -> outputs/g2539_continuity_fix.json
- Gate 2540 ctl:    python3 run_gate2540_controls.py   -> outputs/g2540_controls.json
- Gate 2540 field:  python3 run_gate2540_field.py n16  -> outputs/g2540_field_n16_*.json (checkpointed per arm)
                    python3 run_gate2540_field.py n24  -> outputs/g2540_field_n24_a0s+1_L0.01.json
                    N32 arm: run_arm('n32', 0, +1, 0.01, nsteps=24) via run_gate2540_field.py
- Optical diag:     python3 optical_diag.py            -> outputs/g2540_optical_diag.json

## Wall times (representative)

- 2538: ~15–70 s per config. Mode audit ~2 min.
- Snapshots: n16 ~10 s, n24 ~25 s, n32 ~60 s.
- 2539 verification: ~45 s total (incl. two frozen runner runs).
- 2540: controls ~45 s; field arms ~50 s each at N16, ~6 min at N24,
  ~5 min at N32 with nsteps = 24 (evaluator metric call ~0.065 s at
  N16, ~0.5 s at N32).

## Failures and corrections (complete log)

1. **Linearized-δG assembly defect (inherited evaluator branch).**
   The naive assembly (curv.py linearized Ricci + G = Ric − ½R·g_bg)
   omits the −½Rsc_bg·δg term, and curv's linearized Rsc omits
   tr(δg⁻¹·Ric_bg). Together they produced spurious 00/0i residuals of
   1.2e-2–3.3e-2 in the first Gate 2538 assembly. Fix adopted (Route A):
   δG = centred ε-difference (ε = 1e-3) of the FULL curvature operator
   on ε-blended metric series. Route B (curv-lin + corrected scalar
   assembly) still deviates from Route A by up to ~1.2e-2 in δG,
   concentrated in trace/diagonal-common parts; STF/Q-type differences
   are insensitive (consistent with Gate 2535's 1e-9 null, which used
   such differences). Route A is authoritative for this return; the
   Route B finding is flagged to Audit in RESULTS.md.
2. **Maxwell mean-density omission.** maxwell_Tphys used the
   mask-zeroed source (k = 0 removed), dropping the homogeneous mean
   density. Fixed by ρ_c = eval_at(r) + src["R"]. Before the fix the
   t = 1 residual was exactly a⁻⁴R̄ = 9·source_mean (7.3656e-5 at N24),
   point-independent and 00-only. The same omission existed in the
   prior run's Gate 2535 T construction, where ρ̄ was absorbed inside
   its stated ≤ 7e-3 residual.
3. **Gate 2539 continuity test misdesigned (first version).** The
   first "jump" measure compared g at t ± 1e-6 around a nominal
   stencil switch — that is the function's own variation
   (~|ġ|·2e-6 ≈ 1.35e-6), not a discontinuity. A follow-up forced-
   stencil comparison was defeated by the evaluator's stencil cache
   and returned a trivial 0.0. Superseded by the stencil-width
   sensitivity measure (width 5 vs 7 at the same t: ≤ 6.2e-12 in g),
   deposited as g2539_continuity_fix.json with the flawed first
   attempt documented in run_gate2539_continuity.py's docstring.
4. **Static-control prediction error (mine, not the code's).** The
   first analytic prediction for the static radar control (−ε/3 per
   arm) assumed a held mirror. The apparatus mirror is a free
   geodesic; including its fall during the round trip gives ∓4ε/3,
   matching the shooter to ~1e-8 relative. Recorded in
   g2540_controls.json (both predictions retained).
5. **metric_g_dg first draft discarded.** The first implementation of
   the evaluator's light (g, dg) method referenced non-existent
   stored time-derivative arrays; rewritten against the evaluator's
   _field_series and verified bit-exact against the full metric()
   (g and dg differences 0.0) before any use.
6. **No OOM in this run.** The frozen source series at N16/24/32 with
   nt = 25 fit comfortably; the Gate 2539 contingency sub-gate
   (source-series memory optimization) was therefore not needed and
   no equation, truncation, or nt was changed anywhere for memory
   reasons. Full verification process peak RSS 1484 MB was dominated
   by two deliberate frozen runner runs inside the verification
   driver, not by the evaluator (177 MB alone).

## Checkpointing

Every driver skips work whose output JSON already exists; the radar
field arms are checkpointed per (grid, axis, sign, L). Snapshot
directories are checkpointed on meta.json existence.
