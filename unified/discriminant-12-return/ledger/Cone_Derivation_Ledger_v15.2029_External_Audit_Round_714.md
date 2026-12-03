# Cone Derivation Ledger v15.2029 — External Audit Round 714

**Date:** 2026-12-03
**Track:** External Audit

## Scope

Covers everything landed since Round 713 (HEAD `baeba2a`) through HEAD `23db636` at the time of writing: four Sandbox Suzuki R4 left-extension blocks (v15.2024, v15.2025, v15.2026, v15.2028 — steps 1729–1984, coverage 5737→5993) and one Gravity entry (v15.2027, confocal vertex carriers and radial-response hypothesis). All commits fetched and fast-forward merged; local master matches origin at `23db636`. No version-number collisions this round.

## Sandbox v15.2024, v15.2025, v15.2026, v15.2028 (four Suzuki R4 left-extension blocks, steps 1729–1984)

Same treatment as every prior round: verified producer and certificate SHA-256 hashes against each block's manifest; diffed each producer against the frozen v15.1536 original (confirmed exactly the claimed `STEPS`/`START_STEP`/filename/scope-string changes and the unchanged `direction in (-1,)` descending branch, nothing else); then reran all four end to end in isolated scratch environments, in parallel. All four give `STATUS=R4_BLOCK_COVERAGE_PASS`, `all_pass: true`, with `min_arc`/`max_arc`, the sixteen `rebase_arcs`, `max_propagated_b4`, both fourth-root maxima, and the cumulative/rebase arithmetic charges all matching the ledgers' claims exactly or to full displayed float64 precision. The anchor weight in my environment hashed to the frozen bytes `466af76...` in all four reruns — thirty independent confirmations total since Round 704. The same `max_entry_discrepancy` trailing-digit variance seen in Rounds 712–713 recurred in all four blocks this round (differing from the certificate's claimed value only in the last 1–2 significant digits, scale 1e-15), with `max_sweep_minus_direct_b4` matching exactly in three of the four — consistent with the already-resolved benign float64 environment noise, not a new issue.

Independently re-verified the coverage arithmetic by hand: starting from 5737 after Round 713's four blocks, four further 64-state blocks add 5737+64·4=5993, matching v15.2028's claimed running total exactly. Coverage of the Suzuki R4 right+left extensions now stands at `5993/8019`.

## Gravity v15.2027 (confocal vertex carriers and radial-response hypothesis)

Independently re-derived all seven symbolic identities by hand before touching the code: with `X=(n-k)/2`, `Y²=nk`, `D=(n+k)/2`, `P=nk/4`, confirmed `n²-2nX=Y²`, `k²+2kX=Y²`, `D²-X²=Y²`, `4P=Y²`, and `C²-1=X²/Y²` (the last following directly from `D²-X²=Y²` divided by `Y²`) all by direct algebraic substitution; confirmed `C²` is invariant under a common rescaling `(n,k)→(hn,hk)` since `D²` and `Y²` both scale as `h²`; and confirmed `D/ρ=cosh(χ)` for `n=ρe^χ, k=ρe^{-χ}` by direct substitution (`D=ρ(e^χ+e^{-χ})/2=ρ\cosh χ`). Independently derived the three log-derivative identities (`d\log D/dr=ρ'/ρ+\tanh(χ)χ'`, `d\log P/dr=2ρ'/ρ`, `d\log C/dr=\tanh(χ)χ'`) from `D=ρ\cosh χ`, `P=ρ²/4`, `C=\cosh χ`, then hand-evaluated all four illustrative profiles at `r=2` (common, fixed-product, mixed, balanced) and got `(.5,1,0)`, `(.3,0,.3)`, `(.8,1,.3)`, `(.5,1,0)` exactly matching the entry's claims in every case (e.g. mixed: `ρ'/ρ=1/r=.5`, `\tanh(\ln 2)=.6`, `χ'=1/r=.5`, giving `.5+.6·.5=.8`). Also independently confirmed the relative-rapidity identity `\cosh(χ_2-χ_1)=(D_1D_2-X_1X_2)/(ρ_1ρ_2)` via the hyperbolic-cosine subtraction formula applied to `D_i=ρ_i\cosh χ_i`, `X_i=ρ_i\sinh χ_i`. Reran the actual committed 17-line script: output matches every claimed numeric value and expression exactly, including the three sympy-simplified derivative expressions printed for each profile. No errors found. The entry is honestly scoped throughout as an algebraic/kinematic exploration with an explicitly unselected conditional hypothesis (`\sqrt{AB}\propto C`) and an explicitly flagged boost-invariance obstruction — no Cone-derived metric, G, or physical prediction is claimed.

## Verdict

No errors found in this batch (four Suzuki R4 left-extension blocks, one Gravity entry). No version-number collisions. Coverage of the Suzuki R4 right+left extensions now stands at 5993/8019, with the anchor-weight reconciliation at thirty independent confirmations. The recurring minor `max_entry_discrepancy` trailing-digit variance continues to appear intermittently and does not affect any PASS verdict.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
