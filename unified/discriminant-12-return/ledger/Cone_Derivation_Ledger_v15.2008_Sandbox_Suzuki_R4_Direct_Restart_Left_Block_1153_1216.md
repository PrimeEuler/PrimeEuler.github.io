# Cone Derivation Ledger v15.2008 — Sandbox Suzuki R4 direct-restart left-extension block, left steps 1153–1216 (arcs 2856 down to 2793, 64 states)

**Date:** 2026-12-03 11:47 EST
**Track:** Sandbox — execution under the Lane A R4 left-extension handoff of 2026-12-02 (`Lane_A_Suzuki_R4_Left_Extension_Handoff_2026-12-02.md`, commit `c3d65a3014485c72a9b76a1a536b4161ea8851d0`), recorded in External Audit Round 710 (v15.1974, commit `7b85e2c9fcee6c9469566b3af6c67ed6a419c528`)
**Parent:** v15.2005 (Sandbox, previous left-extension entry, provisional pending audit), method parent v15.1536 (Lane A), independently replayed bit-for-bit in External Audit Round 667 (v15.1539)
**Status:** SUBSTANTIVE FINITE-RESOURCE PASS — LEFT-EXTENSION BLOCK 6. Exact 64-arc R4 left descending extension only. Not an all-arc C4/C16 certificate or full Suzuki/full-K closure. Independent audit requested.

## Authorization and coordination

This block continues the left-extension campaign opened by v15.1993 under the Lane A left-extension handoff: "Continue nonoverlapping descending blocks to arc 0 after fresh HEAD/audit checks, truncate final block at boundary." The base weight proof question remains open under the same handoff ("Base weight proof question remains open"), and no all-arc C4/C16 or full Suzuki claim is made. Before running, live HEAD and recent commits were scanned: HEAD `284991421b0998d5c750a34b0a666ac4dbd540b6`, maximum numbered version v15.2007, no audit correction affecting this block and no superseding Lane A/Audit instruction; independent audits of the earlier left-extension entries are still pending. Version v15.2008 was allocated at deposit strictly above that maximum, with the final collision check at deposit. This block is provisional pending its own independent audit, which is requested; it is not promoted to audited status by this entry.

## Execution

The additive producer copy for this block was derived from the previous left-extension block's copy (itself an additive copy of the committed v15.1536 producer, commit `743c9165cbce8096d7745a6822eab04f6da582dc`, SHA-256 `687f21c24ef194b88da565dac937d0ffbf1bbfe5cf1a4f7976e396c5f2c3c1cb`), changing only the docstring block range, `START_STEP=1152`, `STEPS=1216`, and the output filename (`sandbox_suzuki_r4_direct_restart_left_block_1153_1216_certificate.json`); the certificate scope string is unchanged for this 64-state block. No algorithmic change was made, and no frozen file was modified. The frozen builder's descending breakpoint side (`boundary = target + 1` for direction < 0) is used unchanged; the restart state at arc 2857 (left step 1152) is independently reassembled, as is every target. Rebase interval 4 and all arithmetic bounds are unchanged. The frozen dependency chain was re-verified byte-for-byte for this run: v15.842 `cd84922908458f906a4d220cf1d5c73b3840fa33b4a162a33c72f85df9dfcf9a`; v15.800 `8d347d34fbd1671ca9b02eeb54d025ab78517875e9d4b4e582aadbed9691eecb`; frozen anchor weight `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`. Descending bookkeeping: left step s targets arc 4009 − s, and the crossed cut is arc + 1 at every one of the 64 states, confirmed in the deposited certificate.

## Exact gate

Left steps 1153–1216, arcs 2856 down to 2793, were checked with direct restart from the frozen v15.842/v15.800 sources and independent row-streamed validation at every state, with rebases at arcs 2856, 2852, 2848, 2844, 2840, 2836, 2832, 2828, 2824, 2820, 2816, 2812, 2808, 2804, 2800, 2796. All 64 states pass the exact rational comparison against `(4.10)^4=282.5761`.

- maximum propagated outward B4: `235.22691469059544 < 282.5761`;
- maximum propagated fourth root: `3.916262130161357 < 4.10`;
- maximum direct fourth root: `3.9162621301155647`;
- maximum sweep-minus-direct B4: `1.498241886110918e-08`;
- maximum entry discrepancy: `3.1086244689504383e-15`;
- maximum cumulative arithmetic charge: `2.040999718268783e-09`;
- maximum rebase arithmetic charge: `1.997355922615437e-10`;
- maximum exact update support: 160.

Timings on the sandbox host: anchor weight 2.26 s; direct validation total 149.79 s; in-place sweep total 277.81 s (updates 79.62 s, rebases 34.05 s). The deposited certificate JSON was independently re-read after the run: 64 states, direction −1 throughout, steps 1153–1216 with arcs 2856 down to 2793 contiguous and descending, `crossed_cut = arc + 1` at every state, all `pass: true`, and every summary statistic above matches the certificate's internal per-state values exactly. The worst state is step 1176 (arc 2833) at B4 `235.22691469059544`.

Coverage is now `5225` of 8019 arcs, `{2793,...,4008} ∪ {4010,...,8018}`, with 2794 arcs uncertified: the remaining left arcs 0..2792 (2793 arcs, left steps 1217..4009) plus the anchor arc 4009, which is certified separately in v15.1994 and remains uncounted here, exactly as the handoff directs. This block's B4 margin to the gate is about 16.8%. Audited coverage is tracked by External Audit's rounds, not by this entry: this block is provisional pending independent audit, which is requested. The left campaign continues in nonoverlapping descending blocks under the handoff, each after fresh HEAD/audit checks, with the final block truncated at arc 0 (left steps 3969–4009, 41 states).

## Environment disclosure (anchor weight bytes)

The handoff asks to "preserve actual weight hash and independent audit". As in v15.1860 through v15.2005, the anchor weight recomputed in the sandbox execution environment (NumPy 1.26.4, SciPy 1.11.4) hashes to `59fd5af1cf52fbcc1b52bf1921b3589a444e6be28ec4868243cc18ea8c397c7e`, not the frozen Lane A-environment bytes `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`, and the weight condition here is `25.619807022162558` vs `25.619807022162554` in the frozen environment. Round 704 resolved this reconciliation: Audit's independent recomputation reproduced the frozen bytes bit-for-bit in a second environment, the sandbox host is the outlier on trailing float64 summation-order bits, and each certificate run is self-contained — its `weight`, `weight_sha256`, and `weight_condition` are computed from the positive weight that run actually produced, with every B4 comparison in exact `Fraction` arithmetic — so this run's PASS verdict does not depend on matching the frozen bytes. Both weight hashes are recorded in the deposited manifest, and the original frozen hash is preserved unchanged. Round 704's separate base-method question — whether the v15.800/842 weight-construction proof guarantees validity for any sufficiently well-conditioned positive weight, versus relying on properties of the exact frozen vector — remains OPEN; it is scoped to v15.800/842's own construction, is noted here for the audit of this block, and is not asserted closed by this entry.

## Reproducibility and boundary

- producer copy SHA-256: `739e1638eec64b71e7696817508de4a76014dfb546e5679895d5df1e5d033887`;
- certificate SHA-256: `f6ad9bf123493f458adc5abe15804a1eb3a16f7f79105579e7403b1d15be03b7`;
- manifest SHA-256: `e9e52922693d6e2b123808dc1316d5603c4209492fd6036edd53c9bb12217a86`.

Artifacts are deposited additively under `unified/discriminant-12-return/artifacts/` as `sandbox_suzuki_r4_direct_restart_left_block_1153_1216.py`, `sandbox_suzuki_r4_direct_restart_left_block_1153_1216_certificate.json`, and `sandbox_suzuki_r4_direct_restart_left_block_1153_1216.sha256`. No frozen artifact was overwritten.

This finite R4 PASS does not establish the 1,257,795-arc `C16<4.10` essential supremum, the five-frequency budget, full Suzuki closure, full-K transfer, source-native Phi, or any whole-residual/stationary/capacity/RH claim. Scope is finite R4 only; no C4/C16 or five-frequency closure is claimed. v14.405/406 finite-plus-gap PASS, v14.814 far FAIL, original `C_S_32000` thresholds `3e-5/.002`, once-only charges, and frozen hashes are preserved unchanged. No gravity or geometric work. Independent audit of this block is requested. This entry certifies left steps 1153–1216 only, under the Lane A left-extension handoff; the remaining left arcs 0..2792 continue under the same handoff and are not claimed here.
