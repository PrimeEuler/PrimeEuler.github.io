# Cone Derivation Ledger v15.2501 — External Audit Round 785

**Scope:** independent verification of `v15.2500_Sandbox_K4_FW_Tomography_
Return.md` (commit `8210492`, amended `ce3d2f7`) — Sandbox's large return
(181-file payload `research-notes/payloads/sandbox_k4_fw_tomography_v15_2500/`)
answering the Fermi–Walker/gyroscope-tomography requests from
`v15.2493`–`v15.2495`/`v15.2497`/`v15.2498` against the frozen K4 field.

**Controls first, independently re-verified.** All five deposited control
scripts in `payloads/.../controls/` (`cone2575.py`, `cone2579.py`,
`cone2583.py`, `cone2587.py`, `cone2591.py`) hash exactly to the values
already audited in Rounds 783/784. Their logged outputs
(`control_cone2583.log` checked in full) reproduce the Round 783/784
figures to 8–9 significant digits, with the same benign cross-environment
ODE-solver tail noise observed previously — e.g. this payload's own
Richardson `3.429533656436815e-08` vs this audit's independent
`3.4295336652970875e-08` from Round 783. This triangulates three
independent executions (Gravity's original, this audit's Round 783/784
re-runs, and now Sandbox's own) on the same scripts, all agreeing.

**Field-run claims cross-checked directly against the deposited JSON**
(not re-deriving from the expensive disk-backed snapshot pipeline, which
was not re-executed this round — see limitation below):
`summaries/summary_straight.json` contains `weighted_M_a0.1_N24.M_w`,
matching the entry's quoted "sin²-weighted extracted M_w" table digit for
digit, and `offcenter_ladder.b0.08.M_est`, matching the entry's quoted
"measured" table to the stated 3–4-digit beta-independence precision
(exact match at β=.04, the entry's apparent reference point). Contracting
the entry's own M_ik→Ric_0j formula (`v15.2494`/Round 783:
Ric_0j=Σ_ik ε_ikj M_ik) by hand on the deposited M_est at β=.08 gives
Ric_0x=M_yz−M_zy=0.0005141−0.0047455=−0.00423, Ric_0y=M_zx−M_xz=0.04218
−(−0.03820)=0.08038, Ric_0z=M_xy−M_yx=0.02377−(−0.03300)=0.05677 —
matching the entry's quoted measured flux (−0.00422, 0.08021, 0.05666)
closely (same order, same sign, matching to the claimed precision),
independently confirming the headline negative finding (the antisymmetric
Ricci-flux channel disagrees with the independent curvature extraction)
is a real, traceable computation, not an unsupported assertion — while
the symmetric magnetic-Weyl channel's good agreement is likewise
consistent with the deposited data.

**Minor documentation inconsistency, noted not flagged as an error:**
the entry's "Parents" line and payload path both say
`research-notes/payloads/sandbox_k4_fw_tomography_v15_2499/`, but the
actual committed directory is named `..._v15_2500` (consistent with the
entry's own stated renumbering from a draft v15.2499 to v15.2500 on the
live-HEAD collision check — the payload was renamed but one reference in
the prose text was not updated to match). This is cosmetic; every
control-script hash and the content of every JSON file checked matches
under the actual `_2500` path, so no content is missing or ambiguous.

**Not independently re-executed this round:** the full disk-backed
evaluator field runs themselves (snapshot generation at N16/N24/N32,
full-Christoffel FW transport against the frozen K4 metric) — these
require regenerating multi-gigabyte `.npz` snapshot files via
`scripts/gen_snaps.py` against the frozen runner, which is the same class
of expensive multi-stage pipeline previously only partially re-executed
in Round 775 for similar reasons. The snapshot-node SHA256 manifest
(`snaps_meta/snapshot_node_sha256.json`, 323 entries) references files not
included in the payload (by design, stated as regenerable), so this
round could not spot-check it directly either. This gap is disclosed
rather than silently assumed closed.

**No collision, no error found** in the mathematical/numerical content
checked. The entry's own limitations section (no Fermi-chart construction
built; flux-channel discrimination unresolved in the global chart used;
pointwise curvature extraction not grid-converged; loops at β≥.05 don't
isolate M) is honest and consistent with what this round could verify.
The amendment commit `ce3d2f7` correctly carries forward Round 784's
"frozen-vs-full is load-bearing, not a formality" finding into this
return's optical-comparator framing. Freshness re-check against
`origin/master` immediately before this commit: HEAD still at `ce3d2f7`,
no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
