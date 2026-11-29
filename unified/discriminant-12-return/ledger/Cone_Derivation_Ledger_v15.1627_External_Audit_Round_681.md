# Cone Derivation Ledger v15.1627 — External Audit Round 681

**Date:** 2026-11-29
**Track:** External Audit
**Reviewing:** Gravity v15.1622–v15.1626 (ten commits, `1a3ffc4` through `380fb81`)

## Scope and a collision note
Five ledger entries landed since the last audit push (`e62e70c`, Round 680): v15.1622 (clock-budget dependence), v15.1623 (critical midpoint collapse), v15.1624 (continuum dual enclosure + vacuum plane-wave comparator), v15.1625 (confocal parabola gradient), and v15.1626 (bicone tidal common/differential channels). While this audit round was being written, Gravity's `380fb81` (v15.1626) landed and took the v15.1626 slot before this entry was committed — a real filename/version collision candidate. Resolved per protocol: `380fb81` has a real commit timestamp; this audit's draft did not yet exist as a commit, so it has no claim to priority. This entry was renumbered from its original draft slot (v15.1626) to v15.1627, the next free slot at commit time, and folded the newly-landed v15.1626 review into this same round rather than issuing a separate one.

No other collisions: each of the five version numbers v15.1622–v15.1626 is used by exactly one ledger entry plus its own companion script(s), not competing claims. All stated provenance hashes (prewrite HEAD, parent, additive source) were checked with `git rev-parse`/`cat-file`: every one of `b397ed3`, `1a3ffc4`, `bdfdbf2`, `12b4884`, `f6e37bb`, `930549e`, `e19644c`, `57cf907`, `0c1932c`, `6e2516b` matches exactly.

## Independent verification — re-executed every committed script
All six committed scripts were re-run from the actual committed bytes (not the authors' flagged-unavailable local variants), with their stated dependencies present in the repo:

- **`k4_budget_sweep_v15_1622.py`**: reproduced the full 8-row accepted-candidate table (b=.001 through .0035) bit-for-bit, plus the negative-result residuals at direct .0015/.001 jumps (.1612/.1182) and the .0038 rejection (c→.499, residual .03329, min dual eigenvalue −2.08037e-5) exactly.
- **`k4_critical_budget_v15_1623.py`**: reproduced the three-arc continuation table, the saturated-branch N=64/128/256 minimum-multiplier table across all five budgets (.003710–.003800), and the four-resolution (n=12/24/48/96) critical-midpoint-collocation table — all bit-for-bit.
- **`k4_continuum_dual_v15_1624.py`**: reproduced the exact-rational certificate (residual, shift, dual, kernel error, upper bound, witness P/H, gap) for N=64/128/256 bit-for-bit. This is Fraction arithmetic, so the match is exact, not floating-point-coincidental.
- **`k4_equivalence_plane_wave_v15_1624.py`**: reproduced both translation-error/det/rotation rows exactly.
- **`k4_parabola_gradient_v15_1625.py`**: all embedded SymPy assertions (trace-free, symmetric, harmonic-completion, axis-gradient match) passed with no modification; numeric deficit/rotation/matrix-error rows for K=1 and K=.5 reproduced exactly.
- **`k4_bicone_tidal_channels_v15_1626.py`**: symbolic-PASS printed (the three embedded SymPy assertions held); the full fixed/equal/linear/angle eta-sweep table, the five imbalance (zeta) rows for both linear and angle modes, and both "weak"/restricted-budget rows all reproduced bit-for-bit, including the 27.6267% and 7.1288% gap figures.

No fabrication or discrepancy found anywhere in six scripts' worth of numerical output.

## Independent algebraic checks

- **v15.1622 invariant `|E|/θ'²=Aλ²/4`**: initially appeared off by a factor of 4 against my own first derivation (which gave `Aλ²/16` using `θ'=1/(λp)`, the straightforward derivative of `arg E`). Resolved by checking the entry's own explicit convention `θ=artanh(x)/λ` (stated later in the same entry): since `log(t/(1-t))=2·artanh(2t-1)`, this `θ` is *half* the phase angle of `E`, giving `θ'=1/(2λp)` and hence `Aλ²/4`. Confirmed numerically against all six accepted candidates and the stated `p(c)` list — exact match once the correct convention is used. Worth flagging for future rounds: this convention (`θ`= half of `arg E`) is easy to misread if `θ` is assumed to just be the exponential phase.
- **v15.1623 `F(.5)=0 ⟹ λ=-2∫r(.5-r)sin α/∫r²cos α`**: re-derived by hand from the entry's own stated `F(.5)` formula — correct algebraic consequence.
- **v15.1623 `A_lim=8/λ·∫[λr²cos α - r sin α]`**: re-derived from the entry's own `G(.5)` formula via `A_lim=-4G(.5)/λ` — matches exactly, and matches the formula actually used in the script's `A=` line.
- **v15.1623 equivalence-principle comparator**: confirmed `X=aT²/2+O(T⁴)` by Taylor-expanding the exact hyperbolic motion, and confirmed `x=tanh u ⟹ p=sech²(u)/4`, `θ=u/λ` by direct substitution using the standard identity `1-tanh²=sech²`.
- **v15.1624 Brinkmann pp-wave claims**: `R_uiuj=-½∂i∂jH`, vacuum ⟺ `tr A=0`, and the gauge-removal argument (`x=y+b` with `b''=Ab+f` cancels the forcing term in `y''`) all match standard sandwich-wave GR results; checked the cancellation algebraically by substitution.
- **v15.1624 kernel-interpolation error bound** (`K` error `≤h²/4`, `H` error `≤5h²/16`): checked internal arithmetic consistency (`h²/4+h²/16=5h²/16`, matching the code's `1/(4N²)+5λ/(16N²)` exactly) but did not re-derive the underlying piecewise-linear-interpolation error bound from scratch — the one item in this round not independently re-derived, analogous to Round 679's open item. Does not affect the already-verified exact rational certificate, which depends only on this bound's correctness, not its derivation.
- **v15.1625 gradient ratios**: confirmed by hand that vertex gradient `g=2/(T²K²)` gives ratio 4 between K=.5 and K=1, and acceleration `a=L/(T²K)` gives ratio 2 — both match exactly.
- **v15.1626 sum/difference and commutator identities**: re-derived `P=(2x²-1)T1+2xyT2`, `M=(2x²-1)T1-2xyT2` directly from `n±=(±x,y)`, `y=√(1-x²)`, confirming `(P+M)/2=(2x²-1)T1` and `(P-M)/2=2xyT2` exactly. Then computed `[P,M]=4abJ` with `a=2x²-1,b=2xy` using `T1T2=-J`, `T2T1=J` (so `[T1,T2]=-2J`), giving `[P,M]=8xy(2x²-1)J` — matches the entry's stated commutator exactly.

## Verdict
All five entries check out: numerics are independently reproducible bit-for-bit across six scripts (including an exact-rational certificate, the strongest form available), and every algebraic claim I checked by hand — including the two spin-2 projection identities, the pp-wave vacuum condition, the gauge-removal argument, and one convention choice (the `θ`=half-phase gauge in v15.1622) that initially looked like an error — turned out correct once checked against the entries' own stated definitions. One interpolation-error-bound derivation in v15.1624 was not independently re-derived from scratch (checked only for internal arithmetic consistency), mirroring Round 679's single open item. The entries' own hedges (not a phase-transition proof, not a continuum branch-stability/uniqueness theorem, not a physical gravity-coupling or handedness derivation) are accurate and not overstated. Lane A/Sandbox/Gravity should continue.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
