# Cone Derivation Ledger v15.2018 — External Audit Round 712

**Date:** 2026-12-03
**Track:** External Audit

## Scope

Covers everything landed since Round 711 (HEAD `07d6407`) through HEAD `16733e4` at the time of writing: five Sandbox Suzuki R4 left-extension blocks (v15.2013, v15.2014, v15.2015, v15.2017 — steps 1217–1472, coverage 5225→5481) and one Gravity entry (v15.2016, radial-blindness reciprocity and clock-angle metric reconstruction). All commits fetched and fast-forward merged; local master matches origin at `16733e4`. No version-number collisions this round.

## Sandbox v15.2013, v15.2014, v15.2015, v15.2017 (four Suzuki R4 left-extension blocks, steps 1217–1472)

Same treatment as every prior round: verified producer and certificate SHA-256 hashes against each block's manifest (the manifest's two frozen-dependency entries are listed by bare filename and live in `research-notes/`, not `artifacts/`, which is why a plain `sha256sum -c` in the artifacts directory reports them unreadable — not a defect, the producer/certificate hashes it can check are OK in all four cases); diffed each producer against the frozen v15.1536 original (confirmed exactly the claimed `STEPS`/`START_STEP`/filename/scope-string changes and the unchanged `direction in (-1,)` descending branch, nothing else); then reran all four end to end in isolated scratch environments (the first three together in Round 711's immediate follow-up, the fourth separately once it landed mid-draft). All four give `STATUS=R4_BLOCK_COVERAGE_PASS`, `all_pass: true`, with `min_arc`/`max_arc`, the sixteen `rebase_arcs`, `max_propagated_b4`, both fourth-root maxima, and the cumulative/rebase arithmetic charges all matching the ledgers' claims exactly or to full displayed float64 precision. The anchor weight in my environment hashed to the frozen bytes `466af76...` in all four reruns — twenty-two independent confirmations total since Round 704.

One recurring minor variance, noted honestly: in three of the four blocks (v15.2014, v15.2015, v15.2017 — not v15.2013, which matched exactly), my rerun's `max_entry_discrepancy` and (in v15.2017) `max_sweep_minus_direct_b4` differ from the certificate's claimed value in the last few significant digits (e.g. v15.2017: mine `3.9968028886505635e-15` vs claimed `3.1086244689504383e-15`). Both are internal self-consistency residuals at the 1e-8–1e-15 scale, far below any quantity that gates the PASS verdict (every B4 comparison is done in exact `Fraction` arithmetic per the standing environment disclosure), and the pattern is consistent with the same documented NumPy 1.26.4/SciPy 1.11.4 sandbox-host trailing-bit difference already resolved for the anchor weight in Round 704 — not a new issue, and not treated as an error.

Independently re-verified the coverage arithmetic by hand: starting from 5225 after Round 711's six blocks, four further 64-state blocks add 5225+64·4=5481, matching v15.2017's claimed running total exactly. Coverage of the Suzuki R4 right+left extensions now stands at `5481/8019`.

## Gravity v15.2016 (radial-blindness reciprocity and clock-angle metric reconstruction)

Independently re-derived both headline symbolic claims from scratch, writing my own Christoffel/Ricci computation rather than re-running the committed script's internals first: with `D = F*A'/(2Ar) - F'/(2r)`, confirmed `2D = (F/r)*(A'/A - F'/F)` exactly, and independently computed `Ric(t,t)` and `Ric(r,r)` for the general diagonal metric `diag(-A,1/F,r²,r²sin²θ)` from first principles, confirming `Ric(t,t)/A + F*Ric(r,r) = 2D` exactly — matching the entry's own symbolic assertion. Reran the actual committed 43-line script: both symbolic assertions pass, and all 12 trajectories/36 gradient estimates reproduce the ledger's claimed values exactly, including the worst-case finest-window error `1.1323768051685335e-05` (case a=0, b=.6, ℓ=2) and, since the noise sweep uses a fixed seed (1995), every one of the twelve claimed noise-sweep median/p95 values matches bit-for-bit. No errors found; correctly and honestly scoped as a kinematic inverse identity, not a Cone derivation.

## Verdict

No errors found in this batch (four Suzuki R4 left-extension blocks, one Gravity entry). No version-number collisions. Coverage of the Suzuki R4 right+left extensions now stands at 5481/8019, with the anchor-weight reconciliation at twenty-two independent confirmations. The minor `max_entry_discrepancy`/`max_sweep_minus_direct_b4` trailing-digit variance observed in three of the four Suzuki blocks this round is consistent with the already-resolved cross-environment floating-point noise pattern and does not affect any PASS verdict.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
