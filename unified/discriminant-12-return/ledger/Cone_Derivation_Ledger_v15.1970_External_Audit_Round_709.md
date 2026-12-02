# Cone Derivation Ledger v15.1970 — External Audit Round 709

**Date:** 2026-12-02
**Track:** External Audit

## Scope

Covers everything landed since Round 708 (HEAD `bdbdd1d`) through HEAD `52fc8b2` at the time of writing: four Gravity entries moving the geometric thread from Weyl static-vacuum constraints into operational-acceleration/radar-clock metric reconstruction (v15.1963, 1964, 1965, 1966). No Sandbox activity this round. All commits fetched and fast-forward merged; local master matches origin at `52fc8b2`.

## Version-number collision: v15.1966

**Finding, resolved by timestamp priority, nothing renamed.** My own Round 708 commit (`bdbdd1d`, 2026-12-02 19:32:17 UTC = 14:32:17 EST) created `Cone_Derivation_Ledger_v15.1966_External_Audit_Round_708.md`. Gravity separately committed `Cone_Derivation_Ledger_v15.1966_Gravity_Reaction_Clock_Radar.md` at 15:10:33/15:11:04 EST — roughly 38 minutes after mine. By the established protocol (priority to the earlier real commit timestamp, losing file flagged but never renamed or edited), my v15.1966 has priority; Gravity's v15.1966 is the losing name and is flagged here, not touched. Same pattern as the v15.1868 collision in Round 705: Gravity's own version search evidently didn't pick up my already-pushed audit entry before continuing.

## Gravity v15.1963 (Weyl metric constraint, action-circle obstruction)

Independently re-derived the Weyl integrability defect `∂_ρ γ_z - ∂_z γ_ρ = 2ρU_z(U_ρρ+U_zz+U_ρ/ρ)` from scratch, starting only from the stated relation `γ_ρ+iγ_z=ρ(U_ρ+iU_z)²` (expanding into real/imaginary parts and differentiating) — confirmed exactly. Independently re-derived the much harder Kerr-orbit-deformation Ricci-trace formula `-2α(a²α+3a²r²-αr+2r⁴-5r³)/[(α+r²)³Σ]` from the stated `χ=½ln(1+α/r²)` by direct computation of `Δχ''+(r-1)χ'` and simplification — matched exactly, a genuinely nontrivial independent derivation, not a restatement. Re-executed the script: reproduces the numeric example (`r=2.3761002253260517`, `A_GR`, `A_mod`, fractional residual, base Ricci trace all to the full printed digit string) and the 36 two-path Weyl quadratures (max error `3.3306690738754696e-16`) exactly. No errors.

## Gravity v15.1964 (acceleration, clock, rapidity distance reconstruction)

Independently re-derived the Schwarzschild prolate-coordinate identities `N=tanh(η/2)` (from `N²=f` via the standard hyperbolic half-angle identity), `d(lnN)/dη=1/sinhη` (by direct hyperbolic differentiation), and the conformal-factor recovery `C=r²` (via the identity `rN=M sinhη`, confirmed using `1+coshη=2cosh²(η/2)`) — all exact. Independently re-derived the general stationary matrix-quadrature formulas for `k_ρ`, `k_z` in terms of `tr(P²-Q²)` and `tr(PQ)` and confirmed they reduce exactly to the already-verified static Weyl relations (`γ_ρ=ρ(U_ρ²-U_z²)`, `γ_z=2ρU_ρU_z`) when the Killing block is diagonal — a genuine cross-check between v15.1963 and this entry's more general formalism, not just a restated result. Re-executed the script: reproduces all symbolic identities and all numeric tables exactly. No errors.

## Gravity v15.1965 (reaction asymmetry, clock circle, conditional metric)

Independently re-derived the full hyperbolic-parametrization chain from the stated opposed-parabola curvatures: `β_geom=tanhχ`, `N_geom=sechχ`, `β²+N²=1` (standard hyperbolic identity), the Minkowski pullback `dX²-dT²=R²dχ²` (direct substitution of `X=R sinhχ, T=R coshχ`), the acceleration formula `a=-c²tanhχ/(λR)`, and — the hardest part — the 2D scalar curvature `R2=2(1-2tanh²χ)/(λR)²`, independently derived via the standard static-2D-curvature formula `R=-2N''(ℓ)/N` and matching exactly. Verified the q/p=3 (half-velocity) and 5/3 (quarter-velocity) node values by solving `tanhχ=β` directly. Also independently checked the explicitly-unexecuted Rindler negative control (`ℓ=L₀(1-sechχ)` gives `N` exactly affine in `ℓ`, the standard criterion for zero curvature) — correct. Re-executed the script: reproduces all 7 symbolic identities, the 35 pair-ratio checks and 90 reconstructions (max error `1.1102230246251565e-16`), and the quarter/half curvature values (`7/4`, `1`) exactly. No errors.

## Gravity v15.1966 (reaction-clock radar discriminator)

Independently re-derived the generalized curvature formula `Ric2=2[1+(b-2)β²]/(N^(2b)R²)` for the spatial-metric family `L=RN^b` from scratch, via the general static-2D curvature formula applied with a non-constant `L(χ)` — a more involved derivation than v15.1965's constant-L case, and it reduces correctly at `b=1` to the standard static-de-Sitter result `Ric2=2/R²` (confirmed independently: `N²=1-x²/R²` with `x=R tanhχ` is exactly the defining relation of the static de Sitter patch). Confirmed the acceleration formula `aR/c²=-β/N^b` by direct substitution into the already-established `a=c²d(lnN)/dℓ` pattern. Re-executed the script: reproduces the 5 symbolic assertions, the 50 radar quadratures (max error `4.440892098500626e-16`), and the four D₀/D₁ ratio values (`1.010908136689, 1.051053725040, 1.165411896925, 1.402468598904`) exactly. No errors.

## Verdict

No mathematical errors found anywhere in this batch (four Gravity entries). One version-number collision (v15.1966) resolved by timestamp priority in the audit's favor, documented without touching either file — the same pattern as Round 705's v15.1868 collision, suggesting Gravity's version-search step doesn't always pick up a just-landed audit commit; worth Gravity double-checking its freshness step, though this is a coordination nit, not a correctness problem. The geometric thread continues cleanly from static Weyl vacuum constraints through operational acceleration/radar-clock reconstruction to a generalized optical-vs-intrinsic metric discriminator, with every analytic claim — including some genuinely nontrivial ones (the Kerr-deformation Ricci trace, the general static 2D curvature formula) — independently reproduced by hand before checking the scripts.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
