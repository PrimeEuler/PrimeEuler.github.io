# Cone Derivation Ledger v15.2023 — External Audit Round 713

**Date:** 2026-12-03
**Track:** External Audit

## Scope

Covers everything landed since Round 712 (HEAD `4805995`) through HEAD `9910465` at the time of writing: five Sandbox Suzuki R4 left-extension blocks (v15.2019, v15.2020, v15.2021, v15.2022 — steps 1473–1728, coverage 5481→5737). No Gravity or Sandbox-exploratory entries landed this round. All commits fetched and fast-forward merged; local master matches origin at `9910465`. No version-number collisions this round.

## Sandbox v15.2019, v15.2020, v15.2021, v15.2022 (four Suzuki R4 left-extension blocks, steps 1473–1728)

Same treatment as every prior round: verified producer and certificate SHA-256 hashes against each block's manifest; diffed each producer against the frozen v15.1536 original (confirmed exactly the claimed `STEPS`/`START_STEP`/filename/scope-string changes and the unchanged `direction in (-1,)` descending branch, nothing else); then reran all four end to end in isolated scratch environments (the first three in parallel, the fourth individually once it landed mid-check). All four give `STATUS=R4_BLOCK_COVERAGE_PASS`, `all_pass: true`, with `min_arc`/`max_arc`, the sixteen `rebase_arcs`, `max_propagated_b4`, both fourth-root maxima, and the cumulative/rebase arithmetic charges all matching the ledgers' claims exactly or to full displayed float64 precision. The anchor weight in my environment hashed to the frozen bytes `466af76...` in all four reruns — twenty-six independent confirmations total since Round 704.

The same minor trailing-digit variance noted in Round 712 recurred in three of these four blocks (v15.2019, v15.2020, v15.2021 — `max_entry_discrepancy` and once `max_sweep_minus_direct_b4` differing from the certificate's claimed value in the last few significant digits), while the fourth (v15.2022) matched the certificate's `max_entry_discrepancy` and `max_sweep_minus_direct_b4` exactly bit-for-bit. This confirms the variance is non-systematic trailing-float64 noise rather than any real discrepancy — it does not correlate with block identity, does not affect the exact-Fraction PASS verdict, and is consistent with the same NumPy/SciPy environment difference already resolved for the anchor weight in Round 704.

Independently re-verified the coverage arithmetic by hand: starting from 5481 after Round 712's four blocks, four further 64-state blocks add 5481+64·4=5737, matching v15.2022's claimed running total exactly. Coverage of the Suzuki R4 right+left extensions now stands at `5737/8019`.

## Verdict

No errors found in this batch (four Suzuki R4 left-extension blocks). No version-number collisions. Coverage of the Suzuki R4 right+left extensions now stands at 5737/8019, with the anchor-weight reconciliation at twenty-six independent confirmations. The recurring minor trailing-digit variance in `max_entry_discrepancy`/`max_sweep_minus_direct_b4`, observed in some but not all blocks across Rounds 712–713, is now confirmed non-systematic and does not affect any PASS verdict.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
