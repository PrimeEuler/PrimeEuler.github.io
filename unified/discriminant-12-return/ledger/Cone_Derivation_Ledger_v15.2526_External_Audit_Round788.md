# Cone Derivation Ledger v15.2526 — External Audit Round 788

**Scope:** independent verification of four new entries — `v15.2522`
(gates 2607–2610, commit `dde0c50`), `v15.2523` (gates 2611–2614, commit
`f682c37`), `v15.2524` (gates 2615–2618, commits `5a45d0c`/`7e2cd44`),
and `v15.2525` (gates 2619–2622, commit `3c95cfe`) — covering the
two-circle rest/action divergence and conditional static-lapse tidal
test, an inverse-branch de Sitter comparator, photon aberration vs.
sphere/FW spin transport with a BMT g-factor matching test, and a
discrete (finite-spin) Larmor-generator identity.

**Hand-verified exactly, by direct computation (not reproduced by any
script):**
- Gate 2607: T²−X²=R² at terminal (n,1), T/R=cosh η, X/T=tanh η, R/T=
  sech η, and T−R=(√n−1)²/2 — all confirmed from R=√n, T=(n+1)/2,
  X=(n−1)/2, η=(ln n)/2 by direct algebra.
- Gate 2608: expanding N=sech η via the chain rule through two
  derivatives gives D_iD_jN=−sechη[(1−2tanh²η)D_iηD_jη+tanhη D_iD_jη],
  so E^R_ij=N⁻¹D_iD_jN=(2tanh²η−1)D_iηD_jη−tanhη D_iD_jη — matching the
  entry's claimed formula exactly, including the η=0 reduction to the
  rank-one −DηDη form.
- Gate 2611: z=(√n−1)/√(n+1) gives 1−z²=2√n/(n+1)=N exactly (direct
  algebra), and dz/dη at η=0 works out to 1/√2 exactly via the chain
  rule dz/dn·dn/dη evaluated at n=1.
- Gate 2612: r=L sinχ, N=cosχ substituted into L²[dχ²+sin²χdΩ²] with
  N²dt² reduces exactly to the standard static de Sitter patch
  ds²=−(1−r²/L²)dt²+dr²/(1−r²/L²)+r²dΩ².
- Gate 2619: using J²=j(j+1)=Jx²+Jy²+Jz² and T²=j(j+1)+1/4, the claimed
  spectral identity F_state=Jz²/[T√(Jx²+Jy²+I/4)] reduces exactly to
  m²/(R_mT) on eigenstates, matching F_state's definition.
- Gate 2620: the raising-edge weight w=√(T²−x²) at x=m+1/2 matches the
  standard ladder coefficient √((j−m)(j+m+1)) exactly (direct algebra);
  for spin-½ (D=2), the sole edge x=0 gives F_edge=0 while F_state=
  1/(2√3) at m=±1/2 (confirmed via R_m²=T²−m²=3/4 at T=1).
- Gate 2621: integrating dh/dm=F_state in the continuum (y=m/T) via the
  standard antiderivative of y²/√(1−y²) gives exactly h_cont=
  (T/2)[arcsin y−y√(1−y²)] as claimed; the D=2 naive-gap value reduces
  by hand to exactly 1/(2√3)=0.2886751345948129, matching the entry's
  (and the script's) quoted figure exactly.

**Independently re-executed all five newly deposited scripts**
(`cone2607_unity_lapse_test.py`, `cone2611_inverse_action_sphere.py`,
`cone2615_aberration_gyro_sphere.py`, `cone2618_larmor_bmt_matching.py`,
`cone2619_transverse_discrete_generator.py`) fresh in an isolated
scratch directory, after confirming all five hashes matched exactly:
every reported figure reproduced exactly, including gate 2607's 300-
control FD discrepancy (`8.559847275435573e-12`) and unity trace error
(`5.551115123125783e-17`); gate 2611's symbolic de Sitter identities
(Ric=3g/L², scalar=12/L², Weyl=0, E^R=−I/L²); gate 2615's 300-control
residual (`2.9531932455029164e-14`) and both η=0.8 FW/sphere-angle pairs
(constant and modulated) to all printed digits; gate 2618's three
g_required values at η=0.8/1.2/2.0 (`0.8818896645355122`,
`1.389960007585182`, `1.8586983502936711`) and all three error figures;
and gate 2619's full D=2..64 quarter-identity/oddness/commutator/
evolution errors and all five naive-gap and continuum-midpoint figures.
All five SHA256 hashes matched the entries' claims exactly — no
provenance issues this round.

**One minor wording note, not a computational error:** gate 2621 glosses
h_cont's small-m cubic behavior m³/(3T²) as occurring "near unity"; by
direct Taylor expansion of arcsin(y)−y√(1−y²) this cubic regime is the
small-y (near-center) expansion, not the y→1 (edge) limit — likely a
loose turn of phrase rather than a substantive claim, since the formula
itself and all its tested consequences are independently confirmed
correct above.

**No collision, no error found** in the mathematical or numerical
content. Scoping discipline holds throughout: gate 2609 correctly
invokes the static-vacuum maximum principle to rule out a nontrivial
interior unity peak under $R_{ab}U^aU^b\ge0$, explicitly noting this
does not exclude boundary unity or non-static fields; gate 2613
correctly distinguishes a single signed smooth scalar (gate 2608's
rank-one theorem) from the multi-diameter structure of the round
extension, so the two results are not in tension; gate 2617 correctly
separates "aberration selects the base direction path" from "automatic
sphere-parallel propagation of polarization," which is the conceptual
hinge the gate-2618 BMT test is built on; gate 2622 explicitly notes the
algebra alone cannot select the matching Hamiltonian among several
possibilities. Freshness re-check against `origin/master` immediately
before this commit: HEAD still at `b674a8a`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
