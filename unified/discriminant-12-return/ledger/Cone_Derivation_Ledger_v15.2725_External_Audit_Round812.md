# Cone Derivation Ledger v15.2725 — External Audit Round 812

**Scope:** independent verification of `v15.2724` (gates 2803–2807,
"Axis-resolved folded magnetic cancellation and uniform small-arm
rate"). This entry implements G2800's previously negative folded
magnetic estimate more tightly: it resolves the one-large-input-
coordinate tail case from the general multiple-large-coordinate case,
adds a Jensen axial-frequency moment refinement on top of that, feeds
the resulting (much tighter) magnetic cap into the calibrated chord
detector, re-derives the all-zero displacement and conditional secant
tolerance under the new calibration, and finally proves a cutoff-
floor-free asymptotic rate (`O(H)` for X/Y, `O(H²(1+log(1/H)))` for Z)
replacing the fixed numerical tail-bin floor used in the sampled
bounds.

**Hash-verified all 10 deposited files** (5 new `.py` + 5 new `.txt`)
— all matched the ledger's claimed SHA-256 exactly.

**Hand-verified gate 2803's two margin inequalities and its exact
half-density moments independently of the script.** `19.1≥1.061·18
=19.098` and `21.85≥.867·25.2=21.8484` (the same vector/tensor
coefficient margins carried over from G2800, now split by the derived
k-dependence); `.54²=.2916≥((1+1/16)/2)²+2(1/16)²=289/1024+8/1024
=.29004` (the one-large-coordinate "good sector" angular bound). For
the folded half-density `12(¼−z²)` on `z∈[0,½]`: direct integration of
`z^j` for `j=0..3` gives `1, 3/16, 1/20, 1/64`, matching the script's
own symbolic assertion and consistent with doubling/halving the
full-domain beta moments already verified in Round 811.

**Hand-verified gate 2804's perspective inequality
`a·min(1,rp)+b·min(1,rq)≤min(a+b,r(ap+bq))` independently** (each term
`min(1,rx)≤rx`, so the sum is bounded by both the mass and the rate-
weighted moment), and gate 2807's two envelope-constant inequalities:
`A0=8.3+1.56·1.733=11.00348` and `D0=83+41·1.733+3.13·1.733²
=83+71.053+9.40029457=163.45329457`, both matching the entry's cited
constants exactly; confirmed `max(A0,D0·1.733/20)=14.163228<15` and
`max(A0·1.733·3/16,D0·1.733/20)=14.163228<15`, the two inequalities
underlying the envelope constant 15 used in the asymptotic bound.

**Independently re-executed all 5 deposited scripts from scratch**, in
the same isolated scratch directory, with all dependencies already
present from prior rounds:
- `cone2803_axis_folded_tail.py`: the 40-trial quadrature sanity check
  matched the claimed `2.6645352591003757e-15`; the bin count (378)
  and ultimate tail (`2.600540801113578e-11`) matched exactly; the
  `H=1e-6` axis triple `(3.4147409203679866e-6,1.1914856683250115e-6,
  8.740096834632453e-7)` with bad/inner contributions
  (`3.152065078738359e-10`/`1.12043661962758e-10`) all matched exactly.
- `cone2804_folded_axial_moment.py`: the 100-trial concavity control
  passed; all five rows of the refined-axis table (`H=1e-8` through
  `1e-5`) matched exactly, including the detailed `H=1e-6` breakdown
  (good-Z `6.355932116735173e-11`, bad `1.402630394871156e-09`); the
  "selected" triple at `H=1e-6`
  (`3.0228771793240636e-6,3.791135307168778e-7,1.6042387860124013e-9`)
  matched the main result's cited `(3.02287718e-6,3.79113531e-7,
  1.60423879e-9)` exactly, and the cited "direct"
  comparator `(2.83924104e-5,6.28300810e-6,6.52995577e-6)` matched
  exactly too.
- `cone2805_folded_detector.py` (using an in-memory `base.errors`
  try/finally swap, confirmed by reading the code — it never touches
  the certified G2801 source): all six cells of the entry's sign table
  matched exactly, and the claimed pass/fail boundary (`H=3e-5` passes,
  `H=4e-5` fails on `[1.064,1.08]`; `H=1e-4` passes on `[1.06,1.085]`)
  was reproduced exactly, confirming the claimed `7.5×` (`3e-5/4e-6`)
  and `20×` (`3e-5/1.5e-6`) arm-length improvements over G2801 and
  G2793 exactly.
- `cone2806_folded_displacement.py`: all 10 rows × 3 columns (30
  values) of the entry's main free-protocol table matched exactly,
  including the five "not sampled" legacy cells at `H≥2e-5`; the cited
  `H=1e-6` geometry (`|D−1|≤.000278147451`, `|x_A/h|≤.000554041561`,
  `q_A q_R≥.999999693037` from `1−3.06963e-7`) matched exactly;
  independently recomputed the four cross-round improvement ratios
  cited in the text — `8.30×`/`84.49×` over G2801 and `20.63×`/
  `552.18×` over the original G2796/G2797 — all confirmed from the
  raw numbers.
- `cone2807_folded_order.py`: the two envelope constants printed
  exactly as hand-derived above; the `X/H` and `Y/H` ratios converged
  toward constants (`≈446.52`, `≈55.80`) as `H→0` from `1e-4` to
  `1e-12`, consistent with the claimed `O(H)` order, while `Z/H²` grew
  roughly in proportion to `log(1/H)` over the same range (ratio
  `≈1.21` for a `log(1/H)` ratio of `≈1.20` between `H=1e-10` and
  `1e-12`), consistent with the claimed `O(H²(1+log(1/H)))` order —
  this is a qualitative order check, not a claim of an exact rate
  constant, matching how the entry itself frames it.

**No mathematical error found; no provenance issue found.** The entry
is explicit about scope throughout: no claim of complete magnetic
cancellation or of a convergent summed time derivative; the fixed
terminal tail floor in gates 2803/2804 is explicitly superseded only
for asymptotics by gate 2807, not for the sampled bounds used
downstream; the demonstrated passing arm lengths remain "sampled," not
maximal, and the broad-endpoint test is explicitly capped at the
inherited maximum domain `H=1e-4`; no new force law, physical
anisotropic mass, or measured-estimator derivative is claimed; and the
original held-comoving clock sign and the Sandbox thread's partial
M-frame dictionary are both kept explicitly separate and unresolved.
Freshness re-check against `origin/master` immediately before this
commit: HEAD still at `1f836bf` (this entry's own commit), no
intervening commits. Next free ledger slot confirmed as `v15.2725`
before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
