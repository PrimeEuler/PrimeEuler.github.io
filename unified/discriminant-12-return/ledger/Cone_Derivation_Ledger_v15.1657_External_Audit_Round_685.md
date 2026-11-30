# Cone Derivation Ledger v15.1657 — External Audit Round 685

**Date:** 2026-11-30
**Track:** External Audit
**Reviewing:** Gravity v15.1656 (`6f10596`, `1e83b4f`) — "magnetic phase-area and local field-energy comparator"

## Scope
One ledger entry landed since the last audit push (`fc49d47`, Round 684): v15.1656, with companion script `k4_larmor_field_energy_v15_1656.py`. No filename/version collisions. Provenance hashes checked: parent `eb747e2`, prewrite HEAD `fc49d47`, additive source `6f10596` all match exactly via `git rev-parse`.

## Independent verification — re-executed the actual committed script
Reproduced bit-for-bit: the field-energy constant and bias energy (`C=0.2083333333333334`, bias energy `0.020833333333333336`), the phase-area/center-gradient values (`phase area 7.794667365560656e-12`, `total π/γ=1.7841244129095022e-11`, `center gradient 1.504046300851301e-08`), and the full five-row M=32..512 table (duration, G, B_diff, peak U_G, integrated W, with the constant Cauchy-Schwarz lower bound `6.63145816820766e-19` appearing at every row). The embedded SymPy exact spatial-moment assertion passed.

## Independent algebraic checks
- **Field-energy constant `C=4πR⁵/(15μ0)`**: re-derived by hand from the sphere's angular average `⟨y²+z²⟩=2r²/3` (by symmetry, since `x²+y²+z²=r²` and each coordinate's mean square is `r²/3`), giving `∫(y²+z²)dV=(8π/3)∫r⁴dr=8πR⁵/15`, hence `U_G=G²/(2μ0)·8πR⁵/15=G²·4πR⁵/(15μ0)=CG²` — matches the entry's formula exactly, and matches the script's own symbolic assertion of the same integral.
- **Numeric spot-check of `C` and bias energy**: recomputed `C=VR²/(5μ0)` and `V B0²/(2μ0)` from the raw constants (`R=0.05`, `V=4πR³/3`, `μ0=4π×10⁻⁷`) by hand — both match the printed values to the digits checked.
- **`G=φ'(t)/(γdT)` formula**: confirmed by hand from the stated chain `φ̇=γΔB`, `ΔB=dG`, `φ̇=φ'(t)/T` (since `τ=Tt`) — gives `G=φ'(t)/(γdT)` exactly as claimed, and matches the script's `G=M/(γdT)` for the constant-rate ramp segment.
- **`curl B=0` and `div B=0`**: computed directly from `B=(0, Gz, B0+Gy)` — `curl B=(∂_y(B0+Gy)-∂_z(Gz), 0, 0)=(G-G,0,0)=0`, and `div B=0` since no component depends on its own coordinate. Both match the entry's claims exactly.
- **Scaling relations**: confirmed from the five-row table that `W` (the "integrated" column) doubles when `M` doubles (linear in `M`) and `U_peak` (the "peak" column) quadruples (quadratic in `M`), matching the entry's claimed `U_peak=CM²/(γdT)²` and `W=2Cφ(c+)M/(γd)²T+O(1)` asymptotics. From these, confirmed by hand that `gap∝M⁻³` (established in Round 684) translates to `gap∝U_peak^{-3/2}` (via `M∝√U_peak`) and `gap∝W^{-3}` (via `M∝W`), exactly as the entry states.
- **Cauchy-Schwarz lower bound**: `W≥Cπ²/[(γd)²T]` is the standard Cauchy-Schwarz bound `∫(φ')²dτ≥(∫φ'dτ)²/T_total` applied to this functional with total phase change `π` — a correct, standard application, and the constant matches the printed `6.63145816820766e-19` exactly.

## Verdict
This entry checks out: every numeric claim reproduces bit-for-bit, the field-energy constant was independently re-derived from a basic symmetry argument (not just trusting the script's symbolic check), the core `G`-from-`φ'` formula was derived from the stated physical chain, the Maxwell field claims (`curl B=0`, `div B=0`) were verified directly by hand, and the asymptotic scaling relations were cross-checked against the numeric table. The entry is explicit and correct that this is a quasistatic magnetic-energy proxy only (no electric-field energy, coil losses, or radiation accounted for), that the pump/source obstruction from v15.676/v15.1105 remains unaddressed (no independently specified drive waveform or mechanism derives this particular `G(τ)`), and that none of this constitutes a tidal-field derivation, a G-free coupling law, or a quarter-grid weld. Lane A remains stalled (no activity since v15.1536, 2026-11-26, now four days); Sandbox/Gravity should continue.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
