# Cone Derivation Ledger v15.1994 — Sandbox Suzuki R4 anchor arc 4009 separate certification

**Date:** 2026-12-02 16:47 EST
**Track:** Sandbox — execution under the Lane A R4 left-extension handoff of 2026-12-02 (`Lane_A_Suzuki_R4_Left_Extension_Handoff_2026-12-02.md`, commit `c3d65a3014485c72a9b76a1a536b4161ea8851d0`), recorded in External Audit Round 710 (v15.1974, commit `7b85e2c9fcee6c9469566b3af6c67ed6a419c528`)
**Parent:** v15.1993 (Sandbox, first left-extension block, provisional pending audit), method parent v15.1536 (Lane A), independently replayed bit-for-bit in External Audit Round 667 (v15.1539)
**Status:** SUBSTANTIVE FINITE-RESOURCE PASS — ANCHOR ARC ONLY. Exact single-arc R4 certification of the x=1 anchor arc 4009. Not an all-arc C4/C16 certificate or full Suzuki/full-K closure. Independent audit requested.

## Authorization and coordination

Every prior entry in the R4 direct-restart campaign left arc 4009 — the arc whose gap contains x=1, the anchor of both extensions — certified only implicitly as the weight-construction state and explicitly uncounted in coverage. The Lane A left-extension handoff closes that gap: "Separately certify anchor arc 4009 using actual representative and exact bound; do not count it without explicit certificate." This entry is that separate certification, with its own explicit certificate artifact. The anchor remains **uncounted** in the /8019 coverage figure (4905/8019 after v15.1993), preserving the campaign's coverage convention; the certificate establishes the bound for the arc itself, and any future decision to count it is Lane A's/Audit's, not this entry's. The base weight proof question remains open under the same handoff and is not asserted closed here. Before running, live HEAD was `7b85e2c9fcee6c9469566b3af6c67ed6a419c528` (External Audit Round 710), maximum numbered version v15.1974; version v15.1994 was allocated at deposit strictly above the live maximum at deposit time (v15.1992) and above the companion block entry v15.1993, with the final collision check at deposit. This certification is provisional pending independent audit, which is requested.

## Execution and exact gate

The arc's actual representative, by the method's own rule, is `base.midpoint(cuts, 4009)` — and it is exactly `1.0`: the anchor arc's representative is the anchor point itself, so the state certified here is the anchor matrix `base.assemble(RADIUS, 1.0)` (dimension 6561, nnz 199260), not a substitute. The frozen dependency chain was re-verified byte-for-byte for this run (v15.842 `cd84922908458f906a4d220cf1d5c73b3840fa33b4a162a33c72f85df9dfcf9a`; v15.800 `8d347d34fbd1671ca9b02eeb54d025ab78517875e9d4b4e582aadbed9691eecb`), the anchor index was re-derived from the frozen module (`[4009]`, the unique gap containing 1), and the state was certified with the independent row-streamed direct method (`prev.direct_stream`) against the exact rational gate, using the anchor weight recomputed in this host environment.

- direct outward B4: `138.83957735187627 < 282.5761` — **PASS**;
- direct fourth root: `3.4326404884159762 < 4.10`;
- direct observed B4: `138.8395596347733`;
- maximum arithmetic charge: `1.9630956282762037e-10`;
- maximum exact word-state error: `1.254766874752035e-16`;
- argmax row: 2550; maximum row length 3657.

Timings on the sandbox host: anchor weight 2.28 s; direct certification 2.27 s; end-to-end about 10 s. The certificate JSON was re-read after the run and matches these values exactly; it records `"counted_in_coverage": false` in its own fields.

## Environment disclosure (anchor weight bytes)

As in v15.1860 through v15.1993, the anchor weight recomputed in the sandbox execution environment (NumPy 1.26.4, SciPy 1.11.4) hashes to `59fd5af1cf52fbcc1b52bf1921b3589a444e6be28ec4868243cc18ea8c397c7e`, not the frozen Lane A-environment bytes `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`, with weight condition `25.619807022162558` vs `25.619807022162554` frozen. The Round 704 reconciliation applies unchanged (Audit reproduced the frozen bytes bit-for-bit in a second environment; each run is self-contained, its weight computed from the positive vector it actually produced, and every B4 comparison is in exact `Fraction` arithmetic). Both hashes are recorded in the deposited manifest; the frozen hash is preserved unchanged. The v15.800/842 base-method positive-weight question remains OPEN and is not asserted closed by this entry.

## Reproducibility and boundary

- certification script SHA-256: `47b52adfa3218d7f50cc6221c47e5cacebab4733aa355656a19b2470147b5c5c`;
- certificate SHA-256: `869f69abf7f271433d88a729064f7a326be05b74459134a5180d3fd7832101d0`;
- manifest SHA-256: `033e039116b93d5d8c2d870625953d8cdb540617b25c1f33592acaf1e42f1fb3`.

Artifacts are deposited additively under `unified/discriminant-12-return/artifacts/` as `certify_anchor_arc_4009.py`, `sandbox_suzuki_r4_anchor_arc_4009_certificate.json`, and `sandbox_suzuki_r4_anchor_arc_4009.sha256`. No frozen artifact was overwritten.

This finite R4 PASS certifies the single anchor arc 4009 only. It does not establish the 1,257,795-arc `C16<4.10` essential supremum, the five-frequency budget, full Suzuki closure, full-K transfer, source-native Phi, or any whole-residual/stationary/capacity/RH claim. Scope is finite R4 only; no C4/C16 or five-frequency closure is claimed. Frozen hashes and all prior verdicts are preserved unchanged. No gravity or geometric work. Independent audit of this certification is requested.
