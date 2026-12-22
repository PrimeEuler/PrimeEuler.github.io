# Cone Derivation Ledger v15.2710 — External Audit Round 811

**Scope:** independent verification of `v15.2709` (gates 2799–2802,
"Frequency-corrected centered optical chord, full clock calibration
and measured-unity bounds"). This entry: defines a frequency-corrected
optical chord through the target center at its log-time midpoint
(rather than the earlier off-center outward ray) paired with
independently time-centered Fermi-supported/free clock arms; derives a
folded (time-reflected) magnetic-cancellation bound that is explicitly
reported as *looser* than the direct single-axis caps (a negative
computational result, not promoted); combines the centered chord with
the calibrated clock into a full linear detector with tighter sign
margins; and reuses the certified radial-slope cover to bound all
finite-estimator zeros and the conditional secant tolerance under the
new, tighter calibration.

**Hash-verified all 8 deposited files** (4 new `.py` + 4 new `.txt`)
— all matched the ledger's claimed SHA-256 exactly.

**Hand-derived all four of gate 2799's exact moment identities
independently of the script.** For the chord's centered beta density
`6(H²/4−v²)/H³` on `v∈[−H/2,H/2]`: direct integration gives mass 1,
`E[v]=0` (by symmetry), `E|v|=3H/16`, `E[v²]=H²/20`, `E|v|³=H³/64`,
all matching the entry's claims exactly. For the clock-timing
densities: fixed (`k=1`, `(3/2)p²` on `[0,1]` plus `(3/2)(2−p)²` on
`[1,2]`) gives `E|p−1|=1/4` and `Var=1/10` by direct integration;
free (`k=1/2`, the `1/4`-fixed `+3/4`-triangular mixture over the full
domain) gives `E|p−1/2|=81/256` and `Var=3/20` — both pairs matching
the entry's claims exactly.

**Hand-verified gate 2800's three coefficient-margin inequalities
independently.** `1.061²=1.125721>9/8=1.125`; `.867²=.751689>3/4=.75`;
`83≥1.061·78=82.758`; `41≥1.061·18+.867·25.2=19.098+21.8484=40.9464`;
`3.13≥.867·3.6=3.1212` — all five confirmed, establishing that
`D(k)=83+41k+3.13k²` is a valid (safely rounded) bound on the claimed
vector-plus-tensor magnetic-derivative structure
`√(9/8)(78+18k)+√3/2·k(25.2+3.6k)`.

**Hand-verified gate 2801's three radius-rounding inequalities
independently.** `.388²=.150544≥3/20=.15` (bounding the chord's exact
rms radius `√(3/20)H`); `.325²=.105625≥27/256≈.10547` (bounding the
chord's mean radius `√3·3H/16`); `.867²=.751689≥3/4=.75` (the outward
ray's mean-radius rounding, shared with gate 2800).

**Independently re-executed all 4 deposited scripts from scratch**, in
the same isolated scratch directory, with all dependencies already
present from prior rounds:
- `cone2799_centered_chord.py`: all symbolic moment/mean assertions
  passed, printing the exact fractions `MAD 1/4, variance 1/10` (fixed)
  and `MAD 81/256, variance 3/20` (free) matching the hand derivations
  above exactly; the 12-trial manufactured affine-Jacobi control gave
  max discrepancy `1.5063505998114124e-12`, matching the claimed figure
  exactly.
- `cone2800_folded_magnetic.py`: the folded-magnetic upper bound at
  `H=1e-6` reproduced `.00003357653100957453` (inner
  `1.1204366196275799e-10`), matching the claimed figures exactly.
- `cone2801_centered_full_detector.py`: all six cells of the entry's
  three-row sign table (`chord` at `H=4e-6,5e-6` on `[1.064,1.08]` and
  `H=4e-5` on `[1.06,1.085]`, both protocols) matched to every displayed
  digit; independently confirmed the entry's pass/fail-boundary claims
  exactly — outward passes at `H=1.5e-6`/fails at `2e-6` (narrow),
  passes at `1.5e-5`/fails at `2e-5` (broad); chord passes at
  `4e-6`/fails at `5e-6` (narrow), passes through `4e-5` (broad) — and
  the claimed `8/3` arm-tolerance improvement (`4e-6/1.5e-6=8/3`
  exactly).
- `cone2802_centered_displacement.py` (using the in-memory
  try/finally parameter-swap exactly as described, confirmed by
  reading the code — it never touches the prior certified scripts or
  logs on disk): all 8 rows × 4 columns (32 values) of the entry's
  main free-protocol table matched exactly, including the `H=5e-6`
  "not sampled" legacy cell; the main-result improvement figures
  (`.001391058318→.000559709366` at `H=1e-6` free) and the cited
  `H=1e-6` chord geometry (`|D−1|≤.002556707225`,
  `|x_A/h|≤.005092701940`, `q_A q_R≥.999974064386` from
  `1−2.5935614e-5`) all matched exactly; independently confirmed, at
  every one of the 7 sampled `H`, that the folded-magnetic bound
  exceeds every direct single-axis cap (e.g. at `H=1e-6`:
  `direct=[2.8392411e-05,6.283009e-06,6.529956e-06]` vs
  `folded=3.357653e-05`), matching gate 2800's own "looser" claim and
  the entry's cited `H=1e-6` direct-cap triple exactly.

**No mathematical error found; no provenance issue found.** The entry
is explicit about scope: gate 2800's folded-cancellation bound is
labeled a negative result and explicitly not used downstream (gates
2801/2802 use the direct axial caps instead); the demonstrated passing
arm lengths are explicitly "sampled," not maximal; no measured-zero
uniqueness, signed physical displacement, or new dynamics/`G` relation
is claimed anywhere; and the original held-comoving mirror-clock sign
and the Sandbox thread's partial M-frame dictionary are both explicitly
kept separate and unresolved. Freshness re-check against
`origin/master` immediately before this commit: HEAD still at
`8b8a601` (this entry's own commit), no intervening commits. Next free
ledger slot confirmed as `v15.2710` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
