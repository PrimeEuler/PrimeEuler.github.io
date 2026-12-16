# Cone Derivation Ledger v15.2548 — External Audit Round 794

**Scope:** independent verification of `v15.2547`, the large Sandbox
K4 trace-discriminator return (gates 2638/2642 execution, comparators
2643–2658, 206-file payload `sandbox_k4_trace_discriminator_v15_2547/`:
fresh full-matrix archive, actual Jacobi-ray/radar measurements,
Maxwell/initial-slice comparators).

**Frozen-producer provenance confirmed.** `runner_core.py` in this
payload hashes identically (`ceb452e1...`) to the frozen copies already
cited in `v15.2428`/`v15.2433`/`v15.2440` — the "frozen v15.1347
producer unchanged" claim holds.

**Independently recomputed §1/§2's headline identities from the raw
deposited tensors (not the precomputed `scalars` blocks), from
scratch:**
- Loaded the raw `Weyl_C` (4×4×4×4), `ER`, `K` arrays from
  `archive_n24nt25_A01.json`'s origin event and built `W_ij =
  Weyl_C[i+1,0,j+1,0]` myself, then verified
  `STF(E^R) = W - STF(Ric_sp)/2` and `STF(K) = -W - STF(Ric_sp)/2`
  directly — residuals `2.6e-16` and `2.3e-16`, matching the claimed
  "≤2.7e-16" exactly, and `‖W‖`/`‖STF(P)‖` matched the archived
  scalars to displayed precision.
- At the offcenter event, recomputed `B^T + ε_ikj Ric_0j/2` from the
  raw `M`, `B`, `Ric` arrays and compared to `M` directly: max
  difference `8.67e-19`, `‖M‖=0.0039053322365173787` — both match
  the ledger's claimed values exactly.
- Confirmed `source_mean=8.18402450095887e-06` and `Rsc=
  5.748245613319145` in the fresh N24 archive against the
  independently-verified archived `v15.2441` `step1_n24nt25.json`
  data (same file already blob-checked in Rounds 790/792/793) —
  exact match, confirming §1's "agree EXACTLY" claim.

**Independently re-executed `stage1_controls.py` from scratch**
against the real archived `step1_n24/32/48/64` files (copied into an
isolated scratch directory, script's hardcoded path retargeted) —
every one of gate 2635's trE^R/trK/Q/C/K-diagonal values, gate 2637's
deltaR/trK-fraction/normratio/optical-trace-identity numbers
(including the N64 cross-check, max diff `4.93e-09`, matching the
claimed `4.9e-9`), gate 2636's mismatch-formula identification (hyp
sign giving exactly 1, dS sign reproducing the quoted mantissas), and
gate 2640/2641's cosine/D_balance/‖W‖/‖STF(P)‖ table including both
negative controls (offcenter `D=1.2789782559180`, generic
`D=1.2697254485512`, generic off-diagonal ER `3.10e-02`) reproduced
exactly as claimed in §2.

**Hand-verified gate 2645's Maxwell comparator exactly:** with
`ξ=√3·ln(1.02)=0.03429915660033359`, the 9-term `B_z(ξ)` polynomial
gives `-0.025630663344560007`, and `√(2/3)·a⁻⁴·B_z² =
0.004459805157110814` (a=1.02/√3) — matches the claimed
`-0.025630663344560007` / `0.004459805157110815` to the last displayed
digit (rounding only).

**Data-citation checks:** `radar_control_n24_x_plus_L001.json`'s
`Delta_tau=0.02000002772281012` and `radar_control_bg_diag_L001.json`'s
`Delta_tau=0.019999999999993117` match the ledger's quoted figures
digit-for-digit, confirming the control-run citations in §3 are
accurate.

**Scope limitation, disclosed honestly (as Round 785 did for the prior
large Sandbox return):** the actual Jacobi-ray and free-mirror radar
integrations (§3–§5's `D_ray`/`Csum`/`Psum`/`Qhat` production tables)
depend on regenerated field snapshots via `snapshots.py` +
`runner_core2.py`, and the entry itself reports these as
memory-intensive enough to have SIGKILLed Sandbox's own (48,25)/(64,13)
refinement attempts (2.38GB+ RSS) and to cost ~26 minutes per radar arm
at N64. Reproducing the full ray/radar campaign was not attempted here;
this round verified the formulas, the archived/local-tensor
reconstructions, and the deposited control-run outputs that do not
require regenerating snapshots, but did not independently re-integrate
the production rays. A tiny (`~3.6e-15`) floating-point-level
difference between the ledger's quoted `D_balance=1.0442244336024742`
and the fresh archive's own `1.0442244336024706` was traced to two
internally-consistent computation paths already visible side-by-side
in the payload's own `stage1_controls.json` (`g2640.D_balance` vs
`g2640.gate`) — not a reporting error.

**No error, no collision found.** The entry's own disclosure of the
blocked refinement runs, the N48 sign-unresolved `Q`, and the missing
solid-STF data at t=1.04/1.06 is consistent with everything
independently checked here.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
