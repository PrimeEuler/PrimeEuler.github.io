# Cone Derivation Ledger v15.2517 — External Audit Round 786

**Scope:** independent verification of `v15.2516_Gravity_Accelerated_
Reference_FW_Jerk.md` (gates 2595–2598, commit `abf4d2f`) — the
covariant first-variation identity for an accelerated central worldline,
a flat-spacetime numerical control isolating the predicted jerk/flux
aliasing, and a direct re-analysis of the `v15.2500` Sandbox summary data
diagnosing the Round 785 flux-channel disagreement.

**Gate 2596's target construction, verified algebraically**: the script
builds `T`, column k = `cross(e_k, j)`. Using the standard identity
(e_k×j)_i=Σ_n ε_ikn j_n, this is exactly M_ik=ε_ikj j_j (the entry's
claimed pure-jerk apparent-curvature formula with M=0, i.e. flat space) —
confirming the code's numerical target is not an independent assumption
but a direct algebraic encoding of gate 2595's claimed identity.

**Independently re-executed the entry's full script** (flat accelerated-
chart integration plus the direct Sandbox-summary re-analysis) in an
isolated scratch file:
- All 16 "jerk"/"constant" error-and-symmetry figures across D=.04/.12,
  β=.08/.04/.02/.01 matched exactly, including the quoted D=.12 figures
  (`.0007625891724725039`, `.00019009719140660047`,
  `.00004749006391244732`, `.000011870378707232398`) and the symmetric-
  leakage figure at β=.01 (`2.055011987378243e-10`). The jerk-only error
  shrinks ∝β² while the symmetric-leakage figure shrinks even faster,
  confirming by direct re-computation that jerk aliases purely into the
  antisymmetric (flux) channel, not the symmetric (B) channel — the
  mechanism this entry proposes to explain Round 785's split result.
  Both Richardson-extrapolated errors matched exactly
  (`2.849694508215405e-09` at D=.12, `2.849633414410968e-09` at D=.04),
  and the constant-acceleration control's near-zero leakage matched
  exactly (`1.016512144460882e-12`).
- The direct re-analysis of the committed `v15.2500` summary data
  reproduced every quoted figure exactly: B relative error
  `0.02179799203408147`, flux error `0.10029090369901815`, the diagnostic
  jerk target `(-0.00117198, 0.03960705, 0.0307323)`, the background
  area-ratio correction ρ=`1.0194932153321452`, and both the scaled
  (`0.002322810703096651`) and unscaled (`0.00018124083985468525`) B
  errors under that correction.

**SHA256 discrepancy, reported honestly, not silently resolved — second
occurrence of this class.** The entry claims
`f0ebb36cdc214f1ed73af5cfa2c35ddbd9347c9173d4e2c5c9867f90e0dd4265`. The
script as committed in the ledger markdown (extracted programmatically,
confirmed byte-identical to a manual transcription) hashes to
`fb8315abb7a6a0b5c9fb22875743b222d74bf5938c3e8c275f16f1232f60cce9` — a
different hash, not a trailing-newline or CRLF artifact (both explicitly
checked and ruled out, as in Round 781's `v15.2486` case). As before,
this is not treated as a mathematical error: every numeric figure the
entry quotes reproduces exactly from the pasted code, so the algebra and
the pasted bytes agree with each other — only the claimed provenance hash
does not match the pasted bytes. Per the precedent Gravity itself set in
`v15.2490`'s honest provenance correction for the first occurrence, this
should be corrected the same way (restate the hash or re-paste from the
actually-hashed file) rather than left standing uncorrected.

**No collision, no error found** in the mathematical or numerical
content. The entry is well-scoped: it explicitly notes the result is "an
exact first-variation identity... not an exact finite-separation
formula," that "no number of additional separation directions alone
breaks" the jerk/flux degeneracy at this order, and that the background
area-ratio correction in gate 2597 is "not a full correction" and
explicitly "not promoted to corrected field result." Freshness re-check
against `origin/master` immediately before this commit: HEAD still at
`abf4d2f`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
