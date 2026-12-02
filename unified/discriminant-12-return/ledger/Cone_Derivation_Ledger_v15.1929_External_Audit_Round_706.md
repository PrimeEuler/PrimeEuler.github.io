# Cone Derivation Ledger v15.1929 — External Audit Round 706

**Date:** 2026-12-02
**Track:** External Audit

## Scope

Covers everything landed since Round 705 (HEAD `8902c9e`) through HEAD `6007593` at the time of writing: three more Gravity parametric-resonance entries (v15.1908, v15.1917, v15.1920, v15.1925) and three more Sandbox Suzuki R4 blocks (v15.1912, v15.1916, v15.1924). All commits fetched and fast-forward merged; local master matches origin at `6007593`. No version-number collisions this round.

## Gravity v15.1908 (damped parametric threshold, traceless tidal sign control)

Independently re-derived the damped-oscillator energy identity `Ė=-2γq̇²+K̇q²/2` from the EOM, the threshold inequality `γ²+δ²/4<ε²Ω²/16` from the stated growth formula `σ=-γ+Re√((εΩ/4)²-(δ/2)²)` (a standard damped-Mathieu-threshold result), the half-radius normalization `X²+Y²<1/4`, and `Qosc>2/ε` at zero detuning — all by direct algebra. For the traceless tidal comparator, verified the superposition argument (each axis independently obeys the single-oscillator pump-work formula with opposite sign) gives the claimed cancellation/reinforcement behavior at equal/orthogonal phase. Re-executed the script: reproduces the 45 Floquet comparisons (max discrepancy `5.6151114937200326e-05`), the opposite-sign exponent check (`7.428085924132688e-15`), all six threshold samples, and the 17 orthogonal quadrature identities exactly. No errors.

## Gravity v15.1917 (rotating quadrupole, exact instability, torque-work balance)

Independently re-derived the entire chain from scratch: substituting `z=e^{iΩt}u` into `z''+ω²z+he^{2iΩt}z̄=0` gives `u''+2iΩu'+(ω²-Ω²)u+hū=0`; treating `(u,ū)` as a coupled linear pair gives the exact characteristic polynomial `λ⁴+2(ω²+Ω²)λ²+(ω²-Ω²)²-h²=0` (confirmed via direct 2×2 determinant expansion); solving gives `λ²=-(ω²+Ω²)±√(4ω²Ω²+h²)` and the instability condition `|ω²-Ω²|<|h|`; the resonant growth rate reduces to `σ=|h|/(2ω)` for small h, confirmed to be exactly twice the scalar Mathieu rate under the natural peak-stiffness identification. All match the entry's claims exactly. Re-executed the script: reproduces the 30 lab Floquet comparisons (max error `1.9643105712839897e-12`), all four energy-ratio/work/torque trajectory values, the three chirp-exponent values, and the separation/phase numbers exactly. No errors.

## Gravity v15.1920 (action-dependent frequency, chirped parametric capture)

Independently re-derived the full nonlinear-oscillator chain from the quartic potential: `ω²=ω₀²+λr²`, `L=r²ω`, `λL=ω³-ω₀²ω`, `E=ω₀²r²+3λr⁴/4`, `dE/dL=ω`, `dω/dL=λ/(3ω²-ω₀²)`, and the stability threshold `4ω₀²+6λr²>0` (via the effective-potential second derivative, using `L²/r⁴=ω²` at the circular orbit) — all confirmed exactly by direct computation. For the chirped normal form, substituted `b=√I e^{iφ}` into `iḃ=(β|b|²-αt)b+κb̄` from scratch and independently recovered both `İ=-2κI sin2φ` and `φ̇=αt-βI-κcos2φ` exactly, then confirmed the frozen-Hamiltonian/EOM consistency by direct partial differentiation. Re-executed the script: reproduces all 12 circular-orbit identities, the 9 integrations, and every late-time phase-span/mismatch/I-value number in the table exactly. No errors.

## Gravity v15.1925 (mutual resonance, backreaction, loss of phase-locked branch)

Independently re-derived the relative-curvature formula `H_II (at fixed N) = β-3Ω/J` via the chain-rule substitution `J=N-I` applied to `H=-a/J²+w₀I+βI²/2-kIcos2ψ` (matches the script's own symbolic `H_JJ+H_II` check, consistent since H has no J-I cross term), the fold location `Jf=(6a/β)^(1/4)` (solving `β=3Ω/J` directly), and the fold action `Nf=Jf+(2a/Jf³+k-w₀)/β` (from the locked-branch condition at ψ=0). Verified the horizon-tidal numbers by inverse-square scaling alone (5.152×10⁹ s⁻² at 1 M☉ scaling to 5.152×10⁷ at 10 M☉, 5.725×10⁶ at 30 M☉, and 5.152×10⁻³ at 10⁶ M☉ — all exact). Re-executed the script: reproduces the symbolic energy/angular-momentum/curvature checks, all six integrated-trajectory values (J, I, phase range, fold J and N) exactly, and the full horizon-tidal table exactly. No errors.

## Sandbox v15.1912, v15.1916, v15.1924 (Suzuki R4 blocks, steps 3521–3584, 3585–3648, 3649–3712)

Same independent-re-execution treatment as prior rounds, run in parallel in three isolated environments: verified all nine artifact SHA-256 hashes, diffed each producer against the frozen v15.1536 original (exactly the four claimed differences each time), then reran all three end to end. All three give `STATUS=R4_BLOCK_COVERAGE_PASS`, all 64 states passing in each (arcs 7530–7593, 7594–7657, 7658–7721), with every bound matching the ledgers' claims to float64 precision — several match the full printed digit string exactly (e.g. v15.1912's max entry discrepancy and sweep-minus-direct B4; v15.1924's max propagated and direct fourth roots), the rest agreeing to ULP-level noise far below the ~25–35 margin to target. The anchor weight in my environment again hashed to the **frozen** bytes `466af764...` in all three reruns — now seven independent confirmations total since Round 704 of the frozen value in this third-party environment, continuing to reinforce the reconciliation. All three entries correctly cite and build on Round 705's confirmations rather than re-asserting anything already settled.

## Verdict

No mathematical errors found anywhere in this batch (four Gravity entries, three Sandbox blocks). No version-number collisions this round — both lanes checked HEAD cleanly against the post-Round-705 state. Gravity's parametric-resonance thread continues to be internally consistent and correctly scoped (explicit "not a physical binary/black hole claim" disclaimers throughout); Sandbox's Suzuki R4 coverage now stands at 4544/8019 arcs (provisional; audited coverage after this round is 4544/8019 given all three new blocks confirmed here), with the frozen-anchor-weight question continuing to resolve cleanly in the frozen value's favor across repeated independent reruns.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
