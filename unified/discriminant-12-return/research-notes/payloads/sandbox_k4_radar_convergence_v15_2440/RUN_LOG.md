# RUN_LOG — v15.2436 sandbox request execution (2026-12-12/13)

Environment: Linux VM, 6 GB RAM (the binding constraint throughout),
Python 3 + numpy/scipy. All production stages run as separate
processes per configuration; every stage checkpointed to its own
JSON output and skipped on rerun if present and valid.

## Launch commands (from the run directory)

- Step 1: `python3 step1_curvature.py <tag> <N> <nt>` for
  (n24nt25, 24, 25), (n32nt25, 32, 25), (n48nt17, 48, 17),
  (n64nt9, 64, 9); peak RSS via `/usr/bin/time -v` where present,
  else resource module inside the runner.
- Step 1b: `python3 run_gate2538_mask.py` (closure, variant),
  `python3 mode_audit.py --tag n32 --snapdir ../outputs/snaps_n32`
  (production N32 audit, cap 9.01), `python3 mode_audit_ext.py`
  (extended bins to k = 14), `python3 step1_mask.py` (variant
  curvature + variant audit driver).
- Step 2: `/tmp/run_step2.sh` (nohup chain: extended audit,
  background isotropy spot check, arms in the order n24 x, n32 x,
  n24 y, n24 z, n32 y, n32 z, then λ arms), each arm
  `python3 step2_radar.py arms <n24|n32> <axis>`, backgrounds
  `python3 step2_radar.py bgcheck`, λ arms
  `python3 step2_radar.py lam`.
- Step 3: `python3 step3_jacobi.py field`, `python3 step3_jacobi.py bg`.
- Assembly: `python3 summarize.py` → outputs/SUMMARY.json.

## Failures and mitigations (all recorded, none hidden)

1. Step 1, n48nt25: killed, exit 137 (OOM). Same failure mode as
   the two prior runs' N64 attempts. Memory model identified: the
   frozen runner's snapshot peak ≈ 6 × nt × (per-slice source
   array) — the CubicSpline coefficient stack multiplies the data
   ~4×. Mitigation: nt 25 → 17 (nt axis independently shown
   irrelevant for E^R at the event: deposited gate-2534 N24 files
   give identical E^R at nt 17/25/49, < 1e-7). N48 nt17 completed,
   peak 4475 MB.
2. Step 1, n64nt13: killed, exit 137 (OOM). Mitigation: nt 13 → 9.
   N64 nt9 completed, peak 5447 MB. (n64nt17 was not re-attempted;
   prior-run history has two kills at that size.)
3. Step 3, Jacobi runner at nt = 81, tf = 1.04: killed twice,
   exit 137 (observed RSS 5856 MB at kill) — the same spline-stack
   scaling (nt 81 × N32 slices). Mitigation: nt = 49, tf = 1.03
   (t = 1.02 is node j = 32 of 49; 17 ray samples). Completed:
   field 72.3 s, bg 71.3 s, peak 3400 MB. This is an nt-only change
   (no truncation, mask, or equation changed); its cost is the
   coarser ray time sampling noted as the q_even limitation in
   RESULTS.md. Gate 2536 also used nt = 49.
4. Step 1b driver, first launch: KeyError in the jobs dict (tag
   mismatch between the closure job and the audit job). Fixed;
   rerun clean. No numbers affected.
5. Analysis bug caught before deposit: an intermediate extraction
   script (and the first draft of summarize.py) indexed the 4×4
   tetrad Ricci as if spatial components sat at indices 0–2,
   producing spurious O(1) Q_k locals. Fixed (offset +1);
   summarize.py rerun; the deposited SUMMARY.json and RESULTS.md
   carry only post-fix values. The 3×3 tensors (E, E^R) were never
   affected.
6. `/usr/bin/time` is not installed in this environment; step-2
   arm timings come from the runners' own wall-clock/RSS records.

## Null-norm discrepancy note (gate-2540 deposited arm)

Gravity (v15.2436) flagged that the deposited gate-2540 N32 x-arm
records null_end = 8.29e-13 while v15.2435's prose claimed ≤ 3e-14.
This run reran that arm under the identical protocol: Δτ
reproduces the deposited value bit-identically
(0.020000027063881928), but null_end = 1.368904989362818e-13 and
out_resid = 1.14e-16 (deposited: 8.29e-13 and 1.3e-24). The
deposited file does not record the internal settings that produced
its diagnostics; both values are ≪ any signal scale in the run.
This payload reports only its own measured values, per arm, in
outputs/step2_*.json: max |null_end| = 1.37e-13, max
|null_end_ret| = 2.64e-13 over the 24 production arms.

## Validation anchors

- Step-1 extractions at N24/N32/N48 reproduce deposited gate-2534
  full_A7 E^R and Ric bit-exactly (max diff 0.0) at all events.
- Step-2 x-arms at L = .01 reproduce gate-2540 Δτ bit-identically
  at both grids; λ = 0 scaled evaluator reproduces FLRW bit-exactly
  (metric and all derivatives, differences exactly 0.0); scaled vs
  unscaled evaluator affinity ≤ 5.6e-17.
- Background radar: Δτ_bg = 2L to 7e-15 (axis 0), axis-1 spot
  check identical (0.019999999999993 at L = .01).
- Background Jacobi control: q ≡ 0.0 exactly; q_odd ≡ 0
  bit-exactly on all field axes.
- tr E^R = Ric_00 to 1e-16 at every grid (identity check inside
  the extraction).
