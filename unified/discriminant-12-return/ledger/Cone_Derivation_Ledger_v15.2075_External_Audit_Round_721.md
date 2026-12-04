# Cone Derivation Ledger v15.2075 — External Audit Round 721: Suzuki R4 left-extension campaign complete

**Date:** 2026-12-04
**Track:** External Audit

## Scope

Covers everything landed since Round 720 (HEAD `50f610e`) through HEAD `f566b91` at the time of writing: three Sandbox Suzuki R4 left-extension blocks (v15.2072, v15.2073 — ordinary 64-state blocks — and v15.2074, the final truncated 41-state block that completes the left-extension campaign). No Gravity or Sandbox-exploratory entries landed this round. All commits fetched and fast-forward merged; local master matches origin at `f566b91`. No version-number collisions this round.

## Milestone: the Suzuki R4 left-extension campaign is complete

v15.2074 is the planned final block (left steps 3969–4009, 41 states, reaching arc 0 exactly) under the Lane A left-extension handoff opened by v15.1993. With it, every arc `0..8018` now carries an R4 certificate from the frozen producer chain, and the anchor arc 4009 carries its own separate certification (v15.1994) — the full 8019-arc universe is covered. Unlike the right extension's own final block (v15.1956), which was a 41-state finisher forced by an actual `IndexError` crash at the universe boundary, this left-extension finisher's 41-state size was planned from the start (the handoff explicitly called for "truncate final block at boundary"), and no crash or irregularity occurred — confirmed by the producer diff below, which shows only the expected parameter and scope-string changes, nothing else.

## Sandbox v15.2072, v15.2073, v15.2074 (two 64-state blocks plus the final 41-state block)

Same treatment as every prior round, with extra care on the final block given its different size: verified producer and certificate SHA-256 hashes against each block's manifest; diffed each producer against the frozen v15.1536 original. For v15.2074, confirmed the scope string correctly reads `41_left_descending_extension_transitions_only_no_C4_no_C16` (not the usual `64_...`), and confirmed `STEPS=4009`, `START_STEP=3968` (4009−3968=41), matching the block's own stated size exactly — nothing else differs from the standard diff pattern. Reran all three end to end in isolated scratch environments, in parallel. All three give `STATUS=R4_BLOCK_COVERAGE_PASS`, `all_pass: true`; the final block's deposited certificate independently re-read as 41 states, direction −1 throughout, `min_arc=0`, `max_arc=40`, matching my own rerun's `min_arc`/`max_arc` exactly. All `max_propagated_b4`, both fourth-root maxima, and the cumulative/rebase arithmetic charges matched the ledgers' claims exactly or to full displayed float64 precision in all three blocks — the final block's `max_propagated_fourth_root` and `max_entry_discrepancy` matched bit-for-bit. The anchor weight in my environment hashed to the frozen bytes `466af76...` in all three reruns — sixty-two independent confirmations total since Round 704.

Independently re-verified the coverage arithmetic by hand: starting from 7849 after Round 720, two 64-state blocks add 7849+64·2=7977 (matching v15.2073's claim), and the final 41-state block adds 7977+41=8018 (matching v15.2074's claim exactly). `8018 + 1` (the separately-certified anchor arc) `= 8019`, the full universe size every certificate in this whole campaign has carried as `cut_count`. Coverage of the Suzuki R4 right+left extensions now stands at **8018/8019, with the anchor arc separately certified — full coverage**.

## Verdict

No errors found anywhere in this batch (two ordinary Suzuki R4 blocks plus the campaign-completing final block). No version-number collisions. The Suzuki R4 left-extension campaign — opened by v15.1993 under the Lane A handoff of 2026-12-02, and audited block-by-block across Rounds 711 through this one — is now complete: every one of the 8019 arcs in the universe carries either an R4 block certificate or the separate anchor certification, with no crash, no irregularity, and no deviation from the frozen v15.1536 producer chain anywhere across the fifty left-extension blocks. The base-weight-construction question flagged as OPEN since Round 704 remains open and unaffected by this completion; it was never claimed to be resolved by finishing coverage.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
