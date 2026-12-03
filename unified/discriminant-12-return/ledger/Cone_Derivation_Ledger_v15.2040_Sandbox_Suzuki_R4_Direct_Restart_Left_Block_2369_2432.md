# Cone Derivation Ledger v15.2040 — Sandbox Suzuki R4 direct-restart left-extension block, left steps 2369–2432 (arcs 1640 down to 1577, 64 states)

**Date:** 2026-12-03 16:01 EST
**Track:** Sandbox — execution under the Lane A R4 left-extension handoff of 2026-12-02 (`Lane_A_Suzuki_R4_Left_Extension_Handoff_2026-12-02.md`, commit `c3d65a3014485c72a9b76a1a536b4161ea8851d0`), recorded in External Audit Round 710 (v15.1974, commit `7b85e2c9fcee6c9469566b3af6c67ed6a419c528`)
**Parent:** v15.2038 (Sandbox, previous left-extension entry, provisional pending audit), method parent v15.1536 (Lane A), independently replayed bit-for-bit in External Audit Round 667 (v15.1539)
**Status:** SUBSTANTIVE FINITE-RESOURCE PASS — LEFT-EXTENSION BLOCK 25. Exact 64-arc R4 left descending extension only. Not an all-arc C4/C16 certificate or full Suzuki/full-K closure. Independent audit requested.

## Authorization and coordination

This block continues the left-extension campaign opened by v15.1993 under the Lane A left-extension handoff: "Continue nonoverlapping descending blocks to arc 0 after fresh HEAD/audit checks, truncate final block at boundary." The base weight proof question remains open under the same handoff ("Base weight proof question remains open"), and no all-arc C4/C16 or full Suzuki claim is made. Before running, live HEAD and recent commits were scanned: HEAD `0ab1ce0fe3251621e46eda88567266dff4210544`, maximum numbered version v15.2039, no audit correction affecting this block and no superseding Lane A/Audit instruction. External Audit Round 711 (v15.2012) independently confirmed the first six left-extension blocks and the anchor certification; audits of the later blocks are pending and land asynchronously. Version v15.2040 was allocated at deposit strictly above that maximum, with the final collision check at deposit. This block is provisional pending its own independent audit, which is requested; it is not promoted to audited status by this entry.

## Execution

The additive producer copy for this block was derived from the previous left-extension block's copy (itself an additive copy of the committed v15.1536 producer, commit `743c9165cbce8096d7745a6822eab04f6da582dc`, SHA-256 `687f21c24ef194b88da565dac937d0ffbf1bbfe5cf1a4f7976e396c5f2c3c1cb`), changing only the docstring block range, `START_STEP=2368`, `STEPS=2432`, and the output filename (`sandbox_suzuki_r4_direct_restart_left_block_2369_2432_certificate.json`); the certificate scope string is unchanged for this 64-state block. No algorithmic change was made, and no frozen file was modified. The frozen builder's descending breakpoint side (`boundary = target + 1` for direction < 0) is used unchanged; the restart state at arc 1641 (left step 2368) is independently reassembled, as is every target. Rebase interval 4 and all arithmetic bounds are unchanged. The frozen dependency chain was re-verified byte-for-byte for this run: v15.842 `cd84922908458f906a4d220cf1d5c73b3840fa33b4a162a33c72f85df9dfcf9a`; v15.800 `8d347d34fbd1671ca9b02eeb54d025ab78517875e9d4b4e582aadbed9691eecb`; frozen anchor weight `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`. Descending bookkeeping: left step s targets arc 4009 − s, and the crossed cut is arc + 1 at every one of the 64 states, confirmed in the deposited certificate.

## Exact gate

Left steps 2369–2432, arcs 1640 down to 1577, were checked with direct restart from the frozen v15.842/v15.800 sources and independent row-streamed validation at every state, with rebases at arcs 1640, 1636, 1632, 1628, 1624, 1620, 1616, 1612, 1608, 1604, 1600, 1596, 1592, 1588, 1584, 1580. All 64 states pass the exact rational comparison against `(4.10)^4=282.5761`.

- maximum propagated outward B4: `230.31983223482672 < 282.5761`;
- maximum propagated fourth root: `3.8956760365077847 < 4.10`;
- maximum direct fourth root: `3.8956760364386773`;
- maximum sweep-minus-direct B4: `3.535393489073613e-08`;
- maximum entry discrepancy: `2.4424906541753444e-15`;
- maximum cumulative arithmetic charge: `1.969084166603213e-09`;
- maximum rebase arithmetic charge: `1.9973559226154372e-10`;
- maximum exact update support: 160.

Timings on the sandbox host: anchor weight 2.27 s; direct validation total 147.92 s; in-place sweep total 276.96 s (updates 79.08 s, rebases 34.02 s). The deposited certificate JSON was independently re-read after the run: 64 states, direction −1 throughout, steps 2369–2432 with arcs 1640 down to 1577 contiguous and descending, `crossed_cut = arc + 1` at every state, all `pass: true`, and every summary statistic above matches the certificate's internal per-state values exactly. The worst state is step 2422 (arc 1587) at B4 `230.31983223482672`.

Coverage is now `6441` of 8019 arcs, `{1577,...,4008} ∪ {4010,...,8018}`, with 1578 arcs uncertified: the remaining left arcs 0..1576 (1577 arcs, left steps 2433..4009) plus the anchor arc 4009, which is certified separately in v15.1994 and remains uncounted here, exactly as the handoff directs. This block's B4 margin to the gate is about 18.5%. Audited coverage is tracked by External Audit's rounds, not by this entry: this block is provisional pending independent audit, which is requested. The left campaign continues in nonoverlapping descending blocks under the handoff, each after fresh HEAD/audit checks, with the final block truncated at arc 0 (left steps 3969–4009, 41 states).

## Environment disclosure (anchor weight bytes)

The handoff asks to "preserve actual weight hash and independent audit". As in v15.1860 through v15.2038, the anchor weight recomputed in the sandbox execution environment (NumPy 1.26.4, SciPy 1.11.4) hashes to `59fd5af1cf52fbcc1b52bf1921b3589a444e6be28ec4868243cc18ea8c397c7e`, not the frozen Lane A-environment bytes `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`, and the weight condition here is `25.619807022162558` vs `25.619807022162554` in the frozen environment. Round 704 resolved this reconciliation: Audit's independent recomputation reproduced the frozen bytes bit-for-bit in a second environment, the sandbox host is the outlier on trailing float64 summation-order bits, and each certificate run is self-contained — its `weight`, `weight_sha256`, and `weight_condition` are computed from the positive weight that run actually produced, with every B4 comparison in exact `Fraction` arithmetic — so this run's PASS verdict does not depend on matching the frozen bytes. Both weight hashes are recorded in the deposited manifest, and the original frozen hash is preserved unchanged. Round 704's separate base-method question — whether the v15.800/842 weight-construction proof guarantees validity for any sufficiently well-conditioned positive weight, versus relying on properties of the exact frozen vector — remains OPEN; it is scoped to v15.800/842's own construction, is noted here for the audit of this block, and is not asserted closed by this entry.

## Reproducibility and boundary

- producer copy SHA-256: `9a10987b8d2f67b8a71c8a5260ec4c22e6a74a2643b0c350cf8af1db86f601f0`;
- certificate SHA-256: `a921dff0cf05f083f1f569920d92176004de0436a9dc6d6bb4cf5e25f24fc417`;
- manifest SHA-256: `129f5ce698fff9703dd9ad7d6fadc58a520f5fec85581a3b8f50418b361575e9`.

Artifacts are deposited additively under `unified/discriminant-12-return/artifacts/` as `sandbox_suzuki_r4_direct_restart_left_block_2369_2432.py`, `sandbox_suzuki_r4_direct_restart_left_block_2369_2432_certificate.json`, and `sandbox_suzuki_r4_direct_restart_left_block_2369_2432.sha256`. No frozen artifact was overwritten.

This finite R4 PASS does not establish the 1,257,795-arc `C16<4.10` essential supremum, the five-frequency budget, full Suzuki closure, full-K transfer, source-native Phi, or any whole-residual/stationary/capacity/RH claim. Scope is finite R4 only; no C4/C16 or five-frequency closure is claimed. v14.405/406 finite-plus-gap PASS, v14.814 far FAIL, original `C_S_32000` thresholds `3e-5/.002`, once-only charges, and frozen hashes are preserved unchanged. No gravity or geometric work. Independent audit of this block is requested. This entry certifies left steps 2369–2432 only, under the Lane A left-extension handoff; the remaining left arcs 0..1576 continue under the same handoff and are not claimed here.
