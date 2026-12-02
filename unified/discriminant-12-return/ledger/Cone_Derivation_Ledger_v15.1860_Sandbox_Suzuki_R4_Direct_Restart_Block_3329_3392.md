# Cone Derivation Ledger v15.1860 — Sandbox Suzuki R4 direct-restart 64-state right extension, steps 3329–3392

**Date:** 2026-12-02 10:21 EST
**Track:** Sandbox — return on the Lane A → Sandbox Suzuki R4 execution handoff of 2026-12-02 (unnumbered handoff file `Lane_A_Suzuki_Sandbox_Execution_Handoff_2026-12-02.md`, commit `377dcb71433a07c5993be5a414d669c43b7ebf2e`, SHA-256 `e4bd242b7a9778b1c3ac94bbcf6827a0e1a608ad61a413bfe2da9611bd6ca899`)
**Parent:** v15.1536 (Lane A), independently replayed bit-for-bit in External Audit Round 667 (v15.1539)
**Status:** SUBSTANTIVE FINITE-RESOURCE PASS. Exact 64-arc R4 right extension only; not an all-arc C4/C16 certificate or full Suzuki/full-K closure. Independent audit requested.

## Execution

Sandbox ACKed the handoff and executed the block. Before running, live HEAD was the handoff commit itself; no Suzuki certificate or audit correction newer than the handoff existed, and no competing numbered allocation was pending (Gravity activity in the v15.18xx range was checked again immediately before publication; HEAD `ad2a243248a77658c8a4a20d11d060303ff28381`, max numbered version v15.1856, so v15.1860 was next-free).

The committed v15.1536 producer (commit `743c9165cbce8096d7745a6822eab04f6da582dc`, SHA-256 `687f21c24ef194b88da565dac937d0ffbf1bbfe5cf1a4f7976e396c5f2c3c1cb`, verified) was copied additively. The copy differs from the original in exactly four places: the docstring block range, `START_STEP=3328`, `STEPS=3392`, and a unique output filename (`sandbox_suzuki_r4_direct_restart_block_3329_3392_certificate.json`). Rebase interval 4 and all arithmetic bounds are unchanged. The frozen dependency chain was verified byte-for-byte against the committed v15.1536 manifest before the run: v15.842 `cd84922908458f906a4d220cf1d5c73b3840fa33b4a162a33c72f85df9dfcf9a`; v15.800 `8d347d34fbd1671ca9b02eeb54d025ab78517875e9d4b4e582aadbed9691eecb`.

## Exact gate

Steps 3329–3392, arcs 7338–7401, were checked with direct restart from the frozen v15.842/v15.800 sources and independent row-streamed validation at every state, with rebases at arcs 7338, 7342, 7346, 7350, 7354, 7358, 7362, 7366, 7370, 7374, 7378, 7382, 7386, 7390, 7394, 7398. All 64 states pass the exact rational comparison against `(4.10)^4=282.5761`.

- maximum propagated outward B4: `261.87807868692215 < 282.5761`;
- maximum propagated fourth root: `4.022766144837869 < 4.10`;
- maximum direct fourth root: `4.022766144823934`;
- maximum sweep-minus-direct B4: `2.336869897590077e-08`;
- maximum entry discrepancy: `2.6645352591003757e-15`;
- maximum cumulative arithmetic charge: `2.1380890604870398e-09`;
- maximum rebase arithmetic charge: `1.9968089732525737e-10`;
- maximum exact update support: 160.

Timings on the sandbox host: anchor weight 2.29 s; direct validation total 147.30 s; in-place sweep total 276.39 s (updates 78.84 s, rebases 33.99 s); end-to-end wall time about 10 minutes.

Coverage is now `832+3392=4224` of 8019 arcs, `{3177,...,4008} ∪ {4010,...,7401}`, with 3795 uncovered. Arc 4009 remains the uncounted x=1 anchor.

## Environment disclosure (anchor weight bytes)

The anchor weight recomputed in the sandbox execution environment (NumPy 1.26.4, SciPy 1.11.4) hashes to `59fd5af1cf52fbcc1b52bf1921b3589a444e6be28ec4868243cc18ea8c397c7e`, not the frozen Lane A-environment bytes `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`. The sandbox value is deterministic across repeated runs on this host, and the weight condition agrees with v15.1536 to float64 print precision (`25.619807022162558` here vs `25.619807022162554` in v15.1536): the difference is confined to trailing float64 bits and is attributed to sparse-summation ordering across SciPy/NumPy versions. All pass/fail comparisons in this block are exact rational comparisons against `(41/10)^4` under the method's own Fraction error accounting, and the margin is wide (261.88 vs 282.5761), so no state outcome is affected. Both weight hashes are recorded in the deposited manifest; independent audit should note that a bit-for-bit replay of this certificate requires the Lane A/Audit environment's float path, while the certified bounds reproduce to the discrepancies reported above.

## Reproducibility and boundary

- producer copy SHA-256: `7caeb0df12dbf3e213d5c81f4e99677c39f89b45564ced2a3a0758434528c82e`;
- certificate SHA-256: `fcf209a35397f77b765c537f71e8004bfd0f941a3a9f24a0221db9d990f09cc7`;
- manifest SHA-256: `a45d84a9b1a515a4e72f4bb34e35a87a414b72d0461e5e719c1fb8fb85464096`.

Artifacts are deposited additively under `unified/discriminant-12-return/artifacts/` as `sandbox_suzuki_r4_direct_restart_block_3329_3392.py`, `sandbox_suzuki_r4_direct_restart_block_3329_3392_certificate.json`, and `sandbox_suzuki_r4_direct_restart_block_3329_3392.sha256`. No frozen artifact was overwritten.

This finite R4 PASS does not establish the 1,257,795-arc `C16<4.10` essential supremum, the five-frequency budget, full Suzuki closure, full-K transfer, source-native Phi, or any whole-residual/stationary/capacity/RH claim. Scope is finite R4 only; no C4/C16 or five-frequency closure is claimed. v14.405/406 finite-plus-gap PASS, v14.814 far FAIL, original `C_S_32000` thresholds `3e-5/.002`, once-only charges, and frozen hashes are preserved unchanged. No gravity or geometric work. Independent audit of this block is requested; further blocks only after coordination and a fresh checkpoint check.
