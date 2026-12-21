# Cone Derivation Ledger v15.2698 — External Audit Round 806

**Scope:** independent verification of `v15.2696` (gates 2764–2768,
"Paired secant AM–GM, optical curvature tomography and local clock
protocols") and `v15.2697` (gates 2769–2773, "Certified nonzero spatial
hinge tube and finite-ray drift obstruction"). Together these: respond
to a user observation about confocal secant products with an exact
AM–GM deficit identity tying it to the frozen `D` overlay; prove an
exact local algebraic identity recovering the Weyl electric tensor from
bidirectional null/timelike optical shear at a point; derive conditional
finite-separation Jacobi estimator error bounds; distinguish supported
vs. freely-falling photon-mirror-clock protocols in a toy static metric;
certify a nonzero spatial "hinge tube" around the comoving center line
on which the signed curvature quantity `S=A:B` keeps constant sign; and
give an explicit linearized counterexample showing a naive finite-ray
average does *not* automatically cancel mixed (magnetic/odd) curvature.

**Hash-verified all 20 deposited files** (10 new `.py` + 10 new `.txt`)
— all matched the ledger's claimed SHA-256 exactly.

**Hand-derived gate 2764's central secant-product identity independently
of the script.** For `f(y)=y²-4h(b+my+h)` (acceleration) and
`g(y)=y²-4h(h-b-my)` (reaction), direct Vieta computation on the
constant terms gives `p_A=-4h(b+h)`, `p_R=4h(b-h)` exactly, hence
`p_A+p_R=-8h²` and `p_R-p_A=8hb` — both independent of the slope `m`,
matching the ledger's claim exactly. With `q_A=-p_A/(4h²)=1+b/h`,
`q_R=-p_R/(4h²)=1-b/h`: `q_A+q_R=2` and `1-q_Aq_R=(b/h)²` follow by
direct expansion. Substituting the conditional overlay `b/h=D²-1` gives
`q_A=D²`, `q_R=2-D²` exactly, matching the entry's table.

**Independently re-executed all 10 deposited scripts from scratch**, in
an isolated scratch directory, with all required frozen dependencies
present and unmodified:
- `cone2764_secant_products.py`: all symbolic Vieta/AM–GM identities
  passed, and all 780 exact root-pair controls (opposite-signed roots)
  passed, matching the claimed count exactly.
- `cone2765_optical_tomography.py`: all 24 random-integer Hessian-jet
  trials × 144 bidirectional screen pairs (72 axial, 72 rotated) passed
  every assertion — the exact Weyl-reconstruction identity, the
  independent Ricci-contraction cross-check, and the Frobenius
  condition-number identity (eigenvalues 6/4) — with all 144/144 mixed
  odd channels confirmed nonzero (a nontrivial cancellation test),
  matching the claimed counts exactly.
- `cone2766_jacobi_bounds.py`: all 128 numerical Volterra-bound controls
  (64 timelike, 64 optical) passed; the tightest observed error/bound
  ratios matched exactly (`.998634` timelike, `.998658` optical under
  the established outward-rounding convention).
- `cone2767_clock_protocol.py`: the supported-vs-free-mirror toy-metric
  convergence test for `e=-2,0,3` matched exactly, with the maximum
  error at the shortest length `L=.0125` reproducing the claimed
  `<.002178` bound exactly.
- `cone2768_operational_margin.py`: both signed-margin rows (`t=1.06`,
  `t=1.085`) matched exactly, including the `A`/`B` norm caps and all
  four quoted error figures.
- `cone2769_spatial_polynomial.py`: all eight outward-rounded caps
  (`W_loc`, `P`, `W_loc,s`, `P_s`, sup and center-displacement forms)
  matched the claimed table exactly, and the "18 nonzero `A` powers"
  count matched.
- `cone2770_screen_modulus.py`: the field-mass moments
  (`M=.365462004914`, `M1=2.612778058568`, `M15=18.757548118025`) and
  all four final caps (`‖W_R‖`, spatial/log-time Lipschitz, center
  `3/2`-power coefficient) matched exactly.
- `cone2771_even_envelope.py`: all ten radius-indexed displacement caps
  matched exactly, several to the full displayed precision (not merely
  under outward rounding).
- `cone2772_spacetime_tube.py`: both tube computations (`r=.002` with
  time padding at `t=1.06,1.085`, and `r=.0015` with no time padding at
  `t=1.064,1.085`) matched exactly, including the uniform lower bounds
  `‖W‖>.00375007` and the nondegenerate-channel bound `>.00271990`.
- `cone2773_finite_ray_odd.py`: the exact symbolic linearized
  counterexample (`g_0y=ax²z`, giving both opposite-ray optical
  matrices `=aλ[[0,1],[1,0]]`) and all 72 two-length Richardson-Jacobi
  numerical controls passed.

**No mathematical error found; no provenance issue found.** Both entries
are explicit about scope throughout: the AM–GM secant overlay is
explicitly conditional (not an independent spacetime-length
calibration); the optical-tomography identity is exact algebra at a
single event in a specified normal tetrad, not a finite-arm claim; the
Jacobi bounds require only continuity, not extra smoothness, and are
explicitly conditional (not yet a certified finite-arm detector for the
actual frozen continuum); the clock-protocol result is a static 1D toy
control, explicitly not promoted to the evolving 3D metric; and the
hinge-tube result gives existence (at least one `D=1` crossing per
comoving line in the tube), not a uniqueness radius. Gate 2773's
counterexample is explicitly framed as ruling out an *unjustified*
extrapolation, not as a new instability in the frozen model. Freshness
re-check against `origin/master` immediately before this commit: HEAD
still at `3141d52`, no intervening commits. Next free ledger slot
confirmed as `v15.2698` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
