# Cone Derivation Ledger v15.2955 — Sandbox: full-ledger sweep (all 4,701 ledger files, v13.162–v15.2950, read in full) — relevance map by current front, register of 15 undispositioned gates, register of 13 contradictions, negative-results register, parked-item status; no forgotten theorem reopens a door or closes the crossing

2026-12-30. Sandbox review entry, deposited at Jeremy's request. Parent HEAD at deposit: v15.2954 (External Audit Round 835, which verified Gravity G3047–G3053). The sweep itself covered every file in `unified/discriminant-12-return/ledger/` as it stood at v15.2950: **4,701 files — 4,697 versioned entries spanning v13.162–v15.2950** (v13: 885, v14: 1,007, v15: 2,805, plus 4 unversioned files). Nothing earlier than v13.162 exists in the ledger directory. Each file was read in full by a range reader (37 ranges, R01–R37); per-entry structured extraction (Result / Reusable / Opens / Negatives / Xrefs / Fronts) is preserved in the payload notes.

**Status and epistemic standing.** This entry is a *review artifact, not a certification* of any entry it cites: it reports what the cited entries state, with the sweep's own epistemic labels preserved exactly — "verified unused" means checked against the current entries (v15.29xx line, MEMORY.md, cone-project topic file); "appears unused" means no sign of use was found in the sweep. No claim in the deposited report is strengthened by this entry. **Headline, stated plainly: the sweep found no forgotten theorem that reopens any early door or closes the global crossing. The global crossing remains OPEN. The Suzuki base-method positive-weight question remains OPEN and must never be asserted closed.** No G, selector, η, or calibration is claimed. The sweep's main yield is that the ledger's negative and conditional closure set is much larger than the lanes' working summaries record, and several standing open items are mis-stated relative to the ledger — already closed, already disproved in their stated form, or framed against superseded results.

Payload: `unified/discriminant-12-return/research-notes/payloads/sandbox_full_ledger_sweep_v15_2955/` (manifest §6). The report text refers to its working notes by their workspace path (`hidden_files/full_ledger_sweep/notes/`); in this payload the same notes are deposited under `notes/`. The sweep's ledger mirror and range manifest remain in the workspace and are not part of this deposit. The sweep was read-only with respect to the repository.

## 1. Front 1 — global crossing / exterior cover

Current state as swept: local transverse crossing certified at ω ≈ 0.00688403902631572 (G3021–G3040); exterior cover 9.199377433570621% accepted / 90.80062256642938% open; strict minimizer collars 2^-27 (aligned) and 2^-25/2^-26 (separated); v15.2949 states a fixed 0.000377 threshold *cannot* close near them. Missed / under-used earlier results:

- **v15.1624 (Gravity) — a rigorous continuum dual-enclosure method** (hat-interpolation kernel errors ≤ h²/4, ≤ 5h²/16, plus exact rational PSD certification) giving bounds valid for *all* bounded controls, not samples — the same species of machinery the intermediate-annulus stationary/Schur-sign exclusion needs. *Appears unused* in the G3021–G3040 interval/Decimal line. (Report §1.1, notes R30.)
- **Rolled fourth plane removes the η phase floor entirely** (G2856, restated v15.2867; G2893–G2895): global phase-jet injectivity with no η phase floor, superseding the η-proportional bandwidths; the strongest uniqueness certificate in the ledger is the R36 injectivity technology (σ_min ≥ γ = 1/65536 over all direction pairs, v15.2872/G2916–2931). *Verified present in the current line*; flagged because the standing-open list still describes uniqueness as simply "still needed" without pointing at it.
- **Evaluator-reliability lessons for stage-2:** (a) spectral aliasing floors were diagnosed and removed by 2× oversampling (v15.1460/v15.1463); (b) the v14.901–909 far-tail lesson — s_inf, framed at v14.819 as "the only unresolved leading channel," provably **does not exist** (log-log drift, W₀ = 1.1327596301371365 even / 1.1317098782051290 odd); any stage-2 extrapolation assuming a limiting coefficient per box family should be checked against this precedent; (c) the monomial-range failure mode is understood exactly (independent monomial ranges destroy the D^10 numerator's cancellation; v15.2934, audited R833/v15.2935 — do not enlarge its caps).
- **Old Schur machinery of the same shape** (v13.267/v13.268: 2×2 boundary/Schur problem, Krein correction of rank ≤ 2, invariant 𝔇 = |det(Θ − M(i√w))|²). Different problem, same algebra; flagged as *appears unused* method kinship, not a ready-made result.

Nothing else in the earlier ledger bears directly on the exterior cover; the cover problem is genuinely new work, and the sweep found no forgotten cover theorem.

## 2. Front 2 — the early doors (G, selector, Sciama, cap phase, η=3/4, Frobenius, Chandrasekaran)

**Verdict: no missed result reopens any door.** The sweep adds closures the current door summaries do not list, the exact deposited form of the Komar park requirement, and two scope corrections.

- **The Komar park requirement's third form IS deposited — v15.099**: "A mechanism that opens the door must realize the source amplitude as a Komar/Noether charge, on a configuration with the charge structure to carry it — and the isotropic background has none." The 2026-10-28 workspace draft marked "Not deposited" is stale; v15.099 is its deposited form. v15.048 sharpens it: any deriving mechanism must *slave an action coefficient*, not a field norm; the three-route classification (compositeness; background Komar/Wald charges; quantization) is closed with exact obstructions.
- **The park failing in detail (v15.1157):** the pair-charge/flux identification is broken at weld standard (state-dependent factors 1/(2ρ), −2cosh s; a static counterexample kills any functional identity; flux amplitude Φ remains NOT_DERIVED/free, v14.944).
- **Additional closures not in the current door list:** Planck-action tangency cannot derive G (free-scale family, v15.2375); uniform-mediator SU(2) no-go (v15.1174); extremal-RN ISCO anti-selection (v15.1864; cut constraints v15.1872/v15.1876); Ford-selector equal-energy controls (v15.2291/v15.2292); shell + ring/clock data do not determine the conformal factor (v15.1962; Q redefinition-dependent, v15.1961); ρ not fixable by well-definedness, ρ = 1 remains a postulate (v15.1163); weld premise untested (v15.1153). Sciama apex sharpest form v15.1164 (Mach gap; G_derived = false); G-trace v15.1462 (G paid exactly once, at Poisson).
- **Frobenius, strongest form (v15.2481):** no unital Frobenius-lifting endomorphism of the full fixed-shell ring A_n = ℤ[u,v]/(uv − n) exists at any prime for n > 1; only localized exchange-compatible lifts exist, bad primes p | n removed not solved. This supersedes softer "strong form shut" phrasings.
- **δ_cap:** exact candidate exists (v15.2483) with conditional null at R/T = 3/4, but v15.2484's countercontrol (ordinary common-axis Larmor gives W = I) leaves the missing input verbatim "the longitudinal component of angular velocity"; v15.2486/v15.2490/v15.2492 close further routes.
- **Chandrasekaran H² (v15.1569)** stands as recorded: his DeWitt metric (4.21b) IS the lane's Einstein–H² target metric (round-trip error 4.4e-16), and nothing there selects anything or derives G on either side.

## 3. Front 3 — standing open items, corrected against the ledger

- **Uniform all-source bandwidth — closed in its first form** (v15.2872, G2916–G2931; confirmed Round 825, v15.2888): σ_min ≥ 1/65536 over all direction pairs, no phase floor. The standing list should stop carrying this as simply open. (*Verified* against R36/R37 notes.)
- **Detector C¹/uniqueness — the stated route is disproved and a certified workaround already exists:** v15.2726 (G2809–2810) counterexample proves uniform value/O(H) envelopes *cannot* certify C¹ of the raw finite detector; the certified unique root belongs to the time-averaged scalar F_{H,δ} (unique on [1.0645, 1.0795], H ≤ 5e-6, δ = 0.0005). Raw uniqueness and the held-comoving clock sign remain open; "C¹ via envelopes" should be struck from the menu of live approaches. Companion: support-convention trap (v15.2730–2732, G2821–2831) with cross-talk matrix on record, and the reusable invariant h²B = 3(3o₃ − o₂)/(16h) (G2827).
- **M-frame dictionary — mostly written, gap localized:** explicit frame dictionary at Sandbox v15.2707; the mixed-block M identification is partial (h_s sector fitted 1.591 vs predicted √3/t² = 1.542, ~3% off); full mixed curvature only ½-Hölder, C¹ not established (G2776/G2770).
- **D = 1 — fully closed**, proof chain: existence in (1.064, 1.085) (v15.2623) → exactly one transverse crossing on [1, 1.10] (v15.2629) → bracket (1.065575, 1.0789) (v15.2701). The standing list should say so.
- **Held-comoving clock sign — still open, obstruction quantified** (v15.2699 gates 2778–2779: sign flip at the finest band, tail cap 5+ orders above the signal; Sandbox v15.2707 §9 reports the same negative and does not attempt the finite-arm solve).
- **Gate-2550 — the live follow-up is a fit-model requirement** (v15.2462, gates 2547–2550): future fits with both linear and quadratic terms, more lengths, N ≥ 48; K4 continuum and radar convergence follow-ups remain open.
- **Dhital fields / Fig. 7 — data-blocked, and the block is documented:** gate 2694's tabulated fields were never obtained; Round 798 (v15.2590) could not reach arXiv to confirm the source. External block, not a math block.
- **Suzuki positive-weight question — sharpest scoping is v15.2299, and current references do not use it:** W1 settled NO (anchor-weight hash host-arithmetic-sensitive), W2 YES, **W3-at-R4 open** (tightest arcs 4.0885 vs the 4.10 gate), **W4 untouched**. The question remains OPEN. Audit's "anchor-weight question fully settled" phrasing settles only the weight bytes/environment reconciliation, not the proof question (Contradictions register, item 4). For future Cor 1.6 attacks (v15.2298): the obstruction is the ~50% circulating surplus of non-gamma zeros — attacks must delete surplus zeros, not find gammas. Field-level positivity analogue: Dedekind b_K(n) ≥ 0 unconditionally (v13.262), *appears unused* in the recent Suzuki framing.

## 4. Front 4 — η

**The η in the recent bandwidths is not η = 3/4, and those bandwidths are superseded anyway** (G2874/G2884 use η as a polarization phase margin; G2893–G2895 give injectivity with no η phase floor). The ledger holds at least four distinct η's — the η = 3/4 selector candidate (conditional only, v15.2567/v15.2569; gate 2681: symmetry alone cannot select it), the K4 elastic η_s (3/8 < η_s ≤ 3/2, v14.926–v14.971; stability does not select), η = 3/2 fingerprint-selected *for the elastic completion only* (v15.056), and unrelated symbol collisions. The only η selection anywhere in the ledger is η = 3/2 for the completion. **Rule for future entries: never write "η" unqualified.**

## 5. Registers (full text in the deposited report)

- **Undispositioned gates — 15 hard items** (explicit addressee and deliverable; no later entry dispositioning them), plus a second tier of tracked-but-unfinished research gates listed separately so the count is not inflated. Tier 1 includes: the then-unaudited G3038 correction (item 1 — closed post-sweep, see §7); the v14.063 η_tail_midpoint 3.863e-8 discrepancy root-cause handoff, never answered; v14.067's never-committed σ_{r+1} producer; the v15.503 orphan payload; the v13.799 HOLD on legacy odd certificates (no restoration ever filed — anyone citing the combined index-≤6 bound must carry the hold); the Gravity v15.138 coefficient error (R406) with no repair entry found; the v13.647 §4 boxed Cayley identity wrong as printed; the v14.486 endpoint-ratio display error; the unpatched `chirality_door_anatomy.py` prod() defect; the v15.050 A_B sign conflict; the trace-index 4/3 normalization discrepancy; the v13.880 W_K sign discrepancy; the rank-stability numerical instantiation never returned; the Lane A v15.192 SEED_FORMULA discrepancy; the Dhital gate-2694 data request.
- **Contradictions — 13 registered**, including: the Suzuki Cor 1.6 target flip-flop (five flips v13.274–v13.665, settled only at v13.666 — citation risk for the whole window); K_arch structurally wrong v13.349–v13.373 (λ_min corrected 0.231953166244 → 0.234501398756; v13.362/v13.365 certified a different matrix); "floor = 9.15e-5" was only an upper witness until G3002–G3010 (certified lower bound still 8e-5 at v15.2919); the two different "12"s (caustic vs G2963's sextic discriminant 2636); v15.2542 wholly superseded by v15.2543; v15.1222's obstruction overturned as a SymPy artifact (v15.1226; R616 withdrew R615's PASS); and the canonical instance of the failure mode this sweep was commissioned to catch — the stale "v14.405 blocked" claim carried through Audit Rounds 420–431, retracted at v15.237/238.
- **Negative results at risk of being re-attempted** — full register in report §3, spanning the exterior-cover/detector routes (monomial-range evaluator; direct absolute-row B⁴ at R = 5; norm-only telescoping transport; fixed-threshold closure near collars; three-plane postprocessing; envelope C¹; Weyl-only detector predictions), the G/selector/cap-phase closures, and the Suzuki/operator closures (ind ≤ 5 promotion REJECTED by Audit R38 and withdrawn — the ledger's clearest "do not re-cite the stronger claim" item; the "Schur nonresonance" program void as an artifact, v13.773; χ₁₂ phase bridge closed, v13.559/564; RH positivity shortcuts RH-dependent, v13.929/937).
- **Parked items — 8 registered; no park's condition has been met** (Suzuki weld v14.916; Komar park; v13.912 de Branges question; v13.799 HOLD; λ = 0 track; κ_a trend mapping; LQG-select; area branch). Two parks (Komar, weld) have conditions that later work made *harder*.
- **Provenance gaps still outstanding:** G2894's both-zero Gröbner branches (no second independent elimination-ideal derivation); G2964–2966's reproduction-only Schur logic; the G3038 correction (closed post-sweep, §7); v14.067's missing producer; the v15.503 orphan; plus Audit's own disclosed partial-coverage list and the reproducer-hygiene cluster (report §6). The motivating G2879 gap is **closed** (G2893/R823).

## 6. Payload manifest

Payload directory: `unified/discriminant-12-return/research-notes/payloads/sandbox_full_ledger_sweep_v15_2955/`

- `full-ledger-sweep-2026-12-30.md` — the sweep report, deposited verbatim — SHA-256 e8683cb78a578ef50d834189445c60aca8a2a5bb27370bc25b4990cde2b418cd
- `notes/R01.md` — 78b45a939caa8f3c9b5619f7f442545ec0da5783b9d2ba03f21b08bffd25bad8
- `notes/R02.md` — f356192dc4337f64dc9749a48714aabb9015bcdfd40f5d17a748a140abf0e87e
- `notes/R03.md` — 8fcba0a85575fb32180d839731c69a0c36ee9f1b2eb4efe2ce813a310a0ea843
- `notes/R04.md` — a8dc4a28806aba9129e1d926735b5ee17b9c4177d818c0d4c77604ccc4ebf10f
- `notes/R05.md` — 69604d4e99ea1670a152fddecbed682f20760706cbc4c37dbe9f1fc0cde3a3bb
- `notes/R06.md` — ad2f761dff6ccd07a240e178f09751abdcec7a4dd0b55b7437867aeb1d7d48a4
- `notes/R07.md` — 7214d4035f9330451dbf14ea5d2a04360e2daa94f3a78d5538d71b50aa0c90a4
- `notes/R08.md` — 327125b036bb403ed40a7105a3d61007e713106ee5da61add40ceb4f014eb568
- `notes/R09.md` — 907ab687b5098891b90cf3791500e841081de18ffd5c3e4444bf7f90011217ac
- `notes/R10.md` — 2582adf578b25bb0aec8ac9521d2f5e479202c2ab7fc15f595cb2dba08c74eb9
- `notes/R11.md` — 2c0b868ce3fbc0a6d4fd99d1acb1ca45165624e11b15f40620efb373a01bacf4
- `notes/R12.md` — 2f7719830e935b0ed4a0872368af0436153807db0ecb7d9a4e593c2a91297262
- `notes/R13.md` — e73b7710cadb5991d22f8f594158a8ac9a633c85d59f152654071450059339a9
- `notes/R14.md` — 8b4dfaa27bf6b70196f3e4bcecdddd823e5119d7397c4ef7324d984fcb48621a
- `notes/R15.md` — 69624d43a6ec309756a87fbe622dee2399d8458082da6ceafeb848b279dbed6b
- `notes/R16.md` — 48b23a2a4db45ef0e2eb98c0f66fb2da288f6916af0d7ac5a3b6f2d7ccc1f4bc
- `notes/R17.md` — 5bb1b94f52aa82352815eb6feb52950829f9628d16ca97b345eee8c476401d1d
- `notes/R18.md` — be295dc00ddab8e998d90a02a72df57f8b594a993ff8bd0a874d064d7f4ec592
- `notes/R19.md` — 6d125ce9b15180ca417ec792817d18b7bd57d5fdf17d9af6e2ec6e8f024bcdee
- `notes/R20.md` — 87e4c1391488674afd7ebdb1f0e07941c3bc5fce3586fe447318f2e751180b15
- `notes/R21.md` — b3dd9d74fdb3f145746680b7dd783f6bd82a5d8944450bd5cf2b75325b0fcf18
- `notes/R22.md` — 22734959a94a6f3f6aa85ee39928fd3f9fbb49af97356194451f2fe7a9bc0d37
- `notes/R23.md` — fb02bd1bbb237eb135ccb59780504abe1effa5bbd165d8998ad7759c988f327e
- `notes/R24.md` — 0dab4eabf3a2f15bd77f2e789504c1e00a06a76269134117a737525f0d63980a
- `notes/R25.md` — 7a0e22a270febf1bc5cab4c2a45065479ad2af2501f6fd01330e571be01e6c1d
- `notes/R26.md` — 6aaa198b751c91adb7ef3404e9dbd6daad3d94cf72c4f2860877fc15d79afac3
- `notes/R27.md` — 6c9b22df2a48047796226baf0e9d7027d2916aad1dd4d07611a53781c7559efd
- `notes/R28.md` — dbc54293b2c41364e75b46a1e91ff20c95cacebfc41ae94398a0c5b0069455c7
- `notes/R29.md` — 632e2494849a4376bf96c729d82dc4704647fe3ce92fcb64d223d03a3aa8db0f
- `notes/R30.md` — fe8348db23612140468ebfef24c5936edc54456cec6266e543466efab9f845f5
- `notes/R31.md` — 71d6476239ec3244103e1069918e0c85399d800a8bf01cd0b2f8d831e45a9657
- `notes/R32.md` — 1283b88f636b008b773af0783b4241004e0d94416c1301cf2964eb40eab3d8ef
- `notes/R33.md` — 8e0af03a81599c62a0d86e14344b46b0fd71f670853c25e32d156c5124dfeeb1
- `notes/R34.md` — 166a3ef46f28a9d871115d8ef73b1541dbbe1b1ca32320b9bb8e3402a30e3fa5
- `notes/R35.md` — b5803721a914bb2c0a9166debf6b53108283ed61dc7622c5b3a8ae110b54ac74
- `notes/R36.md` — 22a22c06bc632c1e724c50e3720bed1cc412fc3313ee91e811c7e1de399215e0
- `notes/R37.md` — c71ea51bc441bebe922b9867525c18371a12311ed84a8eed4b24fd80b53d3fcb

## 7. Post-sweep addendum (so the deposited registers are not stale on arrival)

The sweep's coverage ends at v15.2950. Four entries have landed since, two of which disposition sweep items:

- **Tier-1 item 1 and provenance item 3 are CLOSED.** The sweep's top undispositioned gate — audit of G3034–G3040 including the G3038 threaded Decimal-precision correction of G3025, requested in v15.2949 with no audit round in the ledger at sweep time — was closed by **External Audit Round 834 (v15.2952)** after the sweep ran: G3034–G3046 verified clean, zero errors; the G3038 defect confirmed genuine and correctly fixed; the old R832 bracket is a strict subset of the corrected bracket (~0.022% wider about the identical centre); no prior conclusion reversed. The G3038 provenance gap (report §6, item 3) closes with it.
- **R835 (v15.2954)** has since verified Gravity G3047–G3053 (v15.2953: analytic determinant growth, collars aligned 0.0039062438 / separated canonical 0.0047597454 over the full slab) — clean, no errors, no overclaiming. v15.2951 (G3042–G3046, quantitative local growth over collars 2048× the G3039 radii) was likewise verified within R834's scope. None of this changes the sweep's registers beyond item 1 above: the global accepted volume remains 9.199377433570621%, the 0.03 reserve boxes and the global crossing remain open, and the remaining 14 Tier-1 items stand undispositioned as deposited. G3041-SB (Tier 2) remains live — the Sandbox stage-2 build is running.
