# Cone Derivation Ledger v15.2733 — External Audit Round 815

**Scope:** independent verification of `v15.2732` (gates 2826–2831,
"Elastic support equilibrium and conditional material self-
calibration"). This entry delivers the concrete elastic-support model
promised at the end of Round 814's entry: a clamped 2D isotropic
elastic disk carrying the metric-prestrain body force, its exact
closed-form equilibrium displacement, the resulting proper-clock
timing correction, a material-independent off-diagonal (B-only) timing
invariant, a full first-order shape-response Jacobian joining focal,
angular/positional and timing channels, exhaustive sampled and exact
all-height rank/identifiability tables under several nuisance models
(known material, unconstrained elastic-response products, free cubic
sag, and both combined), and finally a constructive self-calibration
procedure that recovers the curvature tensor and the two unknown
elastic response ratios exactly, together with two independent
numerical cross-checks (a Galerkin finite-element elasticity solve and
a nonlinear optical ray tracer).

**Hash-verified all 12 deposited files** (6 new `.py` + 6 new `.txt`)
— all matched the ledger's claimed SHA-256 exactly.

**Hand-verified gate 2826's metric-prestrain stress-divergence
identity independently of the script.** Using the normal-chart metric
perturbation `e_g=−t(|X|²I−XX^T)/6` established in Round 814, direct
differentiation of `σ=2με_g+λ tr(ε_g)I` gives `div σ_g=
(μ−λ)tX/3` exactly — confirmed term-by-term by hand (the deviatoric
part contributes `−tx(mu)/3`-type terms and the trace part
`+2λtx/6`, combining to the stated result) and matching the script's
own printed divergence and the ledger's claimed formula exactly; also
confirmed the `b` coefficient's two algebraically equivalent forms
(`[m/2+(λ−μ)/3]/[8(λ+2μ)]` in the ledger vs. `(m/2−(μ−λ)/3)/(8(λ+2μ))`
in the code) are identical. Re-executed `cone2826_elastic_disk.py`:
the clamped-boundary equilibrium assertion, the exact-vanishing-at-
`r=Rd` check, and the independent six-parameter direct polynomial
re-solve (not reusing the derived `d,b,j` closed form) all passed.

**Re-executed `cone2827_elastic_timing.py`** after hand-deriving the
model-independent invariant directly from the claimed `e2,o2,o3` row
formulas: eliminating `d` between `o2=(2h³/3)(18d−5)B` and
`o3=(2h³/3)(6d+1)B` gives `3o3−o2=(16h³/3)B` exactly, i.e.
`h²B=3(3o3−o2)/(16h)`, matching the ledger's claimed formula exactly;
also hand-solved the quoted singular material point by substituting
the script's own even-determinant formula at `λ/μ=1,L/h=10` and
solving the resulting quadratic in `m/μ`, obtaining
`m/μ=−2+2√3297/21≈3.4685`, matching the ledger's claimed value exactly
to the displayed four decimal places. All four `e2,e3,o2,o3` row
formulas, the even determinant, the "ranks three in six checked
examples," and the "independent elastic-product...rank 1" claim all
matched the script's fresh output exactly.

**Re-executed `cone2828_elastic_spatial.py`** (the full shape-response
Jacobian): the rigid-co-motion and G2812-consistency controls passed;
all 24 cells of the four-nuisance-model × six-channel rank table
(`known/elastic/sag/elastic+sag` × `focus, angle+position, timing,
focus+time, all exterior, all channels`) matched the ledger's claimed
table exactly; and all three cited "unobservable curvature vector"
witnesses (`(−58/35,0,1)` for the elastic-product case, `(−23/5,0,1)`
for sag-only, and the full `{(1,0,0),(0,1,0),(0,0,1)}` basis for the
combined case) matched exactly.

**Re-executed `cone2829_elastic_identifiability.py`**: the six
"all-height" (exact rational, not merely sampled) rank pairs
reproduced gate 2828's sampled results exactly in every case
(`elastic: (7,1),(16,2)`; `sag: (8,0),(16,2)`; `elastic+sag:
(8,0),(19,0)`), confirming the claimed "all-height symbolic ranks
agree exactly with finite examples"; all 20 local tangent-rank values
across the four named material/curvature scenarios (`generic`,
`generic no gradient`, `diagonal`, `trace-free`, `pure cross`) matched
the ledger's claimed increments exactly; and the universal
off-diagonal identity `3K[3,1]−K[2,1]=16h³/3` (the per-unit-`B`
restatement of the hand-derived invariant above) passed exactly.

**Re-executed `cone2830_elastic_controls.py`** (two independent
numerical cross-checks, neither reusing the symbolic solution): the
8-direction Galerkin weak-form elasticity solve (20-basis-function
Dirichlet quadrature, not the derived closed form) gave max relative
displacement discrepancy `1.197605810293633e-14` and minimum discrete
energy eigenvalue `0.09295916617867198`, matching exactly; the
36-direction (`2×6×3`) independent nonlinear optical ray tracer
(inverse-mapped elastic+sag supported faces) gave baseline
`3.552713678800501e-15` and derivative discrepancies
`1.0827217863607075e-5`/`2.7058317186856584e-6` absolute (`7.45e-8`/
`1.86e-8` relative, factor ≈4), all matching the ledger's claimed
figures exactly.

**Re-executed `cone2831_material_selfcal.py`**: the exact nonzero
3×3-minor witness `477064(558d+67)(2746d+287)/14730115` (both roots
strictly negative, hence nonzero for all physical `d≥0`) matched the
ledger's claim exactly in both the external-only and full-channel
quotients; the full synthetic injected-recovery test exactly recovered
`(A,B,C)=(1/7,−2/11,3/13)` and `(d,b)=(5/8,5/24)` from data corrupted
by an arbitrary baseline nuisance vector; the `45°`-rotation identity
`B_45=(C−A)/2` and the `∂b/∂λ|_d=(1−2d)/[8(λ/μ+2)²]` derivative
(hand-confirmed exactly by direct differentiation) both passed; and
the isotropic-curvature and singular-material checks matched exactly,
the latter reproducing the same `m/μ=−2+2√3297/21` root already
hand-verified against gate 2827.

**No mathematical error found; no provenance issue found.** The
entry's scope caveats were checked, not just read: the "support" is
explicitly a specified boundary-value comparator (clamped ideal sheet),
never claimed as realistic hardware, free-fall support, or an inferred
physical material; every "known-material" rank result is explicitly
scoped to the stated examples, not claimed universal (and the
singular-material counterexample is explicitly flagged as outside the
ordinary slow-sound regime); the constructive self-calibration of
gate 2831 is explicitly conditional on `B≠0` (with the `B=0,A≠C` and
fully-isotropic fallback cases separately and correctly handled); and
the original raw held-comoving clock sign and source-characteristic
transport questions remain explicitly separate and open throughout.
Freshness re-check against `origin/master` immediately before this
commit: HEAD still at `fa37b9f` (this entry's own commit), no
intervening commits. Next free ledger slot confirmed as `v15.2733`
before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
