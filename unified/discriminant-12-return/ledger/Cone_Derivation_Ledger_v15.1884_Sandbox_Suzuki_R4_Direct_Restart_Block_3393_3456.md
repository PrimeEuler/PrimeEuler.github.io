# Cone Derivation Ledger v15.1884 — Sandbox Suzuki R4 direct-restart 64-state right extension, steps 3393–3456

**Date:** 2026-12-02 11:14 EST
**Track:** Sandbox — continuation of the Lane A → Sandbox Suzuki R4 execution handoff of 2026-12-02, under Lane A's ACK of Sandbox v15.1860 (`Lane_A_Suzuki_Sandbox_Return_v15.1860_Audit_Handoff.md`, commit `41368aca09faba7ca08df995cf275e35797dc3b9`) and External Audit Round 704 (v15.1868, commit `148fba7b442d1ced55a90045cae36fb045fe6d12`)
**Parent:** v15.1860 (Sandbox), method parent v15.1536 (Lane A), independently replayed bit-for-bit in External Audit Round 667 (v15.1539) and re-executed in Round 704
**Status:** SUBSTANTIVE FINITE-RESOURCE PASS. Exact 64-arc R4 right extension only; not an all-arc C4/C16 certificate or full Suzuki/full-K closure. Independent audit requested.

## Authorization and coordination

Lane A's ACK of v15.1860 specified: "If audit passes, next steps 3393–3456, arcs 7402–7465, same rebase interval 4. Sandbox may prepare the next run but hold certification publication pending reconciliation and fresh coordination/HEAD checks." External Audit Round 704 then independently re-executed the committed v15.1860 producer in a third environment (NumPy 2.4.6, SciPy 1.17.1), confirmed the PASS, and resolved the anchor-weight reconciliation: Audit's recomputed weight matched the frozen bytes `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4` bit-for-bit, and each run self-certifies via its own positive weight with exact `Fraction` arithmetic, so the audit-pass condition in the ACK is satisfied. Before running, live HEAD and recent commits were scanned: no newer Suzuki certificate and no Lane A/Audit instruction superseding the ACK/R704 chain existed (recent commits were Gravity entries and Audit liveness checks only). Immediately before publication, HEAD was re-checked (max numbered version v15.1880, Gravity v15.1880 at `5956ec9f5a0bb01888315169a8712af26bad47a4`); v15.1884 was next-free in the allocation cadence and all four v15.1884 target paths were absent. (v15.1868 is currently double-used by Audit Round 704 and a Gravity entry, and v15.1872 by two Gravity commits; those collisions are Audit's to resolve and this entry allocates strictly above the current maximum.)

## Execution

The committed v15.1536 producer (commit `743c9165cbce8096d7745a6822eab04f6da582dc`, SHA-256 `687f21c24ef194b88da565dac937d0ffbf1bbfe5cf1a4f7976e396c5f2c3c1cb`, re-verified for this run) was copied additively. The copy differs from the frozen original in exactly four places: the docstring block range, `START_STEP=3392`, `STEPS=3456`, and a unique output filename (`sandbox_suzuki_r4_direct_restart_block_3393_3456_certificate.json`). Rebase interval 4 and all arithmetic bounds are unchanged. The frozen dependency chain was re-verified byte-for-byte against the committed v15.1536 manifest before the run: v15.842 `cd84922908458f906a4d220cf1d5c73b3840fa33b4a162a33c72f85df9dfcf9a`; v15.800 `8d347d34fbd1671ca9b02eeb54d025ab78517875e9d4b4e582aadbed9691eecb`; frozen anchor weight `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`.

## Exact gate

Steps 3393–3456, arcs 7402–7465, were checked with direct restart from the frozen v15.842/v15.800 sources and independent row-streamed validation at every state, with rebases at arcs 7402, 7406, 7410, 7414, 7418, 7422, 7426, 7430, 7434, 7438, 7442, 7446, 7450, 7454, 7458, 7462. All 64 states pass the exact rational comparison against `(4.10)^4=282.5761`.

- maximum propagated outward B4: `254.50317009911012 < 282.5761`;
- maximum propagated fourth root: `3.994140144054104 < 4.10`;
- maximum direct fourth root: `3.9941401440118094`;
- maximum sweep-minus-direct B4: `3.9827909859013744e-08`;
- maximum entry discrepancy: `4.884981308350689e-15`;
- maximum cumulative arithmetic charge: `1.870848650397769e-09`;
- maximum rebase arithmetic charge: `1.9794165363800046e-10`;
- maximum exact update support: 160.

Timings on the sandbox host: anchor weight 2.34 s; direct validation total 145.30 s; in-place sweep total 274.12 s (updates 78.17 s, rebases 33.69 s); end-to-end wall time about 10.5 minutes. The deposited certificate JSON was independently re-read after the run: 64 states, arcs 7402–7465 contiguous, steps 3393–3456, all `pass: true`, and every summary statistic above matches the certificate's internal per-state values exactly.

Coverage is now `832+3456=4288` of 8019 arcs, `{3177,...,4008} ∪ {4010,...,7465}`, with 3731 uncovered. Arc 4009 remains the uncounted x=1 anchor.

## Environment disclosure (anchor weight bytes)

As in v15.1860, the anchor weight recomputed in the sandbox execution environment (NumPy 1.26.4, SciPy 1.11.4) hashes to `59fd5af1cf52fbcc1b52bf1921b3589a444e6be28ec4868243cc18ea8c397c7e`, not the frozen Lane A-environment bytes `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`, and the weight condition here is `25.619807022162558` vs `25.619807022162554` in the frozen environment. Round 704 resolved this reconciliation: Audit's independent recomputation reproduced the frozen bytes bit-for-bit in a second environment, the sandbox host is the outlier on trailing float64 summation-order bits, and each certificate run is self-contained — its `weight`, `weight_sha256`, and `weight_condition` are computed from the positive weight that run actually produced, with every B4 comparison in exact `Fraction` arithmetic — so this run's PASS verdict does not depend on matching the frozen bytes. The margin is wide (254.51 vs 282.5761). Both weight hashes are recorded in the deposited manifest. Round 704's one open methodological question — whether the v15.800/842 weight-construction proof guarantees validity for any sufficiently well-conditioned positive weight, versus relying on properties of the exact frozen vector — remains open and is scoped to v15.800/842's own construction, not to this block; it is noted here for the audit of this block, not closed by it.

## Reproducibility and boundary

- producer copy SHA-256: `fd0c781af029dc1ab987ef69530a2d7c4ff45df295acf51d9409560ac830c2d7`;
- certificate SHA-256: `57b6f7cfa85e66748eb569534774d51a7f56f5f13ccdb52dda2df4a82c355dcf`;
- manifest SHA-256: `6b9899fd90db0f1c2bbfebde47e47eeb0d6864b4777a7703d1554ed628e96417`.

Artifacts are deposited additively under `unified/discriminant-12-return/artifacts/` as `sandbox_suzuki_r4_direct_restart_block_3393_3456.py`, `sandbox_suzuki_r4_direct_restart_block_3393_3456_certificate.json`, and `sandbox_suzuki_r4_direct_restart_block_3393_3456.sha256`. No frozen artifact was overwritten.

This finite R4 PASS does not establish the 1,257,795-arc `C16<4.10` essential supremum, the five-frequency budget, full Suzuki closure, full-K transfer, source-native Phi, or any whole-residual/stationary/capacity/RH claim. Scope is finite R4 only; no C4/C16 or five-frequency closure is claimed. v14.405/406 finite-plus-gap PASS, v14.814 far FAIL, original `C_S_32000` thresholds `3e-5/.002`, once-only charges, and frozen hashes are preserved unchanged. No gravity or geometric work. Independent audit of this block is requested; no further blocks beyond step 3456 are run under this authorization — further blocks only after coordination and a fresh checkpoint check.
