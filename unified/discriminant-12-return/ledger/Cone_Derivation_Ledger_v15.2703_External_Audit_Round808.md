# Cone Derivation Ledger v15.2703 — External Audit Round 808

**Scope:** independent verification of `v15.2701` (gates 2784–2793,
"Conformal optical moment, magnetic shear, refined unity and
comparable-arm clocks"). This entry: derives an exact conformal beta
kernel for past/future reciprocal optical beams on the same comoving
ray; shows a reciprocal-tail dynamic obstruction that is explicitly *not*
a useful improvement on the hinge certificate; derives a positive
magnetic-only screen bound from the antisymmetric-cancelling mixed
curvature block, replacing the earlier common conformal coefficients
(42, 1.8) with tighter magnetic-specific ones (8.3, 1.56); refines the
unique transverse `D=1` crossing bracket to `(1.065575,1.0789)`; uses
the actual single-axis phase on each axial ray (rather than a common
envelope) with a diagonal least-squares reconstruction; improves the
sign-margin bound by tracking the shared `B`-error correlation instead
of a naive triangle inequality; and finally certifies opposite signs of
`S` at `t0=1.06,1.085` using *comparable* (not extreme-hierarchy)
normalized optical/clock arm lengths `L=t0 H`.

**Hash-verified all 20 deposited files** (10 new `.py` + 10 new `.txt`)
— all matched the ledger's claimed SHA-256 exactly.

**Hand-derived gate 2784's exact beta-kernel moments independently of
the script.** For `w=6u(h-u)/h³` on `[0,h]`: mass
`∫w du = (6/h³)(h⁴/2−h⁴/3) = 1`; first moment `∫w·u du =
(6/h³)(h⁴/3−h⁴/4) = h/2`; second moment `∫w·u² du =
(6/h³)(h⁵/4−h⁵/5) = 3h²/10` — matching the entry's claimed mass-1,
`E[u]=H/2`, `E[u²]=3H²/10` exactly.

**Hand-verified gate 2787's two coefficient inequalities independently.**
`8.3²=68.89 ≥ (9/8)·7.8²=68.445` and `1.56²=2.4336 ≥ (3/4)·1.8²=2.43`,
both true, matching the entry's justification for replacing the
common (42, 1.8) coefficients with the magnetic-specific (8.3, 1.56)
pair exactly.

**Independently re-executed all 10 deposited scripts from scratch**, in
the same isolated scratch directory, resolving three further transitive
frozen-payload dependencies not previously needed
(`cone2757_fast_trig`'s own `cone2716`/`cone2722` imports were already
present; `cone2789`/`cone2791` required copying `cone2760_improved_unity`
and its own dependency `cone2758_root_transversality`, neither of which
is a content defect — both are ordinary frozen imports):
- `cone2784_reciprocal_optics.py`: all 12 manufactured controls gave max
  background error `2.7755575615628914e-17` and max normalized
  estimator error `4.310773960014558e-12`, matching the claimed
  `2.78e-17`/`4.32e-12` exactly under outward rounding; the exact beta
  moment and static-mixed-cancellation symbolic identities passed.
- `cone2785_center_rates.py`: directed `(W_s,B_s)` upper bounds at all
  four centers matched the claimed table exactly under outward
  rounding: `1.06 (.722060,.522573)`, `1.064 (.753368,.544010)`,
  `1.08 (.883649,.635338)`, `1.085 (.926326,.666519)`.
- `cone2786_mixed_reciprocal.py`: mixed-screen upper bounds at
  `H=1e-6,1e-5` matched the claimed `.001049281`/`.009909913` exactly
  under outward rounding.
- `cone2787_weighted_magnetic.py`: the symbolic STF mixed-block
  identity and coefficient inequalities passed; at `L=.0003` free,
  `H=3e-6` gave `S(1.06)>5.0670163e-5` and `S(1.085)<-3.504438e-6`
  matching exactly, `H=5e-6` was inconclusive late as claimed, and the
  root-local `H=3e-7,L=.00004` run gave opposite signs at `1.064,1.08`
  as claimed.
- `cone2788_root_piecewise.py`: `D` lower bound at `1.0791`
  (shell256, n32) reproduced `1.0008303976` and at `1.079` (shell384,
  n32) reproduced `1.0007566596`, both matching exactly; the remaining
  intervals at `1.066,1.0775` both still contain 1, as claimed.
- `cone2789_root_refinement.py`: fresh J96/shell512/n32 anchors gave
  `D` upper `.999071763031` at `1.06555`, `1.000571581583` (inconclusive)
  at `1.0656`, and `D` lower `.999991774780` (inconclusive) at `1.0789`
  — all three matching the claimed figures exactly under outward
  rounding.
- `cone2791_final_root_bracket.py`: fresh J96/shell512/n64 evaluation
  reproduced `D∈[.8199596756298181,.9997722509369379]` at `1.065575`
  and `D∈[1.0000594981048345,1.4210246196893708]` at `1.0789` to every
  displayed digit, confirming the narrowed root bracket
  `(1.065575,1.0789)`; independently recomputed the claimed 2.74%
  width improvement over the prior `.0137` bracket
  (`(.0137−.013325)/.0137=2.74%` exactly).
- `cone2790_axial_optics.py`: the exact identity that the sum of the
  three axial mixed caps equals the old common G2787 cap passed for
  every sampled `H`; at `L=.0003` free, `H=7e-6` gave
  `S(1.06)>5.3508382e-5` and `S(1.085)<-7.328147e-6` matching exactly,
  `H=9e-6` was inconclusive late as claimed, and the closer-endpoint
  run passed at `H=1e-6` and failed at `H=1.5e-6` exactly as claimed.
- `cone2792_correlated_scalar.py`: the directed `B` norms
  `.031452003037`/`.037255911035` at `t0=1.06,1.085` matched the
  claimed values digit-for-digit; at `L=.0003` free, `H=1.2e-5` gave
  `S(1.06)>4.7470518e-5` and `S(1.085)<-6.189563e-6` matching exactly,
  and `H=1.4e-5` was inconclusive late with upper `+1.614642e-6`
  matching exactly.
- `cone2793_comparable_arms.py`: all eight rows of the entry's
  comparable-arm sign-certificate table (`H=.000012,.000014,.000015`
  passing, `H=.000016` inconclusive, both mirror protocols) matched the
  script's freshly computed values to every displayed digit; the
  closer-endpoint rows at `H=1.5e-6` (passing) and `H=2e-6`
  (inconclusive) also matched exactly; independently recomputed the
  claimed normalized lengths `L=.0000159`/`.000016275` at `H=.000015`
  and the affine-span ratios `>159x`/`>162x` against the prior `1e-7`
  optical length, both confirmed.

**No mathematical error found; no provenance issue found.** The entry
is explicit about scope throughout: the reciprocal past-directed map
in gate 2784 is a retrodictive/reciprocal mathematical construct, not
retrocausal signalling; gate 2786 explicitly flags its own reciprocal
bound as *not* a useful improvement over G2777 (a self-reported dead
end, not a hidden error); gate 2787 makes no claim that the magnetic
Weyl tensor itself vanishes; gate 2791's bracket narrowing is explicitly
not claimed to resolve a sharp physical transition; and gate 2793's
comparable-arm result is explicitly not an identification of the
clock/optical worldline endpoints, nor a uniqueness or SI-sensitivity
claim, and explicitly leaves the earlier held-comoving clock sign
(G2779) unresolved. Freshness re-check against `origin/master`
immediately before this commit: HEAD still at `657e613` (this
session's own Round 807 push), no intervening commits. Next free
ledger slot confirmed as `v15.2703` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
