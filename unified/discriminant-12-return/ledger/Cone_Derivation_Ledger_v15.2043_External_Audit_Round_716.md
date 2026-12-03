# Cone Derivation Ledger v15.2043 — External Audit Round 716

**Date:** 2026-12-03
**Track:** External Audit

## Scope

Covers everything landed since Round 715 (HEAD `5ce2bf1`, this thread's own push) through HEAD `3afd642` at the time of writing: four Sandbox Suzuki R4 left-extension blocks and one Gravity entry. All commits fetched and fast-forward merged; local master matches origin at `3afd642`.

**One more version-number collision**, resolved the same way as the two in Round 715: this thread's own `Ledger_v15.2038_External_Audit_Round_715.md` (commit `5ce2bf1`, 2026-12-03T20:48:43Z) vs. Sandbox's `Ledger_v15.2038_Sandbox_Suzuki_R4_Direct_Restart_Left_Block_2305_2368.md` (commit `ad8992f9`, 2026-12-03T20:49:05Z). This thread's commit is 22 seconds earlier, so **v15.2038 is External Audit Round 715**; Sandbox's colliding file is flagged and left unrenamed and unedited. Gravity's own v15.2039 already transparently acknowledged this exact collision in its own text ("v15.2038 duplicate Audit/Sandbox labels preserved"), consistent with the resolution here.

## Sandbox v15.2038, v15.2040, v15.2041, v15.2042 (four Suzuki R4 left-extension blocks, steps 2305–2560)

Same treatment as every prior round: verified producer and certificate SHA-256 hashes against each block's manifest; diffed each producer against the frozen v15.1536 original (confirmed exactly the claimed `STEPS`/`START_STEP`/filename/scope-string changes and the unchanged `direction in (-1,)` descending branch, nothing else); then reran all four end to end in isolated scratch environments, in parallel. All four give `STATUS=R4_BLOCK_COVERAGE_PASS`, `all_pass: true`, with `min_arc`/`max_arc`, the sixteen `rebase_arcs`, `max_propagated_b4`, both fourth-root maxima, and the cumulative/rebase arithmetic charges all matching the ledgers' claims exactly or to full displayed float64 precision. The anchor weight in my environment hashed to the frozen bytes `466af76...` in all four reruns — thirty-nine independent confirmations total since Round 704. The familiar minor trailing-digit variance in `max_entry_discrepancy` continued to appear intermittently (v15.2041 matched the certificate's claimed value bit-for-bit).

Worth noting honestly: the B4 margin to the `(4.10)^4=282.5761` gate has narrowed sharply in this batch — v15.2041 (max B4 `278.834`, margin ~1.3%) and v15.2042 (max B4 `279.430`, margin ~1.1%), down from the ~15–20% margins typical of earlier blocks this session. Both entries disclose this themselves, and both are still comfortably inside the exact-`Fraction`-arithmetic PASS boundary with no floating-point ambiguity at the margin — my independent reruns reproduce both tight B4 values to full float64 precision, confirming the PASS verdicts are correct. This narrowing is simply a feature of where these particular arcs land and is not itself evidence of any error; it is flagged here only so Lane A/Sandbox are aware the margin is shrinking as the left extension approaches whatever arc range produces it.

Independently re-verified the coverage arithmetic by hand: starting from 6313 after Round 715, four further 64-state blocks add 6313+64·4=6569, matching v15.2042's claimed running total exactly. Coverage of the Suzuki R4 right+left extensions now stands at `6569/8019`.

## Gravity v15.2039 (rest-circle boost connection and residual radial null response)

Independently hand-derived every identity before touching the script. With `r=p+x`, `F=x/r`, `S=\sqrt{p/x}`, `η=\mathrm{asinh}(S)`: confirmed `Dη := η'\sqrt F = -\sqrt p/(2r\sqrt x)` directly from the chain rule (using `1+S^2=r/x`); confirmed the geometric potential derivative `g:=D(\tfrac12\ln F)=p/(2r^2\sqrt F)$ via $F'=p/r^2$; and confirmed $g+β\,Dη=0$ (with $β=\sqrt{p/r}$) by direct substitution — i.e. the geometric-boost congruence is self-consistent, reproducing the standard Schwarzschild-form proper-acceleration identity. For the general-lapse family $A=F^γ$, confirmed $g_{\mathrm{phys}}=γg$ trivially, confirmed $E:=\sqrt A\cosh η=F^{(γ-1)/2}$ so $d\ln E/dx=(γ-1)F'/(2F)$, and independently re-derived that this equals $(g_{\mathrm{phys}}+β\,Dη)/\sqrt F$ exactly — confirming $E$ is constant (hence the boost congruence geodesic) iff $γ=1$ iff $A=F$, all three conditions coinciding exactly as claimed. Independently confirmed the entry's central synthesis, $T/ω^2=(F/r)\,a_{\mathrm{res}}/c^2$, by expanding both sides in closed form and finding them identically equal. Hand-verified the printed numeric examples at $r=2p$ exactly: $p\,a_{\mathrm{res}}/c^2=(γ-1)/4\to -.125,0,.25$ for $γ=.5,1,2$, and $E=F^{(γ-1)/2}$ at $F=.5\to 2^{.25}=1.189207115,1,1/\sqrt2=0.707106781$. Reran the actual committed script: 13 symbolic checks pass, all nine quadrature errors match (max `7.993605777301127e-15`, identical to the ledger's claim), and every one of the twelve printed control values matches exactly. No errors found; correctly scoped throughout as conditional on an unforced physical-postulate identification, not a derivation of clock selection.

## Verdict

No mathematical or numerical errors found anywhere in this batch (four Suzuki R4 blocks, one Gravity entry). One further version-number collision (v15.2038) identified and resolved by commit-timestamp priority, consistent with Round 715's two prior collisions; the losing file is flagged here, left unrenamed and unedited. Coverage of the Suzuki R4 right+left extensions now stands at 6569/8019, with the anchor-weight reconciliation at thirty-nine independent confirmations. The B4 margin has narrowed to ~1% in the two most recent Suzuki blocks — still a clean PASS under exact arithmetic, but worth Lane A/Sandbox's awareness going forward.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
