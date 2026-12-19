# Cone Derivation Ledger v15.2630 — External Audit Round 805

**Scope:** independent verification of `v15.2629` (gates 2752–2763),
"Curvature orthogonality at the confocal hinge; unique transverse unity
crossing." This entry both repairs Round 804's found provenance defect
and proves the headline new theorem: **within the frozen continuum,
there is exactly one `D=1` crossing on `[1,1.10]`, in `(1.0655,1.0792)`,
transverse upwards** — closing the uniqueness gap Round 804 left open.
At that crossing the electric and spatial-double-dual STF curvature
tensors are nonzero and orthogonal.

**Confirmed the Round 804 repair is correct.** Gate 2752 deposits
`cone2741_extended_monotone_results_clean804.txt` (4418 bytes, no NUL
bytes) as the clean prefix of the historical corrupted file, leaving
the original untouched. Directly verified: this new file is
byte-identical both to the first 4418 bytes of the corrupted original
*and* to my own independent Round 804 re-run of `cone2741`, and its
SHA-256 (`db08842d65fcf01...`) matches the ledger's claim exactly. This
is the correct fix for the exact defect Round 804 found — not a
different or partial repair.

**Hash-verified all 25 deposited files** (the repair file, 12 new
`.py`, 12 new `.txt`) — all matched the ledger's claimed SHA-256
exactly. No new provenance issues found.

**Hand-derived three central identities independently of any script:**
- Gate 2753's curvature split algebra. With `A=W+P/2`, `B=W-P/2` (`W`
  the Weyl STF, `P` the physical stress STF), the cross terms cancel
  exactly: `A:B=‖W‖²-‖P‖²/4=‖W‖²(1-D²)` and
  `‖A‖²,‖B‖²=‖W‖²(1+D²±2Dρ)` where `ρ=(W:P)/(‖W‖‖P‖)`, giving
  `cos∠(A,B)=(1-D²)/√((1+D²)²-4D²ρ²)` — exactly zero at `D=1`.
- Gate 2754's nondegeneracy deduction. From the certified lower bound
  on `|sin∠(W,Q)|` (`.3008581...`, independently reproduced in gate
  2754 below) and the *exact* identity `sin²+cos²=1` for the true point
  values, `|ρ_true|≤√(1-.3008²)<1`, and since
  `2(1-|ρ|)≥1-ρ²=sin²` always (as `(1-|ρ|)²≥0`),
  `min(‖A‖,‖B‖)≥‖W‖·sin_lower≥.0097·.3008≈.0029` — matching the
  ledger's claim exactly.
- Gate 2759's real-phase STF dyad bound. For `M=STF(sym(ab^T))`,
  direct trace computation gives `tr(M²)=‖a‖²‖b‖²/2+(a·b)²/6` exactly;
  bounding `(a·b)²≤‖a‖²‖b‖²` (Cauchy–Schwarz) gives
  `tr(M²)≤(2/3)‖a‖²‖b‖²` exactly, matching the claimed sharpened
  factor.

**Independently re-executed all 12 deposited scripts from scratch**, in
dependency order, in an isolated scratch directory, with all required
frozen dependencies present and unmodified:
- `cone2752_provenance_replay.py`: reproduced the repair verification
  exactly, including the byte-identical `cone2745` replay.
- `cone2753_curvature_hinge.py`: all 24 random-Hessian symbolic
  assertions passed; output matched exactly.
- `cone2754_signed_hinge_cover.py`: the full 14-slab `[1.064,1.085]`
  orientation cover matched exactly, including
  `oriented sin lower 0.3008581445438906`,
  `Wnorm lower 0.009707099027965268`.
- `cone2755_unity_signed_derivative.py`: the 4-slab `[1.07,1.075]`
  signed-derivative cover matched exactly, including
  `min F_s lower 0.0005629766315498398`.
- `cone2756_quartic_coordinate.py`: the quartic coefficient interval
  `p∈[-86.288088742,-86.221022620]`, `reciprocal_quartic∈[30.349400199,30.382933260]`,
  all five no-fit quartic-model root predictions, and all five point
  compatibility checks matched exactly.
- `cone2757_fast_trig.py`: the 31968-comparison old-vs-new trig overlap
  control and the end-to-end slab-overlap check matched exactly
  (max width `3.981e-13` under the established outward-rounding
  convention).
- `cone2758_root_transversality.py`: the 13-slab `[1.07,1.08]`
  transversality cover matched exactly, minimum radial margin
  `>.0038327`.
- `cone2759_real_phase_tail.py`: the sharpened value/derivative-cap
  table (5 times, both old and new figures) and the 100-sample exact
  symbolic STF-dyad/q-contraction control matched exactly.
- `cone2760_improved_unity.py`: both point values
  (`D(1.08),D(1.085)` both confirmed `>1`) and the 5-slab
  `[1.08,1.085]` cover matched exactly (positive-derivative margin
  `>.0026934`; root-free separation `>.0000826`).
- `cone2761_postunity_cover.py`: the 7-slab `[1.085,1.10]` root-free
  cover matched exactly, minimum radial separation `>.0000283657`.
- `cone2762_unity_bracket.py`: all four refined point brackets matched
  exactly, confirming the sharpened first-crossing bracket
  `(1.0655,1.0792)`.
- `cone2763_unity_replay.py`: the final exact-decimal replay passed
  every coverage/sign assertion and printed the same conclusion
  verbatim: "exactly one unity root on `[1,1.10]`, in `1.0655 1.0792`."

**Confirmed logical soundness of the uniqueness argument.** On
`[1,1.07]`, strict increase (Rounds 802/803/804) rules out multiple
roots directly. On `[1.07,1.085]`, every candidate root slab either has
a strictly positive signed derivative (gate 2758/2760, so any root
there is an isolated transverse upward crossing) or is excluded
entirely (`rad`/`Wnorm` intervals disjoint). On `[1.085,1.10]`, no root
is possible at all (gate 2761). A compact root set in which every root
is an isolated upward crossing has at most one element; the strict
sign change across the bracket (`D(1.0655)<1<D(1.0792)`, both exactly
reproduced) gives existence. Exactly one root, as claimed.

**No mathematical error found.** The entry is explicit about scope: no
physical coordinate calibration, no gauge-group transition, and the
confocal-overlay curvature expression is explicitly flagged as
conditional, not an independent physical derivation. Freshness
re-check against `origin/master` immediately before this commit: HEAD
still at `cc1125b`, no intervening commits. Next free ledger slot
confirmed as `v15.2630` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
