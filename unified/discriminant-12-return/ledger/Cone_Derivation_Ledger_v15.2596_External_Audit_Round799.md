# Cone Derivation Ledger v15.2596 — External Audit Round 799

**Scope:** independent verification of `v15.2595` (gates 2695–2699), a
continuation of the user-prompted EM-material exploration: directional
dynamic-inertia angles, an exact uniaxial magnetic TE slab admittance
formula, a passive hyperbolic-permeability existence example that
reproduces the measured positive phase sign at 50 Hz, and several
negative controls. No change to the frozen K4 gravity model.

**Hand-derived the quasistatic pole formula exactly from the admittance
formula, independent of the script.** With `mt=−m`, `mz=a` (`m,a>0`),
`β=√(m/a)`, `ζ=1/√(ma)`, quasistatic `p²≈mt·k²/mz=−β²k²` gives
`p=iβk`, and `y=p/mt=−iζk` (since `β/m=1/√(am)=ζ`). Substituting into
`R=(q²−y²)/(q²+y²+2qy/tanh(pD))` with `q≈k` (quasistatic): numerator
`k²(1+ζ²)`, denominator `k²[1−ζ²−2ζcot(βkD)]` (using
`tanh(iβkD)=i·tan(βkD)`), giving exactly `R=(1+ζ²)/[1−ζ²−2ζcot(βkD)]`
as claimed. The first pole solves `tan(βk_pD)=2ζ/(1−ζ²)=tan(2·arctan ζ)`,
giving `k_p=2·arctan(ζ)/(βD)` exactly as claimed.

**Hand-verified the two directional-inertia angle identities** (gate
2695): for `ρ=diag(1,−2)`, `ρ_acc(n)=n^Tρn=cos²θ−2sin²θ`, zero at
`tan²θ=1/2` (`θ=arctan(1/√2)`); `ρ_wave(n)^{-1}=n^Tρ^{-1}n=cos²θ−
(1/2)sin²θ` (`ρ^{-1}=diag(1,−1/2)`), zero at `tan²θ=2`
(`θ=arctan(√2)`) — both exact by direct substitution.

**Independently re-executed `cone2695_hyperbolic_TE.py` from scratch**
(hash `c9d51f15...` confirmed exact, and its frozen dependency
`cone2690_evanescent.py` confirmed unchanged, hash `5f8f24f2...`
matching Round 798's verified copy):
- The 300-case scan reproduced "both positive 19" exactly, and the
  top-10 postscan list matched the ledger's selection criterion.
- The selected example's `μ_t`, `μ_z`, `B`, `|B|=249.1221143861` nT,
  phase `+5.8035027403°`, the refined/adaptive cross-checks
  (`2.636678475948809e-13` nT delta), the pole location
  (`k_p=110.68960941033019`, `j_{1,1}/x=91.23109452875029`, sampled
  peak `k=110.68899121879623`), the peak `R` and admittance `Y`
  values, and the positive/negative-lobe `Im B` contributions
  (`−2.991206696503041`/`28.181717028050237`, summing to the claimed
  `+25.1905103315`) all matched exactly.
- Gate 2699's five-frequency sign pattern (negative Re/Im at 12–25 Hz,
  positive both at 50 Hz), the Cu-Drude-loaded f=50 value
  `(570.3884211−196.7973430i)`, the thickness-increased value
  `(574.0152510−151.7476755i)`, and the same-sign/positive-anisotropic
  control values all matched exactly.
- Both angle values (`54.735610317245346°`, `35.264389682754654°`)
  matched the hand-derived identities above exactly.

**One quoted figure rounds conservatively rather than to nearest**:
the ledger's "max numerical discrepancy 7.79e-13 nT" corresponds to a
freshly computed `7.780442956573097e-13`, which rounds to `7.78e-13`
at 3 significant figures — the quoted figure is a safe overstatement,
not a computational error, consistent with the similar benign pattern
noted in Round 798.

**No error found; no collision.** The entry is consistently explicit
that this is a mathematical existence/mechanism demonstration in an
idealized passive Lorentz-oscillator medium, not a claim that copper
is magnetically hyperbolic, and gate 2699's negative controls (wrong
sign at four of five test frequencies once parameters are held fixed)
are reported plainly rather than tuned away. Freshness re-check
against `origin/master` immediately before this commit: HEAD still at
`ee4b151`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
