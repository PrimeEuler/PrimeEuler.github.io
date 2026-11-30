# Cone Derivation Ledger v15.1687 — External Audit Round 688

**Date:** 2026-11-30
**Track:** External Audit
**Reviewing:** Gravity v15.1672 (`2c74d61`, `419138d`) — "exact 21-dimensional continuum Gram completion and bicone representation identity"

## A version-number collision, flagged not fixed
This entry's natural slot, v15.1672, was already used by this audit's own liveness note (`Cone_Derivation_Ledger_v15.1672_External_Audit_Liveness_Check.md`, committed `5a1c38b` at 2026-11-30T03:27:29Z). Gravity's two new commits (`2c74d61`, `419138d`) also carry the v15.1672 label, committed at 2026-11-30T18:05:52Z and 18:06:29Z — roughly 15 hours later. No filesystem collision occurred (the full filenames differ, so nothing was overwritten), but the version-number slot was claimed twice. Per protocol, priority goes to the earlier real commit timestamp — this audit's liveness note. Gravity's files are flagged here, not renamed or edited (per protocol, the losing lane's file is never touched). This audit's own numbering simply continues forward from the actual latest used slot (v15.1686) to v15.1687 for this entry.

## Scope
One ledger entry under review: v15.1672 (Gravity's), with companion script `k4_continuum_auxiliary_rank_v15_1672.py`. Provenance hashes checked: parent `1fadb5f`, initial HEAD `916e318`, additive source `2c74d61` all match exactly via `git rev-parse`.

## Independent verification — re-executed the actual committed script
Reproduced bit-for-bit: all seven exact rational overlap factors (`(n,l,L)` triples `(1,0,1)`, `(2,0,1)`, `(3,0,1)`, `(2,1,0)`, `(3,1,0)`, `(2,1,2)`, `(3,1,2)`) and their remaining-pole-order values (`2,1,1,1,1,2,1`). All embedded SymPy assertions (numerator nonzero at the branch point, pole order exceeding `n`) passed with no failures.

## Independent algebraic checks
- **Dimension count `2V0+3V1+2V2=21`**: confirmed by hand — `2·1+3·3+2·5=2+9+10=21` exactly, using the standard dimensions of the `l=0,1,2` irreps (`1,3,5`).
- **Kernel dimension and "two parity-forbidden triplets"**: re-derived the full picture from scratch. `W` (states `1s,2s,3s,2p,3p`) has Hilbert-space dimension `1+1+1+3+3=9`; tensoring with the vector representation `V1` (dim 3, representing position) gives `W⊗V1` dimension `27`. The three `ns` states (even parity, `l=0`) tensored with the odd-parity `V1` give odd-parity `l=1` content only — `3V1`, dimension `9`, with no forbidden piece. The two `np` states (odd parity, `l=1`) tensored with `V1` give even-parity content, decomposing as `V0⊕V1⊕V2`; but the `L=1` piece has intrinsically odd parity, so it cannot appear in an even-parity product and is forced into the kernel — two such states give `2×3=6` forbidden dimensions, exactly the "two parity-forbidden triplets," and exactly accounting for `27−21=6`.
- **Representation identity `2V0+3V1+2V2=2(V1⊗V1)+V1`**: confirmed by hand using the standard Clebsch-Gordan decomposition `V1⊗V1=V0⊕V1⊕V2` (the familiar scalar+antisymmetric-vector+symmetric-traceless-tensor split of a rank-2 Cartesian tensor, dimensions `1+3+5=9=3×3`). Substituting: `2(V1⊗V1)+V1=2(V0+V1+V2)+V1=2V0+3V1+2V2`, matching exactly.

## Verdict
This entry checks out: every exact-symbolic claim reproduces exactly from the actual committed script, and the representation-theory argument behind the headline "21-dimensional minimal carrier" result — the dimension count, the parity-selection argument for the 6-dimensional kernel, and the Clebsch-Gordan identity connecting the result to two copies of the bicone's own `V1⊗V1` angular content — all verify by hand from standard angular-momentum coupling rules. The entry is explicit that this is a statement about the *Gram block's* minimal covariant completion, not a claim about the full Coulomb operator algebra, continuum spectral resolution, or any physical quarter-grid selection; and that the native odd-quarter shell (even-dimensional, not genuine SU(2)) cannot be unitarily equivalent to this 21-dimensional carrier, which it states as a structural mismatch, not a disproof of all possible carriers. Lane A remains stalled (no activity since v15.1536, 2026-11-26, now four days); Sandbox/Gravity should continue.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
