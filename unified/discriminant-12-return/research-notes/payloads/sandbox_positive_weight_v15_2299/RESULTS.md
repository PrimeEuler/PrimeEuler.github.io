# Positive-weight question — scoping and R3 probes: RESULTS (governing wording)

**Run:** `20261209-positive-weight-scope` (Sandbox, 2026-12-09). Run 2 of
the five-run program Jeremy authorized. Sources read first: ledger
v15.800 (R3 norm-transport obstruction), v15.842 (R4 streamed scaling),
the Lane A continuation handoff (Audit's phrasing: "separate base-method
positive-weight validity question in v15.800/842"), the R4 campaign
record, and the frozen v15.800 reproducer (imported unmodified for all
probes).

## The question, in its exact form

The base method certifies arc x by the weighted row-sum bound
|| |B_x^4| ||_w < 4.10^4 = 282.5761, where w is the **one-update weight**
w = |B_anchor^4|·1 (max-normalized) generated once at the anchor arc —
R3: arc 1543 (x = 1), weight SHA-256
`b104024d01727dff5acf95909653d161266ea67230a4a7ac3e9fbd351244ef47`,
condition 19.210785; R4: arc 4009, frozen weight
`466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`,
sandbox-host regeneration
`59fd5af1cf52fbcc1b52bf1921b3589a444e6be28ec4868243cc18ea8c397c7e`.
The open question carried since v15.800/842, through Audit R704 and
every R4 campaign entry: **does the validity of the certification
require that specific frozen anchor weight?**

## Decomposition — what "requires" can mean, and what resolution takes

By Collatz–Wielandt, for nonnegative A = |B_x^4| and any positive w,
rho(A) ≤ ||A||_w, and inf_w ||A||_w = rho(A), attained at the Perron
vector. The single question splits into four:

- **W1 (bit-exactness).** Must the weight be the exact frozen bit
  pattern (the hash)? Resolution: empirical — compare independent
  regenerations and their certificates.
- **W2 (existence per arc).** Does a certifying positive weight exist
  for each arc at all? Equivalent to rho(|B_x^4|) < 282.5761 per arc.
  Note the campaign's R4 certificates already imply W2 at R4:
  rho ≤ the certified bound < target at all 8,019 arcs.
- **W3 (weight-choice sensitivity).** How far can the weight move
  before certificates fail? A measurement per radius; interacts with
  the margin structure (at R4 the campaign's tightest arcs, ~1510–1514,
  passed with fourth root 4.0885 vs the 4.10 gate — a ~1.1% margin).
- **W4 (the rule, and other radii).** Does the one-update generation
  rule provably produce a certifying weight wherever applied — other
  anchors, R16? A guarantee would need either a uniform spectral bound
  rho < target over the family (C4-level; a proof, not a computation)
  or a theorem about the update dynamics. Empirics cannot close W4.

A full resolution of the ledgered question = W1–W3 measured at the
radius in question plus W4 proved. This run settles W1, settles W2/W3
at R3 by measurement, and states W3-at-R4 and W4 exactly. **The
question is NOT closed by this run.**

## Findings [N]

**(W1) Bit-exactness is not required — third regeneration.** The frozen
v15.800 code on this host regenerates the R3 anchor weight with
SHA-256 `d797b9a6667cf39637cec8d8943a48d31f07aa156a24abfa18d465c6f028f127`
≠ ledgered `b104024d…`, while the weight condition (19.210785) and the
bounds (anchor 96.6316, neighbours 115.2971) reproduce v15.800's
outward values to all printed digits. With the R4 pair (frozen
466af764… vs host 59fd5af1…, the latter certifying all 8,019 arcs),
the record now holds three hashes for mathematically one weight: the
hash is host-arithmetic-sensitive; the certificate is not. **W1: NO.**

**(W2, R3) Existence is structural, not weight-specific.**
rho(|B^4|): anchor 81.6235, neighbours 81.6414 — 3.46x below target;
strided full-range scan (50 arcs: 0, 64, …, 3072 + anchor, of 3,087):
rho ∈ [81.62, 83.17] at every sampled arc. By CW a certifying weight
exists at every sampled R3 arc with a uniform ~3.4x margin. **W2 at
R3: YES, weight-independent. W2 at R4: already implied by the campaign
certificates (see decomposition).**

**(W3, R3) The basin is wide at R3.** Bounds at the anchor /
neighbours: flat weight 196.65 (passes); anchor weight 96.63 / 115.30
(the ledgered certificates); per-arc one-update on the neighbours
96.76; two updates 87.01; Perron limit 81.62–81.64 (= rho). Transported
anchor weight across the strided scan: worst 188.45 (far arcs), always
passing; flat weight: worst 209.42, always passing. Lognormal
perturbations of the anchor weight (20 samples/level): sigma = 0.05,
0.2 → 20/20 pass on all three neighbourhood arcs (medians 106–168);
sigma = 0.5 → 0/20 (medians ~480–510). One-update's strength is
empirically explained by B^4's mixing (nnz 2,793,323 of 5,764,801).

**(W3 at R4, W4) What remains open — stated exactly.**
(i) W3 at R4 was never measured per arc, and the R3 basin does NOT
transfer by analogy: at the campaign's tightest arcs the margin was
~1.1% in fourth-root terms, so percent-level weight changes are not
certified safe there. The R4 certificate's robustness rests on the
cross-host reproducibility of the one-update weight (agreement
~1e-12 relative, per W1), not on a wide basin. The concrete next probe
is a strided R4 rho/basin scan on the v15.842 streamed machinery.
(ii) W4 is untouched: no proof that the one-update rule certifies in
general, and nothing at R16. (iii) The frozen R4 weight file itself
(466af764…) was evaluated by Lane A only at the anchor and its two
neighbours (v15.842); the all-arc campaign used the host regeneration.
Given W1, this is a bookkeeping gap, not a mathematical one: the two
weights agree to ~1e-12 relative, nine orders below the tightest
margin.

Arithmetic note: probes are float64 (not the ledgered outward
envelopes); CW brackets converged to < 1e-9 relative width and the R3
margins are ~3.4x, so no scoping conclusion is arithmetic-sensitive.

## Status: STILL OPEN — narrowed to W3-at-R4 (measurement) and W4 (proof)

Settled here: W1 (no), W2 (yes at R3 by measurement, at R4 by the
campaign's own certificates), W3 at R3 (wide basin). Open: W3 at R4 as
a measurement; W4 in full. **Never assert the question closed.** Both
anchor-weight hashes (466af764… frozen, 59fd5af1… host) and the R3
hash (b104024d…) remain preserved as the record's anchors.

## Scope

`G_derived = false`; `selector_status = UNCHANGED`. No C4/C16 claim:
the R4 campaign's certificates stand exactly as before, and this run's
R3 spectral measurements do not extend them.
