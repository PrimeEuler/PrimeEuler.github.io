# Cone Derivation Ledger v15.1665 — External Audit Round 686

**Date:** 2026-11-30
**Track:** External Audit
**Reviewing:** Gravity v15.1658–v15.1664 (thirteen commits, `1acfd31` through `4afb40d`) — the new spherical/hydrogen/KS branch

## Scope
Seven ledger entries landed since the last audit push (`3a45dd7`, Round 685), opening a new sub-branch (spherical-wave node/antinode hypotheses, Larmor-cloud comparators, bicone↔hydrogen SU(1,1) radial ladders, and a gravitational-quadrupole emission comparator): v15.1658 (proof-only, no script), v15.1659, v15.1660, v15.1661, v15.1662, v15.1663, v15.1664. No filename/version collisions — each version number maps to exactly one entry plus its own script(s). All provenance hashes (`1e83b4f`, `3a45dd7`, `1acfd31`, `e5d85da`, `1f69874`, `5552505`, `5e2c162`, `c06b7d4`, `3961886`, `a9e2f88`, `75745e2`, `da0e805`, `c9f9372`, `04e18f0`) resolve via `git rev-parse`.

## Independent verification — re-executed all six committed scripts
- **`k4_spherical_cloud_pump_v15_1659.py`**: reproduced the 12-row radial node/antinode-fraction table (l=0..3), the 7-row classical-vs-quantum cloud table (moments + TV), and the 3-row pump comparator (Q²/P²/uniform) bit-for-bit.
- **`k4_coherent_spherical_maxwell_v15_1660.py`**: reproduced the coherent-amplitude/derivative max errors, the 6-row angular TV table, and the 6-row PEC-cavity table (M/N norms, radial fraction, norm-balance residual) bit-for-bit.
- **`k4_bicone_radial_singlet_v15_1661.py`**: reproduced the per-shell N=0..8 max-residual table and the shell-invariant table exactly.
- **`k4_bicone_hydrogen_radial_v15_1662.py`**: reproduced the four Sturmian-ladder max-error values, the four physical-Gram max-residuals, and all seven radial moments exactly.
- **`k4_hydrogen_gravitational_line_v15_1663.py`**: reproduced the five exact dipole/quadrupole radial factors, the exact STF norm `6561/16384`, the exact coefficient `1/360`, and the numeric ω/Γ/lifetime forward estimate exactly.
- **`k4_ks_multipole_measure_v15_1664.py`**: both "PASS" lines printed with no assertion failure — eight stretched-multipole checks and twenty general-channel checks, each including an internal cross-check against SymPy's own independent `R_nl` hydrogen function (`assert radial-direct==0`), all exact.

No fabrication or discrepancy found anywhere across six scripts' worth of output.

## Independent algebraic checks
- **v15.1659/v15.1660 cloud moments**: re-derived `∫z²·(3z²/2)dz=0.6` and `∫z²·(3/4)(1-z²)dz=0.2` by hand for the (l,m)=(1,0) and (1,1) angular densities — both match the printed quantum second moments exactly.
- **v15.1660's exact TV claim `1/√3`**: derived from scratch — the crossing condition `3z²/2=3(1-z²)/4` gives `z=±1/√3`; integrating `|q−q_X|=|(3/4)(3z²−1)|` over `[-1,1]` gives exactly `1/√3`, matching the entry's analytic claim and the numeric value (`0.57735...`) to quadrature precision.
- **v15.1660's radial identity** `(uu')'=u'²+Lu²/x²−u²`: derived directly from the Helmholtz ODE `u''+[1−L/x²]u=0` by computing `(uu')'=u'²+uu''`. Confirmed the TE/TM boundary argument: `u(a)u'(a)=0` at the PEC boundary for both mode types (one factor vanishes by the respective PEC condition, the other at the regular origin), giving the exact norm balance the script asserts.
- **v15.1661's algebra**: confirmed `T²−C=1/4` by direct expansion, and the difference-of-squares identity `R²−S²=(N−l+1)(N+l+2)` with `R=N+3/2`, `S=l+1/2`.
- **v15.1662's Laguerre normalization**: confirmed `2p+α+1=2n` by substituting `α=2l+1`, `n=p+l+1` — matches the script's normalization check exactly. Confirmed the standard hydrogen expectation values `⟨r⟩=(3n²−l(l+1))/2`, `⟨1/r⟩=1/n²` by hand for all seven `(n,l)` rows.
- **v15.1663's exact coefficient `1/360`**: recomputed `(2/5)·(6561/16384)·(4/9)⁵` from scratch — `(4/9)⁵=1024/59049`, `6561/59049=1/9` (since `6561=9⁴`, `59049=9⁵`), `1024/16384=1/16`, giving `(2/5)(1/9)(1/16)=1/360` exactly. Also recomputed the angular integral `∫√5(3z²−1)(z²−1/3)dz/4` from `-1` to `1` by hand (expanding to `3z⁴−2z²+1/3` and integrating termwise) — got `2√5/15=2/(3√5)` exactly, matching the entry.
- **v15.1664's bridge-ratio claims**: confirmed from the printed exact fractions that `B_{n,2}/B_{n,1}=2` exactly for `n=3..8` (e.g. `(3/2)/(3/4)=2`, `(16/15)/(8/15)=2`, ..., `(32/63)/(16/63)=2`), and that the stretched ratio `(3/2)/(4/3)=9/8` exactly. Also confirmed the general formula `bridge=2nl/(n²−1)` reduces to the stated stretched formula `2(l+1)/(l+2)` when `n=l+1`, by direct substitution.

## Verdict
All seven entries check out: every numeric and exact-symbolic claim across six scripts reproduces exactly (several via SymPy exact-rational/symbolic assertions, including internal cross-checks against SymPy's own hydrogen-orbital library — the strongest available verification), and every algebraic identity checked by hand — the cloud moments, the `1/√3` total-variation closed form, the PEC radial identity, the SU(1,1) difference-of-squares relations, the standard hydrogen expectation values, the exact `1/360` gravitational-quadrupole coefficient, and the bridge-ratio relations — verifies independently. This branch is unusually well self-policed: v15.1659 explicitly reports a *negative* result first (v14.680's double-phase cloud model contradicts the quantum orbital density at several `(l,m)`, with exact counterexamples), v15.1660 explicitly corrects a prior-art gap in v15.1659 rather than silently revising it, and v15.1663/v15.1664 repeatedly and explicitly flag that the gravitational coupling constant, lifetime, and physical pump mechanism are all imported or left unmeasured, not derived from the Cone. No G-free gravitational law, Born-rule derivation, or quarter-grid weld is claimed anywhere in this batch, and the entries are consistent about that throughout. Lane A remains stalled (no activity since v15.1536, 2026-11-26, now four days); Sandbox/Gravity should continue.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
