# Cone Derivation Ledger v15.1671 — External Audit Round 687

**Date:** 2026-11-30
**Track:** External Audit
**Reviewing:** Gravity v15.1666–v15.1670 (ten commits, `8b7d18b` through `1fadb5f`)

## Scope
Five ledger entries landed since the last audit push (`0ed1846`, Round 686): v15.1666 (KS radial rank ratio + native-quarter negative control), v15.1667 (paired dipole continuum deficit certificate), v15.1668 (direct Coulomb continuum closure), v15.1669 (continuum tensor channels), v15.1670 (continuum defect spectra vs. native quarter boundary). No filename/version collisions. All provenance hashes (`4afb40d`, `0ed1846`, `8b7d18b`, `0fd8c04`, `ad7e7af`, `cd2f212`, `0a72da6`, `3d24516`, `136c7fb`, `09e9269`, `852c585`) resolve via `git rev-parse`.

## Independent verification — re-executed all five committed scripts
- **`k4_ks_rank_ratio_quarter_test_v15_1666.py`**: all exact SymPy assertions passed; the six-row dipole/quadrupole ratio table (n=3..8), the eight-row native-quarter rank sequence, the six STF/vector ratios, and the limit/deficit/derivative formulas all reproduced exactly.
- **`k4_paired_dipole_continuum_v15_1667.py`**: reproduced the 12-row numerical `S_N` table, the exceptional n=2,3 exact products, the exact-rational tail certificate (`75007/8192`, target `1215/128`, lower bound `0.06135580244188323`), and all internal exact-vs-float cross-checks (no assertion failures).
- **`k4_coulomb_continuum_closure_v15_1668.py`**: reproduced the direct-quadrature error checks, the continuum integral (`0.189200717666789027811701066899`) and both squared-norm integrals, and the independent 40-dps closure check (`bound+continuum−target=0.0` exactly) bit-for-bit.
- **`k4_continuum_tensor_channels_v15_1669.py`**: reproduced the s-d, s-s, and p-shell tensor tables exactly, including both n=2 and n=3 antisymmetric-coefficient rows.
- **`k4_continuum_quarter_defect_v15_1670.py`**: reproduced the 3×3 scalar Gram matrix/eigenvalues, the 2×2 antisymmetric-coefficient matrix/eigenvalues/determinant (at both N=96 and N=192, including the ~2.4e-15 resolution-dependent determinant drift the entry itself notes), the six-dimensional commutator spectrum, and all eight native-quarter-defect rank/eigenvalue assertions.

No fabrication or discrepancy found anywhere across five scripts' worth of output — including a 40-decimal-digit numerical closure identity in v15.1668 that ties v15.1667's exact-rational bound together with an independently computed continuum integral.

## Independent algebraic checks
- **v15.1666's ratio formula**: confirmed `R=16n²(n²−4)/(n²−1)²` by hand at `n=3` (`16·9·5/64=45/4`), confirmed the deficit `16−R=16(2n²+1)/(n²−1)²` by expanding `(n²−1)²−n²(n²−4)=2n²+1`, and confirmed `STF/vector=(2/5)R` at both `n=3` (`→9/2`) and `n=8` (`→8192/1323`).
- **v15.1667's exact closed-form product**: re-derived the `n=4` value from the stated formula `82944n⁹/[(n−3)²(n+1)⁴(n+3)⁶]·[(n−1)(n−3)/((n+1)(n+3))]^(n−2)` entirely by hand — got `195689447424/90075015625`, matching the script's independent SymPy computation bit-for-bit. Also verified the tail-bound arithmetic (`17/2+86000/131072=75007/8192`) and the standard integral-comparison bound `Σ_{n>256}n⁻³≤1/(2·256²)`.
- **v15.1668's 40-dps closure**: this is the strongest cross-check in the batch — v15.1667's exact rational partial sum plus a high-precision `nsum` tail extrapolation, computed independently of v15.1668's continuum integral formula, agree with the exact target `81√30/256` to all 40 computed digits. The two computations (discrete exact-rational tail vs. direct mpmath Coulomb-wave continuum quadrature) are genuinely independent methods arriving at the same answer.
- **v15.1669's `⟨r²⟩` formula**: confirmed `⟨r²⟩=n²(5n²+1)/2` for `n=1,2,3` by hand (`3, 42, 207`), and divided into the printed `I_n` values to recover the printed fractions exactly. Noted the cross-consistency between v15.1668's `D²/3=0.283412215955169520893218160070` and v15.1669's independently-run `n=1` s-s fraction `0.283412215955` — two different scripts agreeing on the same derived quantity.
- **v15.1670's compression identity**: re-derived `[PAP,PBP]=P[A,B]P−PA(1−P)BP+PB(1−P)AP` from scratch using only `P²=P`, by inserting `I=P+(1−P)` between the operators in `PAPBP` and `PBPAP` — matches the entry's stated identity exactly.
- **v15.1670's native-quarter eigenvalues**: confirmed `±(L+1)/4` by hand for all eight tested `L∈{1,3,...,15}`.

## Verdict
All five entries check out: every numeric and exact-symbolic claim across five scripts reproduces exactly, with one particularly strong cross-check — the 40-decimal-digit agreement in v15.1668 between an exact-rational discrete sum and an independent high-precision continuum integral, which is strong evidence against both transcription error and systematic bug in either computation. Every algebraic identity checked by hand (the radial ratio/deficit formulas, the exact rational tail-sum formula at n=4, the ⟨r²⟩ formula, the operator compression identity, and the native-quarter eigenvalue formula) verifies independently. This branch continues the same honest self-accounting as Round 686: v15.1666 explicitly repeats and does not claim novelty for the native-quarter negative control from v15.938; v15.1667–1670 are explicit throughout that no gravitational coupling, physical source, or quarter-grid weld follows from any of this — the continuum-correction/native-defect comparison is explicitly a rank/covariance obstruction check, not a positive identification. Lane A remains stalled (no activity since v15.1536, 2026-11-26, now four days); Sandbox/Gravity should continue.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
