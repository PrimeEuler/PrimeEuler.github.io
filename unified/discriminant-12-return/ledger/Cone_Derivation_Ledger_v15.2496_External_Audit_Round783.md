# Cone Derivation Ledger v15.2496 — External Audit Round 783

**Scope:** independent verification of four new entries —
`v15.2492_Gravity_K4_Material_Spacetime_Holonomy.md` (gates 2571–2574,
commit `bae9fa4`), `v15.2493_Gravity_Timelike_Fermi_Walker_FLRW_Null.md`
(gates 2575–2578, commit `42175c4`), `v15.2494_Gravity_Mixed_Curvature_
Gyroscope_Tomography.md` (gates 2579–2582, commit `32fe354`), and
`v15.2495_Gravity_Straight_Excursion_Parity_Tomography.md` (gates
2583–2586, commit `172ded6`) — covering the K4-material spin-coupling
obstruction, an exact FLRW spacetime-loop holonomy comparator, the
Fermi–Walker homogeneous-FLRW cancellation theorem, mixed-curvature
gyroscope tomography (magnetic Weyl + Ricci momentum flux), and a
straight-excursion parity-filter refinement.

**Gate 2574, verified by hand via full 4×4 matrix multiplication**:
building M=J_z+hK_y explicitly in the (t,x,y,z) basis (K_y the symmetric
0y-boost generator, J_z the antisymmetric xy-rotation generator) and
multiplying out M² then M³ term-by-term gives
M³=[[0,0,h³−h,0],[0,0,1−h²,0],[h³−h,h²−1,0,0],[0,0,0,0]], which equals
(h²−1)M exactly — confirming the entry's cubic minimal-polynomial
identity M³=(h²−1)M, the algebraic fact the closed-form loop operator
P(h)=exp[−2π(J_z+hK_y)] and all three branches (elliptic/parabolic/
hyperbolic at h≶1) rest on.

**Gates 2571/2572, verified by hand for internal consistency**: the
claimed "principal pressure differences 4η_sC(U_ii−U_jj)/(9a²)" follows
immediately from the already-independently-verified (Round 775)
δT^STF=(4η_sF0/9)U^STF with F0=C/a², since U^STF_ii−U^STF_jj=U_ii−U_jj —
confirming this entry's claim is a correct restatement of previously
audited material, not a new unverified assertion.

**Gate 2576, verified by hand**: the homogeneous-FLRW connection along
any worldline is C=H·K(v) — a scalar multiple of the *same* boost
generator that builds the velocity boost B(v), so C trivially commutes
with B(v) by construction; this is the entire mechanism behind the
claimed exact cancellation (the inhomogeneous spatial-rotation Christoffel
terms present in a general metric are simply absent in homogeneous
Cartesian FLRW). Confirms the physical claim reduces to straightforward
Lie-algebra bookkeeping, not a deep new result requiring independent
derivation beyond what's stated.

**Independently re-executed all four associated scripts** — the three
deposited files (`cone2571_material_spacetime_holonomy.py`,
`cone2579_mixed_curvature_fw.py`, `cone2583_straight_excursion_fw.py`)
plus the inline script embedded in `v15.2493`'s own markdown (extracted
programmatically into `cone2575_extracted.py`) — each run fresh in an
isolated scratch directory:
- `cone2571`: all symbolic checks passed; the FLRW-loop ODE/Lorentz/cubic
  errors matched exactly (`4.8968828991746705e-11`,
  `1.0252951820888256e-09`, `1.1102230246251565e-16`), and all four
  small-loop angle proxies matched exactly. **SHA256
  `db52b7f669be9bbf8fd04b918c4e5698bee21cc47731022f6c83c80e47ad8015`
  matches exactly.**
- `cone2575` (v15.2493's inline script): all five peak-speed relative-
  rotation-angle figures in gate 2577's table matched exactly
  (0.618080°…278.078304°), the four error figures matched exactly, and
  the sample proper-clock comparison matched exactly
  (`0.074640425704248` vs `0.07463907871370731`). **The script's own
  printed SHA256, `63e63539c9a4bbf88d7579488ba3e46e66632f8194e4367da001ddcb8dadb417`,
  matches the entry's claimed hash exactly** — this entry's provenance
  checks out cleanly (unlike `v15.2486`'s).
- `cone2579`: the three synthetic controls (pure Weyl, pure flux, pure
  electric) reproduced the exact input matrices M_B and f with the
  claimed nulls; every one of the 18 quoted response/error figures at
  D=.12/.06, β=.08/.04/.02 matched exactly. **SHA256
  `c63eca62e10cc0ab39b9076a4b3e2c045fbd20954e139fa801be023c4796b3c4`
  matches exactly.**
- `cone2583`: all 243 runs' parity/electric/flat-null checks were exactly
  zero as claimed; the D=.06 combined Frobenius errors at β=.08/.04/.02
  matched exactly (`.000785060948`, `.000195852068`, `4.89372955e-05`,
  ratios ≈4 as stated); both Richardson-extrapolated errors
  (`3.4295336652970875e-08` at D=.06, `3.429675540246119e-08` at D=.12)
  matched exactly; the recovered combined-control B and flux at D=.06,
  β=.02 matched the entry's quoted values digit-for-digit; the weighted
  time-window second moment `0.03267274151216445` matched exactly.
  **SHA256 `01765e4f14114b70c237009b78f944fd2f866aec62874dde44070295a85954f7`
  matches exactly.**

**No collision, no error found.** All four entries are carefully scoped
throughout: gate 2573 explicitly distinguishes a single spacetime
Levi-Civita connection from the two independent cap-surface holonomies
of `v15.2483`, forestalling a category error; gate 2578 repeatedly warns
against subtracting non-commuting rotation generators as scalars; gate
2584's parity-filter argument (spatial inversion symmetry forcing
R_rel=I exactly, and R_rel odd in M, odd in β) is a genuine exact result
used as a design/sanity check on the synthetic controls, not an assumed
shortcut. Freshness re-check against `origin/master` immediately before
this commit: HEAD still at `262c682`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
