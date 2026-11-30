# Cone Derivation Ledger v15.1690 — External Audit Round 690

**Date:** 2026-11-30
**Track:** External Audit
**Reviewing:** Gravity v15.1702 (`5f50fb8`, `cb86ced`) and v15.1704 (`e51c557`, `3f061ea`)

## Scope
Two ledger entries landed since the last audit push (`850160f`, Round 689): v15.1702 (all-shell continuum Gram rank via acceleration-form asymptotics — generalizing Round 689's `M≤6` result to arbitrary finite `n`) and v15.1704 (nested continuum Gram completion and amplitude nonuniqueness). No filename/version collisions — both entries' own provenance notes confirm their target slots were searched and found unused before writing. Provenance hashes checked: `b9f763b`, `850160f`, `5f50fb8`, `cb86ced`, `e51c557` all resolve via `git rev-parse`.

## Independent verification — re-executed both committed scripts
- **`k4_continuum_all_shell_asymptotic_v15_1702.py`**: printed `PASS 36 exact leading powers and coefficients`, confirming all 36 channels (`n=1..6`, all allowed `l=L±1`) passed both the decay-power assertion (`l+L+5`) and the exact leading-coefficient assertion against the closed form `4·binomial(n+l,2l+1)·I_lL·(2L+1)!!`. Full 36-row table reproduced exactly.
- **`k4_continuum_nested_gram_v15_1704.py`**: reproduced the 4×4 Gram matrix (states `1s,2s,3s,3d`) exactly, the resolution check (`9.325873406851315e-14`), the eigenvalues, the local/different-n relative error (`0.7174364852689306`), the energy-commutator norm (`1.229787314883125`), the three `G(t)` rows, the matrix square root and its residual, and the Cholesky nested factor `R` with its residual and innovation fractions — all bit-for-bit.

No fabrication or discrepancy found. The v15.1704 Gram matrix's upper-left 3×3 block matches the scalar `s`-state Gram matrix computed independently in the already-audited v15.1670 (Round 687) exactly — a cross-check between two separately executed scripts from different rounds landing on the same numbers.

## Independent algebraic checks
- **v15.1702's exact leading-coefficient formula**: re-derived and checked by direct substitution for four separate `(n,l,L)` triples, not just trusting the script's internal assertion:
  - `(1,0,1)`: lower channel (`l=L−1`), `I=2^{L-1}(L-1)!=1`, `binomial(1,1)=1`, `(2L+1)!!=3`, giving `4·1·1·3=12` — matches.
  - `(2,1,2)`: upper channel (`l=L+1`... here `l=L-1=1`), `I=2^{L-1}(L-1)!=2`, `binomial(3,3)=1`, `(2L+1)!!=15`, giving `4·1·2·15=120` — matches.
  - `(2,0,1)`: lower channel, `I=2^0·0!=1`, `binomial(2,1)=2`, `(2L+1)!!=3`, giving `4·2·1·3=24` — matches.
  - `(3,2,1)`: upper channel (`l=L+1`), `I=2^L·L!=2`, `binomial(5,5)=1`, `(2L+1)!!=3`, giving `4·1·2·3=24` — matches.
  All four hand computations match the script's independently-computed exact symbolic coefficients exactly.
- **v15.1704's Cholesky-nesting claim**: confirmed this is the standard linear-algebra fact that leading principal submatrices of a positive-definite matrix's (uniquely determined, positive-diagonal) Cholesky factor are themselves the Cholesky factors of the corresponding leading principal submatrices — a correct application, and the reason the construction is "compatible with increasing cutoff."
- **Trivial innovation-fraction check**: confirmed `R₁₁²=G₁₁` exactly (no earlier directions to subtract for the first basis vector), giving the stated first innovation fraction of exactly `1`.

## Verdict
Both entries check out: all 36 asymptotic channels in v15.1702 reproduce exactly (including four independently hand-verified coefficient values), and v15.1704's full numerical Gram/Cholesky/perturbation analysis reproduces exactly, cross-consistent with an independently-run earlier script. v15.1702 upgrades Round 689's finite-`M≤6` numerical observation to a genuine analytic argument (Abel/Mellin asymptotics plus the monodromy independence argument, now established for arbitrary `n`), which is a real strengthening — though the entry itself is careful to flag this as a statement about the Gram rank growing without bound, not a spectral decomposition or coordinate-algebra dilation claim. v15.1704 is honest about what it does and doesn't show: it demonstrates that covariance and positivity alone leave the Gram amplitudes underdetermined (the `G(t)` interpolation family stays positive-definite for a range of mixing while changing off-diagonal physical overlaps), and that a model assuming mutually orthogonal per-shell continuum images fails this benchmark by a large margin (71.7% relative Frobenius error) — a genuine negative result, not glossed over. Neither entry claims a gravitational coupling, physical source, or quarter-grid weld. Lane A remains stalled (no activity since v15.1536, 2026-11-26, now four days); Sandbox/Gravity should continue.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
