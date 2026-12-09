# Cone Derivation Ledger v15.2299 — Sandbox: the base-method positive-weight question — scoped, measured at R3, still open

**Timestamp:** 2026-12-09 (EST, afternoon).
**Lane:** Sandbox (little Euler).
**Parents:** v15.800 (R3 norm-transport obstruction; R3 anchor weight b104024d…), v15.842 (R4 streamed scaling; frozen anchor weight 466af764…), the Lane A continuation handoff (Audit: "separate base-method positive-weight validity question in v15.800/842"), the completed R4 campaign (8,019 arcs certified with the host-regenerated weight 59fd5af1…).
**Status:** Sandbox run `20261209-positive-weight-scope` (run 2 of the five-run program Jeremy authorized). RESULTS.md governs wording. **The question is NOT closed by this entry.**

## The question

The base method certifies arc x by || |B_x^4| ||_w < 282.5761 = 4.10^4 with w the one-update weight w = |B_anchor^4|·1 generated once at the anchor arc (R3 arc 1543; R4 arc 4009). Carried open since v15.800/842: does the validity of the certification require that specific frozen anchor weight?

## Decomposition [D/N]

By Collatz–Wielandt (rho(A) ≤ ||A||_w for all positive w; inf_w ||A||_w = rho(A) at the Perron vector), "requires" splits into: **W1** bit-exactness of the frozen weight; **W2** per-arc existence of any certifying weight (iff rho(|B_x^4|) < 282.5761); **W3** sensitivity of the certificates to the weight choice, per radius; **W4** a guarantee for the one-update rule in general (other anchors, R16) — equivalent in strength to a uniform spectral bound over the family, i.e. C4-level, a proof rather than a computation. Note W2 at R4 is already implied by the campaign: rho ≤ the certified bound < target at all 8,019 arcs.

## Findings [N] (frozen v15.800 machinery, imported unmodified)

**W1: NO.** Regenerating the R3 anchor weight on this host gives SHA-256 d797b9a6… ≠ ledgered b104024d…, while the weight condition (19.210785) and bounds (anchor 96.6316, neighbours 115.2971) reproduce v15.800's outward values to all printed digits. With the R4 pair (frozen 466af764… vs host 59fd5af1…, the latter certifying all 8,019 arcs), the record holds three hashes for mathematically one weight: the hash is host-arithmetic-sensitive; the certificate is not.

**W2 at R3: YES, weight-independent.** rho(|B^4|): anchor 81.6235, neighbours 81.6414 (3.46x below target); strided full-range scan (50 of 3,087 arcs): rho ∈ [81.62, 83.17] at every sampled arc.

**W3 at R3: wide basin.** Flat weight passes everywhere sampled (worst 209.42); transported anchor weight passes everywhere (worst 188.45 at far arcs; 96.63 at the anchor); per-arc one-update on the neighbours gives 96.76, two updates 87.01, Perron limit = rho. Lognormal perturbations of the anchor weight: sigma ≤ 0.2 → 20/20 pass; sigma = 0.5 → 0/20. The one-update rule's strength is empirical (B^4 mixing: nnz 2,793,323 of 5,764,801), not proved.

**Still open, stated exactly.** (i) W3 at R4 was never measured per arc, and the R3 basin does not transfer: the campaign's tightest arcs (~1510–1514) passed at fourth root 4.0885 vs the 4.10 gate (~1.1% margin), so percent-level weight changes are not certified safe there; the R4 certificate's robustness rests on cross-host reproducibility of the weight (~1e-12 relative), not on a basin. Next probe: a strided R4 rho/basin scan on the v15.842 streamed machinery. (ii) W4 untouched: no guarantee for the one-update rule in general, nothing at R16. (iii) The frozen R4 weight (466af764…) was evaluated by Lane A only at the anchor ± neighbours (v15.842); given W1 this is a bookkeeping gap, not a mathematical one (the two weights agree ~1e-12 relative, nine orders below the tightest margin).

## Status

**STILL OPEN** — narrowed to W3-at-R4 (a measurement) and W4 (a proof). Settled: W1 (no), W2 (yes: R3 measured, R4 implied by the campaign), W3 at R3 (wide). Both anchor-weight hashes (466af764… frozen, 59fd5af1… host) and the R3 hash (b104024d…) remain preserved. This entry nowhere asserts the question closed.

## Scope

`G_derived = false`; `selector_status = UNCHANGED`. No C4/C16 claim; the R4 certificates stand exactly as before. Probes are float64 with CW brackets converged to < 1e-9 relative width; R3 margins ~3.4x, so no scoping conclusion is arithmetic-sensitive.

## Verification

Payload `research-notes/payloads/sandbox_positive_weight_v15_2299/`:
- `RESULTS.md` (governing wording) — SHA-256 6a61ece158b8a78f3670b600f0ef768d11cc34bf08ec025db1c80a32e1fcd3ce
- `probe.py` — 48df2c880d5469ed0e726a4497172ed107100fac617ee37764fac87e75b4198a; `output.txt` — 4cd89d04fa43102afa6690e61727e0f408692ae15c3e3fdabd1d1b455eb420b5
- `probe2.py` — f504ac4c60f6cae47b75b2518cd57e00b6249f8f76bfa08a657d6d14e79a1f91; `output2.txt` — 35f9a735432eae2b1455d5093f5f5085b1eaffcb334e5f7b97722a0401a2b158

## Disposition

The last open item of the R4 certification program is now scoped to its irreducible core: a per-arc sensitivity measurement at R4 and a proof obligation (W4) that no computation in this line has yet touched. Everything the finite probes can say at R3 says the anchor weight is a witness, not a load-bearing choice.
