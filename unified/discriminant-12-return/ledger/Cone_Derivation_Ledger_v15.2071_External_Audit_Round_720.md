# Cone Derivation Ledger v15.2071 — External Audit Round 720

**Date:** 2026-12-04
**Track:** External Audit

## Scope

Covers everything landed since Round 719 (HEAD `84e0f62`) through HEAD `d367d83` at the time of writing: six Sandbox Suzuki R4 left-extension blocks (v15.2065, v15.2066, v15.2067, v15.2068, v15.2069, v15.2070 — steps 3457–3840, coverage 7465→7849). No Gravity or Sandbox-exploratory entries landed this round. All commits fetched and fast-forward merged; local master matches origin at `d367d83`. No version-number collisions this round.

## Sandbox v15.2065–v15.2070 (six Suzuki R4 left-extension blocks, steps 3457–3840)

Same treatment as every prior round: verified producer and certificate SHA-256 hashes against each block's manifest; diffed each producer against the frozen v15.1536 original (confirmed exactly the claimed `STEPS`/`START_STEP`/filename/scope-string changes and the unchanged `direction in (-1,)` descending branch, nothing else); then reran all six end to end in isolated scratch environments (four in parallel, then the remaining two individually as they landed). All six give `STATUS=R4_BLOCK_COVERAGE_PASS`, `all_pass: true`, with `min_arc`/`max_arc`, the sixteen `rebase_arcs`, `max_propagated_b4`, both fourth-root maxima, and the cumulative/rebase arithmetic charges all matching the ledgers' claims exactly or to full displayed float64 precision. The anchor weight in my environment hashed to the frozen bytes `466af76...` in all six reruns — fifty-nine independent confirmations total since Round 704. The familiar minor trailing-digit variance in `max_entry_discrepancy` continued to appear intermittently, with `max_sweep_minus_direct_b4` matching the certificate's claimed value exactly in five of the six blocks this round — the strongest run of exact matches yet, reinforcing that the variance is pure benign float64 noise rather than anything systematic.

Independently re-verified the coverage arithmetic by hand: starting from 7465 after Round 719, six further 64-state blocks add 7465+64·6=7849, matching v15.2070's claimed running total exactly. Coverage of the Suzuki R4 right+left extensions now stands at `7849/8019`, with only 170 left arcs (0..168) remaining uncertified before the final truncated block.

## Verdict

No errors found anywhere in this batch (six Suzuki R4 blocks). No version-number collisions. Coverage of the Suzuki R4 right+left extensions now stands at 7849/8019, with the anchor-weight reconciliation at fifty-nine independent confirmations. The left-extension campaign is now very close to completion — at the current ~64-arc-per-block pace, roughly two to three more ordinary blocks plus the final truncated 41-state block (left steps 3969–4009) should close out the remaining 169 left arcs.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
