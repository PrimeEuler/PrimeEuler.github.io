# Cone Derivation Ledger v15.2735 — External Audit Round 816

**Scope:** independent verification of `v15.2734` (gates 2832–2836,
"Dynamic elastic response, finite-flight stencil and moving-ray
closure"). This entry extends the clamped elastic-disk comparator to
a manufactured time-dependent cross-curvature field `B(t)`: an exact
clamped-disk low-frequency (`ω²`) Navier correction for both inertial
and chart-acceleration loads, feeding a six-height finite-flight
stencil that exactly cancels the new quintic terms in addition to the
static cubic one; an independent analytic/numerical quadrupolar
Dirichlet-disk eigenmode analysis (exact Bessel characteristic
equation vs. a convergent Galerkin solve); a retarded (finite-flight)
first-order timing correction on the nominal reciprocal path, with its
own six-height rank/nuisance analysis; a frequency-adapted stencil
that nulls the new retarded nuisance exactly at each sampled frequency
(plus an explicitly negative calibrated-mode-notch experiment); and
finally a fully independent nonlinear ray-tracer with boosted moving
mirrors and active return-steering, cross-checking the analytic
retarded-timing derivative.

**Hash-verified all 10 deposited files** (5 new `.py` + 5 new `.txt`)
— all matched the ledger's claimed SHA-256 exactly.

**Re-executed `cone2832_dynamic_lowfreq.py`**: all exact-equilibrium
and cancellation assertions passed; the printed `ω²` geometry-leakage
coefficients (`−115m²/1024`, `−3m/8`), the cubic/quintic polynomial
degrees (`3,5,5`), the six-height nuisance rank/increment (`5,1`), and
the extended material-independent weight vector
(`(−2147/40,3987/16,−1861/4,3493/8,−1647/8,3119/80)`) all matched the
ledger's claims exactly; independently hand-confirmed the claimed
noise-norm figures by direct computation of
`‖(−3.75,10.5,−9.75,3,0,0)‖≈15.1121` and
`‖(−2147/40,…,3119/80)‖≈718.317`, both matching the ledger's quoted
`15.1121`/`718.3167`.

**Re-executed `cone2833_disk_modes.py`**: the exact Bessel-root
quadrupolar eigenfrequencies, the Galerkin convergence sequence
(errors `1.48,0.0186,8.5e-6,3.5e-10,5.12e-13` at radial degrees
`3,5,7,9,11`), the `9`-vs-`11` forced-transfer convergence
(`9.77e-9` near `0.95×` resonance), the two analytic/numeric
low-frequency coefficients at `m/μ=100,10⁶`, and the five near-
resonance gain/phase figures at `m/μ=10⁴,Γ=.08` all matched the
ledger's claims exactly. **One finding:** the ledger's prose states
"extended `4.23224e-6`" for `(m/μ=10⁶,Ω=.01)`, but the hash-verified,
independently-reproduced committed script output for that exact
parameter pair reads `4.232334371190305e-06` — the other three
figures in the same sentence (`.1754784`, `17.5653`, `.0423576`) all
matched the script exactly, so this is almost certainly a small
(~0.002%) digit-transposition typo in the write-up, not a
computational defect; it is also corroborated as a typo by gate
2835's own closely related figure of `4.23234247e-6` for the adjacent
frequency-adapted quantity. The committed, hash-verified artifact and
every other quoted number are correct.

**Re-executed `cone2834_retarded_timing.py`**: the old/extended
retarded-timing coefficients (`−2569/80+207m/128` and
`−159/10+39m/8`), the polynomial degrees (`5,5`), and the six-height
independent-retarded-nuisance rank/increment (`6,0`) all matched the
ledger's claims exactly.

**Re-executed `cone2835_frequency_stencil.py`**: the zero-frequency
adaptive-weight agreement (`2.43e-8`) and the two centered-cos
`ω²`-coefficient controls at `m=100` both matched; every one of the
14 old/extended/adaptive-error triples across the `m/μ=100,10⁶` ×
`Ω=.001…1` table matched the ledger's cited figures exactly
(including the exact `4.23234247e-6` adaptive figure at
`m/μ=10⁶,Ω=.01` that corroborates the gate-2833 typo noted above); and
the calibrated-notch bias/weight-norm table at `Γ=.08,.008,.0008` and
`0,1,2,4` nulled modes matched exactly, including the ≈100-fold
pole growth between `Γ=.08` and `Γ=.0008` consistent with the
claimed damping scaling.

**Re-executed `cone2836_dynamic_ray_closure.py`** (a fully independent
nonlinear ray tracer with Lorentz-boosted moving mirrors and active
return-steering, not reusing the analytic retarded-timing formulas):
all 6 seeded `(Ω,D,phase)` controls passed, with max relative timing-
derivative error `1.480105236497811e-7`, unsteered return miss
`6.8314861856322295e-6`, steered closure `2.6645352591003757e-15`,
and max steering angle `2.134809502796664e-5` rad all matching the
ledger's claims exactly.

**No mathematical error found; no provenance issue found beyond the
one cosmetic prose typo noted above (gate 2833).** The entry is
explicit about scope throughout: the time-dependent metric is
explicitly manufactured and not claimed a vacuum solution; the
dynamic elastic model carries phenomenological mass-proportional
damping, not a Cone-derived constitutive law; the calibrated-notch
experiment in gate 2835 is explicitly and correctly reported as a
negative result (suppressing one resonant direction does not restore
general curvature recovery near resonance); the active-steering
closure in gate 2836 is explicitly scoped to the tested cases, not a
universal dynamic-closure or sensor-hardware claim; and the original
raw held-comoving clock sign, the source-specific K4 transport
question, and the Sandbox thread's partial M-frame dictionary all
remain explicitly separate and open. Freshness re-check against
`origin/master` immediately before this commit: HEAD still at
`a03ee42` (this entry's own commit), no intervening commits. Next
free ledger slot confirmed as `v15.2735` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
