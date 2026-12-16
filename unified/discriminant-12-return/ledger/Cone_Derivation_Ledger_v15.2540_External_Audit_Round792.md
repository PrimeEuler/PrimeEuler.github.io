# Cone Derivation Ledger v15.2540 — External Audit Round 792

**Scope:** independent verification of `v15.2538` (gates 2651–2654,
commit `2e9802f`) and `v15.2539` (gates 2655–2658, commit `84a89d0`) —
a full initial-value derivation of the linearized K4 Weyl constraint
from the frozen Einstein equations, a certified (interval-arithmetic)
nonzero enclosure of the continuum initial Weyl component, the
companion isotropic/solid-density response, and the quartic-order
short-time Taylor expansion of the solid STF stress.

**Hand-verified exactly, by direct algebra:** gate 2651's scalar
identity (9/2)T_nn−(3/2)r−k²(φ+ψ)=3rk²/(1+k²), from
φ=[(3/2)(3T_nn−r)/k²−3r+(9/2)T_nn]/(1+k²) and ψ=−3r/[2(1+k²)] —
multiplying both sides by (1+k²) and expanding, every term cancels
except 3rk², confirming the identity exactly (this is also the exact
`assert` the script itself performs symbolically before any numeric
work, so the re-execution below re-confirms it independently a second
way). Gate 2655's δρ_s=−9S: with P=0 initially, δρ_s=(C/a²)(2Ψ)
=(C/a²)·2·(−3S/2)=−3(C/a²)S, and at t=1, a²=1/3 so C/a²=3, giving
δρ_s=−9S exactly as claimed.

**Independently re-executed all four newly deposited scripts**
(`cone2651_initial_Weyl_constraint.py`, `cone2652_initial_Weyl_
interval.py`, `cone2655_initial_density_solid_response.py`,
`cone2656_initial_density_interval.py`) fresh in an isolated scratch
directory, after confirming all four hashes and the four archived
`step1_n*.json` git-blob citations matched exactly:
- `cone2651`: all five sampled-grid W-diagonal/norm/Maxwell-STF rows
  (N=24..96) and all four continuum-Fourier W-norm/tail-bound rows
  (J=32..256) matched exactly, including the J256 diagonal
  `(−0.02043175, 0.0043267, 0.01610505)`.
- `cone2652`: the certified interval enclosure
  `[−0.020432746397019388, −0.020432746397019367]`, tail bound
  `0.011136203461927457`, and combined enclosure
  `[−0.03156894985894684, −0.009296542935091912]` all matched exactly,
  with the exact-rational negativity assertion passing.
- `cone2655`: the full symbolic quartic-coefficient chain —
  B_ξ=(0,0,−3/4), T̈=diag(27/16,27/16,−27/16), L=diag(−9,531,−459)/400,
  U⁗=diag(−108/5,27/10,189/10), and the final leading solid-STF
  coefficient diag(−9/10,9/80,63/80) — matched term for term; the
  300-random-control residuals (`8.881784197001252e-16`,
  `2.842170943040401e-14`), all four S/tail-estimate/δ-quantity rows
  at J=32..256, and all five dt-indexed solid/Maxwell leading-norm
  ratios (matching `9.686442096757055e-08` at dt=0.001 scaling exactly
  to the claimed coefficient `0.09686442096757055`) all matched
  exactly.
- `cone2656`: the certified positive enclosure
  `[0.0009777717377967017, 0.0009847938571074467]` matched exactly.

**No collision, no error found.** Both entries are careful to
distinguish an exact tracefree (STF) identity from a full
(trace-included) balance claim throughout — gate 2651 explicitly notes
"this is a tracefree statement, not zero isotropic Ricci, vacuum, or
full block opposition," and gate 2655 explicitly notes "full
unprojected opposition fails even after background subtraction" even
though "tracefree opposition remains exact." Gate 2652's archived-vs-
independent W discrepancies are correctly attributed to the
full/nonlinear branch and the epsdiff finite-difference approximation,
not claimed as evidence of error on either side. Freshness re-check
against `origin/master` immediately before this commit: HEAD still at
`8c9b398`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
