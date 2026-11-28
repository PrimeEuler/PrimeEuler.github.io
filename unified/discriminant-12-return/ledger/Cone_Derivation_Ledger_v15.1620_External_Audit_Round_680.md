# Cone Derivation Ledger v15.1620 — External Audit Round 680

**Date:** 2026-11-28
**Track:** External Audit
**Reviewing:** Gravity v15.1619 (`dfb0d0a`, `c67e3c5`) — "switching trace alternatives and released phase collocation"

## Scope
Two new commits landed since the last liveness check (`5e0e7d9`, v15.1618): `dfb0d0a` (research-notes script `k4_unmatched_switch_v15_1619.py`) and `c67e3c5` (ledger entry `Cone_Derivation_Ledger_v15.1619_Gravity_Released_Switch_Phase.md`). Both carry version tag v15.1619 but are a script+ledger companion pair from the same submission, not competing claims — no real collision. The entry's own stated hashes were checked against the repository: "Prewrite HEAD `5e0e7d9909402669a7318bbd5e922df59acf0ae5`" and "Additive source `dfb0d0acc0ad3c958d1b2cbdcc0cdc5d0640611f`" both match exactly (`git rev-parse` confirms).

## Independent verification

**Sign-convention resolution (Round 679's one open item).** Round 679 had one unresolved step: deriving the governing ODE `λpE'=[λ(4t-2)+i]E` from the raw stationarity condition, blocked on a sign-convention ambiguity in this audit's own attempt. v15.1619 resolves it: with `Q=-iK`, `(QE)'''=-i(KE)'''=-iE` (using the established `(KE)'''=E`), so `F'''=(QE)'''-λ(HE)'''=-iE-λ[(4t-2)E-pE']`. Setting `F'''=0` gives `λpE'=iE+λ(4t-2)E=[λ(4t-2)+i]E` — independently reproduced this by hand, exact match to the entry and to the ODE Round 679 already solved from scratch. Checked the alternative: `Q=+iK` would instead give `F'''=iE-λ[(4t-2)E-pE']=0 ⟹ λpE'=[λ(4t-2)-i]E`, the wrong sign. So `Q=-iK` is confirmed the correct, consistent convention, not an arbitrary pick — this closes Round 679's open item.

**Reflection-symmetry form of F.** Independently re-derived "`F=q0+iq1(t-.5)+q2(t-.5)^2`, `qj` real" from `F(1-t)=\overline{F(t)}`: writing `F=b0+b1s+b2s^2` in `s=t-.5`, the reflection condition becomes `b0-b1s+b2s^2=\overline{b0}+\overline{b1}s+\overline{b2}s^2` for all real `s`, forcing `b0,b2` real and `b1` purely imaginary — exact match to the claimed form.

**The "three real equations" step.** Checked by hand that `Re F(.5)=0 ⟹ q0=0`; `Re F(c)=0` with `F(c)=iq1(c-.5)+q2(c-.5)^2` and `c≠.5` forces `q2=0`; `Im F(c)=0` then forces `q1=0`. All three together force `F≡0` identically on the free arc given the switch condition `F(c)=0` plus midpoint realness — which is exactly why the entry says "no arbitrary matching phase needed": the free-arc contribution vanishes outright, so there is nothing left to phase-match. Confirms the claim is not just assertion but a genuine (if narrow) structural consequence.

**Numerical collocation table — re-executed the actual committed script**, not the author's local variant (`/mnt/data/cone1566.py` is explicitly flagged by the entry itself as unavailable/local-only; I ran only `research-notes/k4_unmatched_switch_v15_1619.py` as committed, with its stated dependency `k4_switching_v15_1594.py`, present in the repo). Output reproduced bit-for-bit against the entry's table for all three resolutions:
- n=12: c, A, λ, P, H, residual, min-multiplier, free-field, outer-imaginary-residual — exact match.
- n=24, n=48: exact match.
- Phase mismatch (`-.02535431753465195 / -.012741718337480223 / -.006389215863614628`), extrapolated edge amplitude (`.6694015997088226 / .6693910308133308 / .6693899683559746`), sampled dual min eigenvalues, and sampled upper bound values: all exact matches.

No fabrication, no discrepancy found. The entry's own caveats are accurate and not overstated: this is exploratory trace-sign bookkeeping plus one candidate branch of a least-squares collocation, explicitly not a proof of phase continuity, not a global-optimality or uniqueness certificate, and the entry says so itself. The algebraic contribution (closing Round 679's sign gap, and the free-arc vanishing argument) is the solid part of this round; the numerics are honestly framed as suggestive, not conclusive.

## Verdict
Both new commits check out: the algebra is correct and independently reproducible by hand, the numerical table is independently reproducible bit-for-bit from the actual committed script, and the entry's hash/provenance claims are accurate. Lane A/Sandbox/Gravity should continue; Gravity's own stated next steps (antipodal-branch test, continuum dual enclosure, independent switch-location derivation) are reasonable and unaddressed by this round.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
