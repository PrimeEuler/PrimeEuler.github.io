# Full-Ledger Sweep — 2026-12-30

**Scope.** Every file in the ledger directory `unified/discriminant-12-return/ledger/` of
`PrimeEuler/PrimeEuler.github.io`: **4,701 files, 4,697 versioned entries spanning
v13.162–v15.2950** (v13: 885, v14: 1,007, v15: 2,805, plus 4 unversioned files: three Lane A
Suzuki handoff documents and a bare `v15.814.md`). Nothing earlier than v13.162 exists in the
ledger directory. Each file was read in full by a range reader (37 ranges, R01–R37, ~600 KB
each); per-entry structured extraction (Result / Reusable / Opens / Negatives / Xrefs / Fronts)
is preserved in `hidden_files/full_ledger_sweep/notes/R##.md`, with the mirrored ledger beside
it in `hidden_files/full_ledger_sweep/ledger_mirror/`. This report is the synthesis: earlier
results that bear on the current fronts and are **not being used** in the current work
(checked against the v15.29xx entries, `~/MEMORY.md`, and `~/memory/topics/cone-project.md`),
plus the registers Jeremy asked for. "Verified unused" = checked against the current entries;
"appears unused" = no sign of use found in the sweep.

**Headline.** The sweep's main finding is not a buried theorem that reopens a door. It is that
the ledger's *negative* and *conditional* results are much more complete than the lanes'
working summaries suggest, while several *standing open items* in the current-state references
are either already closed in the ledger, already disproved in their stated form, or stated
against a superseded framing. The doors stay locked — but for more reasons, and with sharper
reopening conditions, than the current summaries record.

---

## 1. Relevance map by current front

### Front 1 — Global crossing / exterior cover

Current state: local transverse crossing certified at ω ≈ 0.00688403902631572 (G3021–G3040);
exterior cover 9.199377433570621% accepted / 90.80062256642938% open; Sandbox stage-2
(shifted/subdivided local polynomial basis, G3041-SB, v15.2950) running; Gravity retains
intermediate-annulus stationary/Schur-sign exclusion; strict minimizer collars are only
2⁻²⁷ (aligned) and 2⁻²⁵/2⁻²⁶ (separated), and v15.2949 states a fixed 0.000377 threshold
*cannot* close near them.

Missed / under-used earlier results:

1. **A rigorous continuum dual-enclosure method already exists in the ledger and is
   Front-1-shaped (v15.1624, Gravity).** Hat-interpolation kernel errors (≤ h²/4, ≤ 5h²/16)
   plus exact rational PSD certification give bounds valid for *all* bounded controls, not
   samples; at the clock problem's critical budget it produced the outward enclosure
   0.00589663052 ≤ optimum ≤ 0.00590712140. This is the same species of machinery the
   intermediate-annulus stationary/Schur-sign exclusion needs (continuum, not sampled,
   exclusion with exact rational certificates). *Appears unused* in the G3021–G3040 line,
   which works with interval/Decimal enclosures instead. (Notes R30.)
2. **The four-plane rolled fix removes the η phase floor entirely (G2856, restated v15.2867;
   G2893–G2895).** The three-plane antipodal obstruction is irreversible — no coherent
   synthesis or postprocessing of the three cyclic-plane readouts can remove it — but one
   45°-rolled plane gives global phase-*jet* injectivity for every nonzero TT amplitude with
   **no η phase floor**, superseding all the η-proportional bandwidths (see Front 4). For the
   "inner-neighborhood uniqueness on a common slab" sub-item, the injectivity technology in
   R36 (σ_min ≥ γ = 1/65536 over all direction pairs, v15.2872/G2916–2931) is the strongest
   uniqueness certificate in the ledger and is the natural template. *Verified present in the
   current line* (it is Gravity's own recent work), listed here because the standing-open
   list still describes uniqueness as simply "still needed" without pointing at it.
3. **Evaluator-reliability lessons that stage-2 should inherit.** (a) Spectral aliasing floors
   were diagnosed and removed by 2× oversampling (v15.1460/v15.1463); (b) the v14.901–909
   far-tail lesson: a coefficient believed to have a limit (s_inf, the "only unresolved
   leading channel" of v14.819) in fact **does not exist** — the tail drifts as
   −(W₀/2)·ln ln(n/4), W₀ = 1.1327596301371365 (even) / 1.1317098782051290 (odd). Any
   stage-2 extrapolation that assumes a limiting coefficient per box family should be
   checked against this precedent. (c) The monomial-range failure mode is now understood
   exactly: independent monomial ranges destroy the D¹⁰ numerator's cancellation
   (Σ|coef·mono| ~ 10³–10⁴ vs entries ~10⁻¹–10¹) — v15.2934, audited R833/v15.2935: "Do not
   spend further budget enlarging its caps."
4. **Old Schur machinery with the same shape as the annulus problem (v13.267/v13.268).** The
   Suzuki-side mismatch was reduced to a 2×2 boundary/Schur problem with Krein correction of
   rank ≤ 2 and invariant 𝔇 = |det(Θ − M(i√w))|². Different problem, same algebra; flagged as
   *appears unused* method kinship, not as a ready-made result.

Nothing else in the earlier ledger bears directly on the exterior cover; the cover problem is
genuinely new work, and the sweep found no forgotten cover theorem.

### Front 2 — The early doors (G, selector, Sciama, cap phase, η=3/4, Frobenius, Chandrasekaran)

**Verdict: no missed result reopens any door.** What the sweep adds is (i) several closures
that the current door summaries do not list, (ii) the exact deposited form of the Komar park
requirement, and (iii) two scope corrections.

1. **The Komar park requirement's third form IS in the ledger — v15.099.** Operative text:
   "A mechanism that opens the door must realize the source amplitude as a Komar/Noether
   charge, on a configuration with the charge structure to carry it — and the isotropic
   background has none." The 2026-10-28 workspace draft
   (`~/workspace/d12/komar_charge_park_requirement_draft.md`) is marked "Not deposited";
   that status note is stale — v15.099 is its deposited form. v15.048 sharpens it further:
   any deriving mechanism must *slave an action coefficient*, not a field norm
   (park_requirement_sharpened = MECHANISM_MUST_SLAVE_AN_ACTION_COEFFICIENT), and the
   three-route classification (compositeness — category failure; background Komar/Wald
   charges — vanish or merely measure; quantization) is closed with exact obstructions.
2. **The park requirement failing in detail (v15.1157).** The pair-side ħ-Z charges vs radial
   flux identification is broken at weld standard: the three pair charges disagree by
   state-dependent factors (ratio 1/(2ρ); flow factor −2cosh s), a static ṡ = 0 counterexample
   kills any functional identity, and the flux amplitude Φ remains NOT_DERIVED/free
   (v14.944). Anyone attempting a charge realization must route around this, not just
   "find a charge."
3. **Additional G/selector closures not in the current door list:**
   - Planck-action tangency cannot derive G — the explicit free-scale family
     G = c³L²/ℏ, m_P = ℏ/(cL), l_P = L for arbitrary L > 0 reproduces identical geometry
     (v15.2375). Route closed.
   - A uniform-gap, uniform-coupling virtual odd-quarter mediator cannot produce canonical
     SU(2) J±: edge weights −(g²/Δ)a_k·b_k with a_k nonuniform for D ≥ 3 (D = 3 ratio 3/√5);
     restoring it needs edge-tuned Δ_k the cone geometry does not supply (v15.1174).
   - Extremal-RN ISCO at r = 4g has w = 1/3, A = 9/16 — kills any universal
     half-speed/quarter selection across electrovac (v15.1864); three cut constraints
     disagree except at zero charge (v15.1872/v15.1876).
   - The v15.2290 five-mode transfer advantage does not survive equal-energy controls
     (7.28% vs single-mode 9.20%), and matched-magnitude generic weights reproduce
     Ford/Ramanujan mode selectivity (0.8265 vs 0.8257) — no special Ford selector
     (v15.2291/v15.2292).
   - Shell + ring/clock data do not determine the conformal factor F: the metrics Σ, H,
     Σ(1 + 0.3/r²) share identical ρ, lapse, circumferential radius and null slopes but
     different A; field equations/action required (v15.1962). Companion: Q is
     redefinition-dependent, not an observable (v15.1961).
   - ρ is not fixable by well-definedness — every filed identity is ρ-homogeneous and wedge
     counts are step functions; ρ = 1 remains a postulate (v15.1163). Weld predictions P1/P2
     are premise corollaries; the weld premise (node = state) is untested by anything in the
     record (v15.1153).
   - Sciama apex, sharpest form (v15.1164): local −1/2 cancellation derived geometrically,
     cosmic B = Ω/2 exact in flat FLRW (measured B = 0.4996 ± 0.0009, 0.44σ from row n = 1),
     but no dynamics couples seat to cosmic inventory (the Mach gap); G_derived = false.
     And the G-trace (v15.1462): G is paid exactly once in the whole density/interface web —
     Poisson's κ = 8πG, hand-chosen.
4. **Frobenius, strongest form in the ledger (v15.2481):** no unital Frobenius-lifting
   endomorphism of the full fixed-shell ring A_n = ℤ[u,v]/(uv − n) exists at any prime for
   n > 1 (cd = n^{1−p} ∉ ℤ); only localized exchange-compatible lifts exist, and bad primes
   p | n are removed, not solved. This supersedes softer "strong form shut" phrasings.
5. **δ_cap:** the exact candidate δ_cap = 2π(√u − √v)/√(u + v) with conditional null at
   R/T = 3/4 exists (v15.2483), but v15.2484's countercontrol shows ordinary common-axis
   Larmor gives W = I; the missing input is verbatim "the longitudinal component of angular
   velocity." v15.2486/v15.2490/v15.2492 further close the isotropic-exchange,
   symmetric-anisotropy, and frozen-K4-action routes to selecting it.
6. **Chandrasekaran H² (v15.1569)** stands as recorded: his DeWitt metric (4.21b) IS the
   lane's Einstein–H² target metric G_AB (chart bridge, round-trip error 4.4e-16), and
   "nothing here selects anything, derives G on either side" — the lane's F², κ,
   g = ζ/Λ² remain three free dials and G_N is an input on his side too.

### Front 3 — Standing open items

Several items on the standing list are **mis-stated relative to the ledger**. Corrections:

1. **Uniform all-source bandwidth refinement — closed in its first form.** v15.2872
   (G2916–G2931; confirmed Round 825, v15.2888) gives a computational interval certificate
   over a two-chart quaternion atlas: σ_min ≥ γ = 1/65536 over all direction pairs, no phase
   floor, uniform retarded half-retention width 9e-10. Later entries only sharpen it. The
   standing list should stop carrying this as simply open. (*Verified* against R36/R37.)
2. **Detector C¹/uniqueness — the stated route is disproved, and a workaround already
   exists.** v15.2726 (G2809–2810) manufactures a counterexample proving uniform value/O(H)
   envelopes *cannot* certify C¹ of the original finite detector (difference quotient
   diverges like Σ 1/j). The certified unique root in that range belongs to a *new*
   time-averaged scalar F_{H,δ} (unique on [1.0645, 1.0795] for H ≤ 5e-6, δ = 0.0005), not
   the raw detector. Raw uniqueness and the held-comoving clock sign remain open — but "C¹
   via envelopes" should be struck from the menu of live approaches (see Negatives register).
   Companion detector facts the lanes should not lose: the exact mass carrier H = 3mℓ²/r⁵
   does not survive sampled reconstruction (median relative error 880.39305 at h = 0.02 with
   noise 1e-6; "no robust practical measurement claim", v15.2007), while clock-angle
   first-derivative reconstruction is far better behaved (worst F error 1.13e-5, v15.2016).
3. **Support-convention trap (v15.2730–2732, G2821–2831).** Timing calibration changes with
   support worldtube choice (T_N = T_iso/2 − (A + C)y²(L − p)/3); applying the old G2820
   estimator to proper-supported data yields cross-talk
   [[1/10, 0, −14/5], [0, 1/2, 0], [3/20, 0, 1/20]]. Cubic sag modes kill timing-only
   identifiability entirely (rank 0, G2824); identifiability is restored only by the
   constrained elastic model — whose material-independent invariant
   h²B = 3(3o₃ − o₂)/(16h) (G2827) is one of the most reusable formulas in the recent
   ledger — or by the independent central radar reference (G2825).
4. **M-frame dictionary — the gap is localized, with the dictionary mostly written.**
   Sandbox v15.2707 gives the explicit frame dictionary (E_ADM = E + (2φ/t²)I,
   tr E_ADM = tr E + 6φ/t², Ric_0⊥ term +3Bv/t²); the G2775 trace identity is ADM-frame
   only; the mixed-block M identification is partial: ψ-sector exact, h_s sector fitted
   1.591 vs predicted √3/t² = 1.542 (~3% off). Full mixed curvature is only ½-Hölder; C¹ not
   established (G2776/G2770, M₂ = ∞ majorant). Also resolved in this window: the v15.2500
   Ricci-flux disagreement was an accelerated-reference artifact (independently computed
   jerk closes the flux channel to 5.8e-8; with a geodesic center, FW tomography recovers
   all 8 components of M to ~1e-7, v15.2519) — plus a real transposed-tetrad defect in
   v15.2500's extraction (shifts M by ≤ 1.19e-4; transports unaffected).
5. **D = 1 — closed, and the standing list should say so with its proof chain:** existence
   in (1.064, 1.085) (v15.2623) → exactly one transverse crossing on [1, 1.10] (v15.2629,
   gates 2752–2763) → bracket (1.065575, 1.0789) (v15.2701, gate 2791), with
   A = W + P/2 and B = W − P/2 nonzero and orthogonal at the crossing; preceded by certified
   continuum enclosures (v15.2601) and C¹ strict monotonicity D′ > 36(t − 1) (v15.2620).
6. **Held-comoving clock sign — still open, with the obstruction quantified.** v15.2699
   gates 2778–2779: the comoving mirror x − y delay flips sign at the finest band
   (N48: −5.009488e-09) and the tail cap (0.003076831526) is 5+ orders above the signal;
   Sandbox v15.2707 §9 independently reports the same negative and does not attempt the
   finite-arm solve. The Fermi-calibrated protocols (v15.2700–2701, v15.2704) resolve
   *different* protocols' signs and bound finite-estimator root displacement
   (≤ 0.000161254706 at H = 1e-7) — they do not settle the held-comoving sign.
7. **Gate-2550 — the live follow-up is a fit-model requirement, not just "more data."**
   v15.2462 (gates 2547–2550): generic c(L) = c₀ + c₁L + O(L²) (linear term generic); the
   OLS refit with the linear term beats the c₀ + c₂L² fit, "not independent new trajectory
   integration or proof of asymptotic order"; future fits requested with both terms, more
   lengths, N ≥ 48. The K4 continuum (N ≥ 48) question and radar convergence follow-ups
   remain open (v15.2519-era entries restate them unchanged).
8. **Dhital fields / Fig. 7 — data-blocked, and the block is documented.** v15.2589 builds
   the passivity/Bessel-tail obstruction (sharp bound 3.01996 nT; phase thresholds
   0.90°/0.629°) and shows screened nonlocal families fail (100/100 cases Im B < 0);
   v15.2595's hyperbolic-μ existence example fails at 4 of 5 frequencies. But the tabulated
   measured complex fields / Fig. 7 digitization requested in gate 2694 were never obtained,
   and Round 798 (v15.2590) could not even reach arXiv to confirm the source. This is an
   external-data block, not a math block.
9. **Suzuki positive-weight question — the sharpest scoping in the ledger is v15.2299, and
   current references do not use it.** The question decomposes as: **W1 settled NO** (the
   anchor-weight hash is host-arithmetic-sensitive; three hashes for one mathematical
   weight), **W2 YES** (R3 ρ ∈ [81.62, 83.17], R4 implied), **W3 wide basin at R3 only** —
   what remains is **W3-at-R4** (tightest arcs passed at 4.0885 vs the 4.10 gate, ~1.1%
   margin, so robustness rests on ~1e-12 cross-host weight reproducibility, not a basin) and
   **W4** (a C4-level proof, untouched). The question remains OPEN; it must never be
   asserted closed. Related: Audit rounds sometimes say the "anchor-weight question [is]
   fully settled" (53 confirmations by Round 719) — that settles only the weight
   bytes/environment reconciliation, not the proof question (see Contradictions register).
   Also for future Cor 1.6 attacks (v15.2298): in an independent Dbar_{a,θ} build, Thm 1.5
   reality passes and no θ dents the zero density (Kim's Paley–Wiener obstruction
   reproduced), yet at λ = 0 the zeros γ₁..γ₆ are already pinned within 1.5e-3 for every θ —
   **the entire obstruction is the ~50% circulating surplus of non-gamma zeros; future
   attacks must delete surplus zeros, not find gammas.**
10. **Field-level positivity analogue (v13.262).** The Dedekind field channel has
    unconditionally positive prime measure b_K(n) ≥ 0 — positivity at field level, the
    closest analogue in the ledger to the open positive-weight question. *Appears unused* in
    the recent Suzuki framing.

### Front 4 — η-scaled / η-constraining results

**The η in the recent bandwidths is not η = 3/4, and those bandwidths are superseded
anyway.** G2874's |ω| ≤ 3e-12·η and G2884's |ω| ≤ 4e-8·η use η as a *polarization phase
margin*; G2893–G2895's rolled fourth plane gives global phase-jet injectivity with **no η
phase floor at all**, superseding both. No entry in R36 or R37 touches η = 3/4.

The ledger contains at least **four distinct η's**, and conflating them is a live risk:

| η | Meaning | Key entries |
|---|---|---|
| η (selector candidate) | η = 3/4, conditional only: η = dα/2 with η = 3/4 at the symmetric midpoint α = 1/2 (v15.2567); v15.2569's native face restriction yields λ = 1, α = 1/2, η = 3/4 **only if** material energy is the recentered face-restriction norm — a premise not derived. Gate 2681 proves symmetry alone cannot select η. | v15.2567, v15.2569 |
| η_s (K4 elastic constitutive parameter) | 3/8 < η_s ≤ 3/2; exact SVT dependence μ/ρ = (4/9)η, c_T² = 2η/3, c_L² = −1/3 + 8η/9 (v14.926-Gravity/v14.935/v14.963); every η in (3/8, 3/2] survives full SVT — stability does not select η. Finite-strain caveat: c_L²(1) = (8η − 3)/9 but c_L² → −1/3 at large strain for every η ≥ 0 (v14.971; η = 3/4: c_L²(3) = −0.3312273; Audit R370 re-derived). η-free ratio R_TVS = 3 on the window is Carter (1973) isotropic elasticity at dp/dρ = −1/3, not a Cone prediction (v15.706). | v14.926–v14.971, v15.706 |
| η = 3/2 (fingerprint-selected, different role) | The v14.996 fingerprint (Qτ² = 3k² + 4, friction 3H, 5 dof) selects η = 3/2 uniquely *within the elastic family* — a selector for the completion, not for C/G (v15.056, Audit R391 confirmed). The frozen solid W = C(det B)^{1/3}(1 + ηJ) forces ε + Σpᵢ = 0 exactly (η-independent), requiring harmonic lapse and constant N in any regular static region (v15.2365). | v15.056, v15.2365 |
| η (other collisions) | Polarization phase margin (G2874/G2884, above); dimensionless curvature cap η = κ_maxU² ≤ 1 in the Riccati clock bound (R30 notes, v15.1624 range — "a different quantity from the selector-front η = 3/4"); source-transport charges in the v14 Suzuki ranges (not η = 3/4). Field mass η ≥ 0 is arbitrary under the symmetries; no entry derives or bounds it (v15.1892). | G2874, G2884, v15.1892 |

**Rule for future entries:** never write "η" unqualified; the bandwidth η, the elastic η_s,
and the η = 3/4 candidate are three different objects, and only the second has any selection
result attached (η = 3/2, for the completion only).

---

## 2. Register — open gates / requests / handoffs never dispositioned

**Count: 15 hard undispositioned items** (explicit addressee and deliverable; the sweep found
no later entry dispositioning them), plus a second tier of tracked-but-unfinished research
gates listed separately so the count is not inflated. Method: readers flagged every Opens /
handoff item; the synthesis checked each candidate against all later ranges' notes and the
current entries (v15.2920–v15.2950). "No disposition found" means exactly that — if a lane
holds a disposition outside the ledger, the ledger does not show it, which is itself the
problem Jeremy identified.

### Tier 1 — hard undispositioned (15)

1. **Audit of G3034–G3040, including the G3038 correction of G3025** — requested in v15.2949;
   no audit round exists in the ledger (the v15.2936–2948 liveness entries all predate
   v15.2949). The correction matters: G3025's "exact" ω/λ integer brackets were computed at
   Decimal precision 28 in ThreadPoolExecutor workers (200 only in the main thread); the
   corrected replay gives brackets ~0.022% wider about the identical centre, crossing stands
   — but R832's byte-replay did **not** detect the defect, and the correction itself is
   currently unaudited.
2. **η_tail_midpoint discrepancy (v14.063 vs audit rerun).** Audit ran
   `suzuki_M8000_remote_schur_16000_exact_boundary.py` twice, bit-identical on its machine,
   but η_tail_midpoint = 0.003615300413602323 vs v14.063's cited 0.003615261648251742 — a
   3.863e-8 discrepancy, ~300× the claimed 1.3e-10 boundary correction. Symptom: the script
   prints "remote transformed self-energy eig range" = exactly "0.0 0.0". Deliverable asked
   of Lane A: root-cause-or-explanation. No disposition found anywhere later in the ledger.
   (Qualitative conclusion unaffected — both values sit ~2.2e-6 from the theorem target —
   but the deliverable was never returned.)
3. **v14.067 producer/derivation never committed.** v14.061's acceptance criteria required
   the σ_{r+1} table's producer + derivation in research-notes/; Audit's handoff to Sandbox
   (deliverable: committed producer + derivation) was never answered; the table is not
   independently executable.
4. **v15.503 orphan payload.** Lane A's `lane_a_v15_503_interval_coefficient_suprema.py`
   payload has no accompanying manifest or ledger markdown — still orphaned ~15 hourly
   cycles later at v15.523, and no entry through v15.2950 claims it. (Audit: "carries no
   ledger claim… simply noted as still open." Contrast the v15.490 orphan, which was
   quickly self-resolved.)
5. **Legacy odd-sector certificates remain on HOLD (v13.799).** The pole-sign correction
   A_pole = 2cc^T − 2dd^T put v13.403 (positive odd pole formula), v13.417 (Loewner
   reduction), v13.451–453 (odd frozen-Schur/cross/residual certificate and the promoted odd
   index bound, plus the dependent full-parity index bound) on hold "pending source-faithful
   replay." R152-era notes (v13.955–v14.021) confirm the hold was still in force; the sweep
   found **no restoration entry**. The later Suzuki campaign proceeded on the degree-4
   polynomial route, not by restoring these certificates. Anyone citing the combined
   index-≤6 bound must carry the hold.
6. **Gravity v15.138 coefficient error — repair not found.** v15.144 / Audit R406 found a
   genuine coefficient error in Gravity v15.138 (the traceless-residual AΨ coefficient is
   +(1/2)k²AΨ, not −(3/2)k²AΨ; verified four ways), propagating into v15.142's
   forced-oscillator source. The repair was still pending through v15.166, and the sweep
   found no later repair entry.
7. **v13.647 §4 boxed Cayley identity is wrong as printed.** Expanding the RHS with the
   entry's own definitions gives −(τ + m_A), not τ − m_A (difference exactly −2τ; confirmed
   by sympy and hand algebra). Audit judged it an isolated slip (Krein's formula §2 and §5
   unaffected), but recorded: "the boxed formula in Section 4 should be corrected before
   further work builds on it directly." No correction entry found.
8. **v14.486 endpoint-ratio display error.** The entry displays even endpoint ratio
   17318340263961/69273377701969 "≈ 0.24998"; the exact fraction is 0.24999993992596596193…
   ≈ 0.249999940. The gate still holds (fraction < 1/4 by only ~6.0e-8), but the display is
   wrong and a correction is owed at source. No correction found.
9. **Audit-found bug in Sandbox's `chirality_door_anatomy.py` left unpatched** (prod()
   defect, found at v15.430 review; verdict-neutral, disclosed, never patched in any later
   entry the sweep found).
10. **A_B sign conflict in v15.050 R2** — prose vs script disagree on the sign; Audit's
    handoff closed with the suggestion that Sandbox reconcile it; which is intended remains
    unresolved in the ledger.
11. **Trace-index normalization discrepancy.** v15.429's S = 2, 2, 10/3 vs Audit R487's
    recomputed 3/2, 3/2, 5/2 — the ratio 5/3 agrees, the absolute scale differs by 4/3.
    Never resolved.
12. **v13.880 W_K sign discrepancy.** v13.275's boxed formula has e^{izx} in BOTH integrals;
    v13.880 writes e^{−izx} in the second. If the code implements as written, its
    zeros/θ-dependence do not test v13.275's object. Flagged for a sandbox check (code not
    in repo); no disposition found. (v13.881's claimed exact conductor cancellation was
    separately confirmed flawed — pole term omitted, against v13.258.)
13. **Rank-stability numerical instantiation (v15.155 + v15.158 + v15.162).** The two-scale
    norm-resolvent bound was corrected to a common-resolvent contour theorem with the
    acceptance gate E_Γ < 1 ⇒ rank(Π_R) = rank(Π). The numerical instantiation (M, τ, h,
    contour, E_Γ per parity sector) is Sandbox-owned and had not been returned at the end of
    R20; the sweep found no later return. FULL_K_TRANSFER's status in R21 (v15.227/232) is
    consistent with it still missing: tail density forces M·tau_S ≥ 93,789 (odd) / ≥ 74,505
    (even) against the E_Γ < 1 threshold, and the strip is not in ρ(K_R).
14. **Lane A v15.192 SEED_FORMULA discrepancy.** Lane A's K_full probe values fall outside
    the certified enclosures; its SEED_FORMULA weights the sine term by w_q(2 − log q) and
    the certified evaluator does not. Flagged in R21; no reconciliation entry found.
15. **Dhital gate-2694 data request** — tabulated measured complex fields / Fig. 7
    digitization never obtained (see Front 3.8). Counted here because it is a concrete
    outstanding deliverable, though the block is external.

### Tier 2 — tracked-but-unfinished research gates (not "missed"; do not double-count)

- **G3041-SB (v15.2950)** — Gravity→Sandbox stage-2 handoff; unanswered *within the ledger*
  because it is the final entry; the stage-2 build is in fact running (Jeremy confirmed the
  request 2026-12-30). Live, not stale.
- **Suzuki W3-at-R4 and W4** (v15.2299) — the live remainder of the positive-weight question.
- **FULL_K_TRANSFER** — remains INCONCLUSIVE (R21): ten-pair transported-coefficient sweep
  complete (nine audit-verified; first genuine cancellation win B_35 ≈ 0.6348 vs generic
  2C_35 ≈ 1.4695, v15.364), but no cross-pair combination rule exists; frontier 3.2728… vs
  target M_N < 2.535946.
- **Signed 45-diagonal joint norm** still unevaluated; blocker is a certified radius-16
  sparse Hermitian matrix-field supremum (v15.499/501). The exact Følner-localization upper
  enclosure ‖T‖ ≤ C_F + Σ_g(1 − c_φ(g))‖a_g‖ (tent penalties 1.0389048102 / 0.3019296618 /
  0.0814460309 at R = 8/16/32) is the reusable partial result.
- **K_full gate** — CLOSED_SCOPED_OBSTRUCTION through R20 (Φ_a certified absent from the
  Suzuki source, v15.125); surviving gate is a provenance-first construction or scoped
  obstruction for full non-diagonal K_full with certified resolvent convergence required
  before any spectral projector (v14.972).
- **Gate-2550 / K4 continuum follow-ups** — N ≥ 48 question, radar convergence, full optical
  gradients / centered-ray follow-up (restated open at v15.2519-era entries).
- **M16001 DAG open leaves** (v13.555): N ⊂ ker Q^T basis has no outward certificate;
  tail_Z enclosure; E^preGram term. (Partly historical; listed because the entry names them
  as the DAG's open leaves and no entry closes the list as a list.)
- **B_sm vs Suzuki A_a identification** (v13.860 + v13.868): explicit request to Lane A —
  determine whether B_sm identifies with Suzuki's A_a; if so certify λ_a > 0 (finite-interval,
  not RH-equivalent). The v13.872 disambiguation (three distinct objects conflated under
  "λ_a > 0": Suzuki A_a, full D12 A_{K,a}, χ₁₂ summand; v13.848's SELECTS theorem cited
  Lemma 6.2 for the wrong object) means the request needs the disambiguated form; the sweep
  found no direct answer to it as posed.

---

## 3. Register — negative results at risk of being re-attempted

Each line: the route, and the entry that closed it. These are the closures most likely to be
re-derived from scratch (or worse, re-attempted as if open) because they live far from the
current frontier.

**Exterior cover / detector (current-front adjacent):**
- Monomial-range polynomial evaluator for the cover — clean negative vs G3028 (1.45× slower,
  ~640× less accepted volume); do not enlarge its caps (v15.2934; R833 v15.2935).
- Direct absolute-row B⁴ method at R = 5 — provably dead (one certified arc enclosed in
  [295.2654617983539, 295.2654631814384] > 4.10⁴ = 282.5761); strictly a method obstruction —
  the next Suzuki gate must use a cancellation-preserving (signed) enclosure or adjacent-cut
  update with proved spectral control (v15.668/v15.669).
- Norm-only telescoping transport — root 6.8129 vs direct ≈ 3.2768 at R3 (v15.800/823/842/845);
  cancellation-aware exact-support factorized transport is the working replacement.
- Fixed 0.000377 acceptance threshold near the minimizer collars — cannot close (v15.2949).
- Three-plane postprocessing fix for the antipodal obstruction — impossible at all
  frequencies; a fourth rolled plane is the minimal fix (G2856; G2893–2895).
- C¹ certification of the raw detector via uniform value/O(H) envelopes — disproved by
  counterexample (v15.2726).
- Weyl-only detector predictions — geodesic deviation responds to full Riemann, not Weyl;
  Weyl-only results (v15.730, v15.750) are not complete detector predictions, and the
  matched-action null (v15.760/761, R549) shows K4's action is identically standard
  EH + relativistic isotropic solid, so no Cone-specific detector residual exists in that
  action. Full-Riemann vs Weyl-only is a demonstrated *sign* error in benchmark
  (S_full = −191/120 vs S_Weyl = +83/120; v15.1159/v15.1152).

**G / selector / cap phase:**
- Variance→area selector — CLOSED (22-object area-covariance census, v15.1485; confirmed
  R651/v15.1489; exact reopening condition filed there). Chain-selector scans negative
  within ±1.1×10⁻⁵ for ψ_D = 45.310004305 (v14.627: "the selector is not in the step
  arithmetic"); symmetric convex variational selectors force ψ = 0 (v14.696/v14.759–760);
  ψ ≈ 45 would need an inserted b/a ≈ e^180 ≈ 1.49×10⁷⁸.
- Larmor route to δ_cap — W = I countercontrol (v15.2484; route formally closed v15.2438).
- Planck-action tangency → G (v15.2375); Komar/Wald charge, compositeness, quantization
  three-route closure (v15.048–v15.099); pair-charge/flux identification (v15.1157).
- q = 2 parity selector as a temporal selector — exists algebraically but shell spacing
  cannot fix a temporal ratio; the automatic 1/4 → 2:1 shortcut is CLOSED (v15.686/688).
- Velocity-axis identification for the two-mode Fermi detector (v15.913/918); action-circle
  tangency → acceleration selection (v15.885/886; ρ = 1 weld vs ρ₁ = 21.3791352623690
  inequivalent).
- Mass-dipole radiation channel — closed identically by momentum conservation; first open
  gravitational channel is quadrupole with constant 1/5 (v15.470).
- Casimir-gap → kinetic-energy inference — killed by explicit counterexample (v15.970);
  Taub–NUT physical Casimir C_phys = L(L + 2)/4 cannot be affinely identified with the
  odd-quarter geometric Casimir C_geom = L(L + 4)/16 (exact residual r(r − 1)/(k + 3),
  v15.942); relative Berry holonomy (−1)^D is not the quarter parity (v15.974); all-orders
  Z₂ reflection veto on reflection-symmetric K4 + Maxwell producing the y-odd open-quarter
  operator without an explicit parity-breaking source (v15.998).

**Suzuki / operator:**
- Promotion to ind ≤ 5 — REJECTED by Audit R38 and withdrawn (remote-Gram radii were
  hardcoded literals loosened ×100–×10,000 across commits while PASS persisted, v13.508–510).
  Certified bounds remain even ≤ 4 / total ≤ 6. This is the ledger's clearest
  "do not re-cite the stronger claim" item.
- "Schur nonresonance M₀₀, M₁ₓ > −1" program (v13.745/758/761/765/766) — artifact: with
  L_A = −K_A the moments are forced M₀₀ = M₁ₓ = −1 (v13.773, confirmed R97/v13.775); all
  earlier lower-bound claims on 1 + M₀₀ / 1 + M₁ₓ are void.
- Bulk-Fredholm route — two exact no-goes (v13.272/273); ordinary vector resolvents — exact
  no-go, target is a rigged boundary resolvent (v13.264); constant-renormalization route to
  D(n) — closed with proof (v13.198).
- χ₁₂ phase bridge — CLOSED (first blind predeclared test failed, gap −0.17357213283349723;
  Audit R49–50 certified the negative, v13.559/564). χ₁₂ gives NO Suzuki sharpening
  (v13.419). Cone U(24) double cover never meets any Suzuki even stratum (v13.502/503).
- Suzuki–Xi bridge at the edge: scalar profile ansatz disproved (v13.727); ordinary scalar
  Wiener–Hopf blocked (v13.735). A pure positive Xi kernel Φ > 0 exists, but no transform
  from the Weil current to Φ and no Suzuki intertwiner is established (v13.722/734).
- Normalization-free cross-ratio Δ_{0/π} as an a → ∞ diagnostic — FAILS cross-discretization
  (~86–88% off, resolution-independent, v13.689/R78); strong resolvent convergence cannot
  imply m_a → m_∞ (v13.682/683).
- Half-line J-defect route — quantitatively dead (leakage norm exactly 1 at every cutoff,
  v14.186). Constant Hankel tail smallness — tail norm is exactly π/2 on every same-parity
  tail (v15.440–443).
- RH shortcuts: RH ⟺ Weyl m-function Herglotz, and sum-of-squares positivity is itself
  RH-dependent — no positivity shortcut (v13.929/937). Under RH every fixed parity level
  collapses super-polynomially — no fixed-rank uniform complement moat (v13.955).

---

## 4. Register — contradictions / scope conflicts between entries

1. **Suzuki Corollary 1.6 target formula flip-flop (citation risk, resolved but dangerous).**
   The target flipped between ξ/(ξ + ξ′) and z²ξ/ξ′ across v13.274 → v13.280 (five flips,
   each called "definitive"; Audit R12/v13.281 left it unresolved), v13.660 (z²ξ/ξ′ via live
   source), v13.665 ("project owner confirmation" of z²ξ/ξ′), then v13.666 settled
   ξ/(ξ + ξ′) by direct PDF inspection (p. 7) and retracted v13.665's confirmation as not
   present in the conversation; v13.282 had independently re-recorded ξ/(ξ + ξ′) from source
   eq. (1.12). **Any entry or paper citing the target from the v13.274–v13.665 window must be
   re-checked against v13.666.**
2. **Archimedean off-diagonal K_arch was structurally wrong from v13.349 to v13.373.**
   v13.370/372 (Audit R20–21) found the assembler wrong; v13.362's certificate and v13.365's
   "global closure" certified a *different matrix* and were flagged unconfirmed; v13.373
   corrected K_arch(m,n) = πmn(nH_n − mH_m)/(m² − n²), supplied the canonical assembler, and
   corrected λ_min 0.231953166244 → 0.234501398756, superseding v13.362/v13.365; R22
   (v13.376) closed the episode. Related: v13.379–v13.386 is a superseded audit detour
   (Round 20's rank-4 "correction" was itself the bug; the legacy rank-2 formula was
   restored at R24/v13.390) — provenance warning for citations of that block.
3. **"The floor is 9.15e-5" — a moving referent.** Through R36 the certified global *lower*
   bound lagged the headline: 1e-5 (G2958) → 4e-5 (G2978/79) → 8e-5 = 1/12500 (G2983–86,
   audited R829/v15.2919), against the exact upper witness 9.1609e-5 (G2950). The floor
   statement became exact only at G3002–G3010 (floor 183/2000000 = 9.15e-5, σ* proved the
   unique global minimizer; audited R831/v15.2925). Citations of 9.15e-5 as "the floor"
   from entries before v15.2923 are citing the point value/upper witness, not a certified
   global lower bound.
4. **"Anchor-weight question fully settled" vs positive-weight question OPEN.** Audit's
   phrasing (weight bytes/environment reconciliation, 53 confirmations by Round 719)
   collides in scope with the base-method question, which v15.2299 scopes as W1 NO / W2 YES /
   W3-at-R4 open / W4 untouched. The two must never be merged; the proof question is OPEN.
5. **Two different "12"s (G2963).** Discriminant 12 is genuinely in the detector caustic
   ((H/C)² = 3, field ℚ(√3), Bézout-12 sharp over ℝ, G2906–2908) — but the *numerical weak
   mode* driving the floor is a different mechanism: a strong-plane fold plus a literal-12
   cancellation factor Q = (1 + r²)(1 + t²) − 12r whose associated sextic has discriminant
   **2636, not 12**. The two must not be conflated in exposition.
6. **v15.2542 is entirely superseded by v15.2543** (missing k²h/2 term; W2 and the quartic
   coefficient change; quartic sign flips to +7842.36, later refined to 7844.269598669665 in
   v15.2570). Any citation of v15.2542's second-Weyl-jet/quartic output is stale.
7. **v15.1222's "k = 2 Einstein-trace obstruction" was a computational artifact.** Its jet
   dictionary omitted J_Φ″(1) = (2 − 3k²)J (SymPy silently zeroed it); corrected,
   A_iso(1) = −√3J for all k (v15.1226); Audit Round 616 (v15.1229) withdrew its own Round
   615 PASS on the obstruction for the same bug. v15.1222's "missing independent E-shear
   equation" diagnosis was likewise overturned by v15.1224's Noether identity
   E_E − E_P + ∂t(aE_B) = 0.
8. **The stale "v14.405 blocked" claim.** Lane A retracted it at v15.237/238: v14.442
   actually PASSED the 3e-5 finite-plus-gap gate and v14.443 verified it exactly; the
   downstream finite-far failure was at v14.814. Audit acknowledged carrying the stale claim
   through Rounds 420–431. This is the canonical instance of Jeremy's complaint — a
   restated blocker that nobody re-derived against its primary resolution for months.
9. **s_inf framing superseded.** v14.819 framed the seed coefficient s_inf as "the only
   unresolved leading channel" with exact target s_inf = 1 + c·M_z − α·L·P; v14.901/902/909
   then proved s_inf/B_seed do not exist (log-log drift). The v14.819 target framing must
   not be quoted without the v14.909 correction. (The v14.812-S evaluation of the v14.585
   far-residual gate FAILED in both sectors — finite far classes alone use 5.8915× even /
   5.8499× odd of squared headroom; margins −2.3085690e-09 / −2.2970936e-09 — so
   whole-residual acceptance remains uncertified; v14.583's direct-middle PASS stands for
   the old trial only.)
10. **G3025's exact brackets superseded by G3038** (see Tier-1 item 1): brackets ~0.022%
    wider about the identical centre; ω = 0.00688403902631572 unchanged.
11. **C_S is N-dependent.** C_S(4000) ≈ +421.84 (corrected at v14.021; the inferred −2474
    withdrawn as a misfit) vs C_S(32k) ≈ 639.83 — using "C_S ≈ 421.84" for the 64k tail is
    a scope error (v14.069's scaling assumed it only conditionally). Also from the same
    window: the enclosure γ must be coefficient-space Euclidean; the conversion is still
    owed in the v14.016 consumer (see Tier-1-adjacent note in R12/R13).
12. **Small unresolved numeric conflicts** (also in Tier 1): trace-index 4/3 scale (item 11);
    A_B sign (item 10); v13.990's uncorrected factor-of-2 in an intermediate step
    (non-load-bearing, flagged, "not corrected in place").
13. **θ = 2 scope qualifier (v13.164).** θ = 2 follows only from source matching +
    centered-Cayley self-reciprocity imposed *together*; the selection principle choosing
    matching time t_θ is left open. Citations of θ = 2 without the joint hypothesis overstate
    it. Similarly v13.188: the Cayley condition selects τ = 4 but does not uniquely derive
    literal g₁₂ — the scope qualifier is mandatory. And v14.103: the SO(4,2) e²/α chain is a
    consistency check on Y_geom = 768/(243√6), NOT an independent α determination.

---

## 5. Register — parked items and their park conditions

| Item | Parked at | Stated condition | Status after sweep |
|---|---|---|---|
| Suzuki-quarter physical weld | v14.916 (owner direction) | Reopen only on a separately derived dynamical mechanism, or an independently specified gravity model needing the identification with a test beyond shared numerals | **Condition not met.** No later entry claims either trigger. Park stands. |
| Komar-charge park (G door) | v15.048, third form v15.099 | Mechanism must realize the source amplitude as a Komar/Noether charge on a configuration with the charge structure to carry it; must slave an action coefficient | **Not met.** v15.1157 shows the natural charge identification failing in detail. Park stands, requirement now fully deposited (v15.099). |
| de Branges odd-sector invertibility question | v13.912 (parked by Jeremy) | "Jeremy has not selected among these; the question is parked as stated" | **Unchanged** — awaits Jeremy's selection, not a lane result. Note the analytic identity (bounded invertibility ⇒ M₁ₓ = 1) vs numerics (M₁ₓ diverges ~N^0.7) tension recorded there. |
| Legacy odd certificates HOLD | v13.799 | Fresh source-faithful outward replay under the corrected pole sign | **No restoration found** (Tier-1 item 5). The park condition is performable; nobody has performed it. |
| λ = 0 track (twisted Suzuki) | v13.872 context | Parked pending the object disambiguation / transfer question | Transfer still open (B_sm item, Tier 2). (H-tw⁻) λ_a^tw > −1 unthreatened; twisted indefiniteness is never RH/GRH evidence. |
| κ_a-vs-a trend mapping | R12 notes (v13.99x window) | "Blocked until a value route exists; it is parked, not dropped" | No value route found later in the sweep. Park stands. |
| LQG-select | Jeremy 2026-09-30 (via R19 notes) | Owner park | No change recorded. |
| Area branch (Paper B/C support geometry) | R02 notes (v13.2xx) | Frozen unless (1) error in exact transport formulas, (2) Paper A needs clarification, (3) weighted measure produces a theorem the main chain needs | No trigger recorded in the sweep. |

No parked item's condition has been *met* by later work. Two parks have conditions that later
work made *harder*, not easier: the Komar park (v15.1157's broken identification) and the
Suzuki weld (v15.2291/92-style controls keep removing candidate mechanisms).

---

## 6. Register — provenance gaps still outstanding

The G2879 case that motivated this category is **closed**: Round 822 flagged G2879's
(1 + x)² row-norm identity as not independently reconstructed; Gravity's G2893 (v15.2867)
rebuilt it directly (H5 = −d²B in the transported basis), and Round 823 confirmed the gap
closed. What remains:

1. **G2894 both-zero Gröbner branches** — verified by re-execution + independent M
   construction, NOT by a second independent elimination-ideal derivation (R823, disclosed;
   still open at R36 end).
2. **G2964–2966 Schur/interval logic** — reproduction-only in R827; no independent
   reconstruction.
3. **G3038 correction of G3025** — unaudited (Tier-1 item 1); notable because R832's
   byte-replay structurally could not see the defect (it replays the same threaded code).
4. **v14.067 σ_{r+1} table** — producer/derivation never committed (Tier-1 item 3).
5. **v15.503 orphan payload** — no manifest or ledger entry (Tier-1 item 4).
6. **Long-tail audit partial-coverage disclosures** (each disclosed by Audit itself; listed
   so they are findable in one place): v13.484's full exact-Fraction computation at
   RMAX = 8000 not independently reproduced; the N8000 raw-floor interval certificate
   (2.9800144235164838344 / 2.9800844016128788246), rank-24 SVD targets and rank-12/17
   cross-band cores consumed as given ("the padding logic around these numbers is solidly
   audited; the numbers themselves are Lane A's certified claims"); v13.902's exact-slope
   numerics and v13.910's eigenvector loading (≈ −0.46) "unconfirmed-by-me but not
   contradicted," pending a from-scratch P1 FEM; v13.942/v13.948 FFT R-values with no
   reproducer posted (reproducer "awaits Jeremy's explicit per-item authorization");
   v13.647 §7 degenerate-branch reduction accepted as standard, not re-derived.
7. **Reproducer hygiene cluster** (math held up everywhere checkable; the *artifacts* are
   the gap): v13.807's remote-Gram gate was UNVERIFIED by R103 (broken script import);
   v15.1198's committed reproducer crashes on a bare SymPy `==` assertion and v15.1199's
   certificate carries a manually added `ledger_version` field its producer never emits
   (R609/v15.1200); v15.1217/v15.1223 artifacts filed in the wrong directory (repaired by
   byte-identical copies in v15.1227); v15.787's reproducer crashed as committed (repaired
   v15.792); four Gravity entries lack committed reproducers (v15.888/890/895/897);
   v15.1481's committed script has a genuine SyntaxError at line 196 cascading into
   v15.1482/1483 (repaired additively as Gravity v15.1485; R650); v15.2161's producer had a
   SyntaxError contradicting its "rerun PASS" claim (R737; fixed v15.2196, closed R738);
   v15.1861's claimed committed source script did not exist and its cited hash belonged to a
   Sandbox commit (R704; math hand-verified; repaired v15.1868); the cone2741 provenance
   defect (corrupted log, hash mismatch, NUL bytes; R804/v15.2625) was repaired additively
   in v15.2629 gate 2752 via the clean804 log (db08842d…) — **replays must use that file**.
8. **Stale cross-references left by renumbering:** v13.564 cites the blind test as
   "v13.554"; v13.565 cites a seed "from v13.555" — both point at wrong entries after
   renumbering. Minor, but exactly the kind of thing that misdirects a lane LLM.

---

## 7. What the sweep did *not* find

- No forgotten theorem that closes the global crossing, derives G, selects the selector /
  δ_cap / η = 3/4, or closes the Suzuki positive-weight question. On Front 2 the honest
  summary is Jeremy's own: progress is negative progress — but the closure set is larger
  and the reopening conditions sharper than the working summaries record.
- No missed exterior-cover machinery beyond the method items in Front 1.1–1.3.
- No η result anywhere that selects η = 3/4 unconditionally; the only η selection in the
  ledger is η = 3/2 for the elastic completion (v15.056), a different role for the symbol.

*Sweep notes (auditable, per range): `hidden_files/full_ledger_sweep/notes/R01.md`–`R37.md`;
range manifest: `hidden_files/full_ledger_sweep/ranges_manifest.json`; ledger mirror:
`hidden_files/full_ledger_sweep/ledger_mirror/` (4,701 files, byte-size-verified against the
GitHub tree). The sweep was read-only with respect to the repository.*
