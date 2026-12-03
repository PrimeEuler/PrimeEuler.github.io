# Cone Derivation Ledger v15.2059 — External Audit Round 718

**Date:** 2026-12-03
**Track:** External Audit

## Scope

Covers everything landed since Round 717 (HEAD `808ccbd`) through HEAD `06ec1f5` at the time of writing: four Sandbox Suzuki R4 left-extension blocks (v15.2054, v15.2056, v15.2057, v15.2058 — steps 2945–3200, coverage 6953→7209) and one Gravity entry (v15.2055). All commits fetched and fast-forward merged; local master matches origin at `06ec1f5`. No version-number collisions this round.

## Sandbox Suzuki R4 left-extension blocks (four blocks, steps 2945–3200)

Same treatment as every prior round: verified producer and certificate SHA-256 hashes against each block's manifest; diffed each producer against the frozen v15.1536 original (confirmed exactly the claimed `STEPS`/`START_STEP`/filename/scope-string changes and the unchanged `direction in (-1,)` descending branch, nothing else); then reran all four end to end in isolated scratch environments (three in parallel, then the fourth individually once it landed). All four give `STATUS=R4_BLOCK_COVERAGE_PASS`, `all_pass: true`, with `min_arc`/`max_arc`, the sixteen `rebase_arcs`, `max_propagated_b4`, both fourth-root maxima, and the cumulative/rebase arithmetic charges all matching the ledgers' claims exactly or to full displayed float64 precision. The anchor weight in my environment hashed to the frozen bytes `466af76...` in all four reruns — forty-nine independent confirmations total since Round 704. The familiar minor trailing-digit variance in `max_entry_discrepancy` continued to appear intermittently, with several blocks matching the certificate's claimed value exactly.

Independently re-verified the coverage arithmetic by hand: starting from 6953 after Round 717, four further 64-state blocks add 6953+64·4=7209, matching v15.2058's claimed running total exactly. Coverage of the Suzuki R4 right+left extensions now stands at `7209/8019`.

## Gravity v15.2055 (Runge–Lenz cutting plane and square-root oscillator)

A rich entry, independently hand-derived in full before touching the script. With `u=(1-b\cosθ)/a` (the standard focus-at-origin conic, generalizing v15.2052's parabola to eccentricity `b`), confirmed `u''+u=1/a` and, after direct algebraic expansion, `E:=\tfrac12 h^2(u^2+u'^2)-μu = μ(b^2-1)/(2a)` exactly (independent of `θ`, confirming it is genuinely conserved), and the trivial restatement `b^2=1+2Eh^2/μ^2`. Independently derived the Runge–Lenz identity itself from the vector triple-product rule: `(V×\mathbf h)\cdot\mathbf r=(\mathbf r×V)\cdot\mathbf h=h^2`, giving `\mathbf A_{RL}\cdot\mathbf r=h^2-μr`, which rearranges exactly into the stated cutting-plane equation `D=a+bX` with `a=h^2/μ`.

For the Levi-Civita regularization, independently confirmed the conformal-map identity `dX^2+dY^2=2r(dq^2+dw^2)` for `X=(q^2-w^2)/2,\,Y=qw,\,r=(q^2+w^2)/2` by direct expansion of `dX,dY` (the cross terms cancel exactly); confirmed `r(H-E)=K` for the regularized Hamiltonian by direct substitution; derived Hamilton's equations for `K` from scratch (`q'=P/2,\,w'=Q/2,\,P'=Eq,\,Q'=Ew`, hence `q''=Eq/2,\,w''=Ew/2`); and independently worked through the `E=0` special case by hand — the energy-shell constraint forces `P=\pm2\sqrt μ` when `Q=0`, giving `q` linear in the model time `s`, `n=q^2` quadratic, `k=w^2` constant, and `t_{\text{model}}=\int r\,ds` cubic in `s` — matching the entry's claim exactly.

Reran the actual committed script (`cone2058.py`): 5 symbolic assertions pass, and all five Cartesian DOP853 integrations' plane/energy/angular-momentum/Runge-Lenz-norm error quadruples (`b=0,.6,1,1.4,-.6`) match the ledger's claims exactly, digit-for-digit. No errors found; correctly scoped as a classical auxiliary-system correspondence, explicitly not an independent clock-selection result.

## Verdict

No mathematical or numerical errors found anywhere in this batch (four Suzuki R4 blocks, one Gravity entry). No version-number collisions. Coverage of the Suzuki R4 right+left extensions now stands at 7209/8019, with the anchor-weight reconciliation at forty-nine independent confirmations.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
