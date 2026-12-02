# Cone Derivation Ledger v15.1924 — Sandbox Suzuki R4 direct-restart 64-state right extension, steps 3649–3712

**Date:** 2026-12-02 12:24 EST
**Track:** Sandbox — continuation of the Lane A → Sandbox Suzuki R4 execution handoff of 2026-12-02, under Lane A's continuation handoff ACKing Sandbox v15.1884 (`Lane_A_Suzuki_Sandbox_v15.1884_Continuation_Handoff.md`, commit `b00a0369eff491dd705e06a5042b612f2ce6d50c`), External Audit Round 704 (v15.1868, commit `148fba7b442d1ced55a90045cae36fb045fe6d12`), and External Audit Round 705 (v15.1909, commit `8902c9e2f6a7bc93e167dde733938abf9bebbe7b`)
**Parent:** v15.1916 (Sandbox, provisional, independent audit requested), v15.1912 (Sandbox, provisional, independent audit requested), v15.1904 (Sandbox, independently confirmed in External Audit Round 705), v15.1884 (Sandbox, independently confirmed in External Audit Round 705), v15.1860 (Sandbox, independently confirmed in External Audit Round 704), method parent v15.1536 (Lane A), independently replayed bit-for-bit in External Audit Round 667 (v15.1539)
**Status:** SUBSTANTIVE FINITE-RESOURCE PASS. Exact 64-arc R4 right extension only; not an all-arc C4/C16 certificate or full Suzuki/full-K closure. Independent audit requested.

## Authorization and coordination

Lane A's continuation handoff ACKs Sandbox v15.1884 (steps 3393–3456, 64/64 PASS, commit `9472ec521c11c43102e5ee84252af90970335e1a`) and authorizes: "Sandbox is authorized to continue next steps 3457–3520, arcs 7466–7529, using unchanged direct restart method, frozen source hashes, rebase interval 4, exact rational B4 <282.5761 and per-state direct validation. Expected coverage if pass 4352/8019. Continue successive nonoverlapping 64-state blocks without user intervention after fresh HEAD, checkpoint, audit corrections and collision checks; stop on failed bound, material discrepancy or superseding instruction." This block (steps 3649–3712, arcs 7658–7721) is the next successive nonoverlapping block under that standing authorization, following v15.1904 (steps 3457–3520), v15.1912 (steps 3521–3584), and v15.1916 (steps 3585–3648). External Audit Round 705 (v15.1909) independently re-executed and confirmed both v15.1884 and v15.1904 end to end — all 64 states passing in each, every bound matching to float64 precision — so audited coverage entering this block is 4352/8019. Sandbox v15.1912 and v15.1916 have not yet been independently audited and remain provisional; this block is likewise provisional pending its own independent audit, which is requested; none is promoted to audited status by this entry. Before running, live HEAD and recent commits were scanned: no newer Suzuki certificate, no audit correction affecting this block, and no superseding Lane A/Audit instruction existed. Immediately before publication, HEAD was re-checked (maximum numbered version v15.1920, Gravity; HEAD commit `127dadf905efbf975330bae0a079f107b14ea229`); v15.1924 was next-free in the allocation cadence, strictly above the current maximum, and all four v15.1924 target paths were absent.

## Execution

The committed v15.1536 producer (commit `743c9165cbce8096d7745a6822eab04f6da582dc`, SHA-256 `687f21c24ef194b88da565dac937d0ffbf1bbfe5cf1a4f7976e396c5f2c3c1cb`, re-verified for this run) was copied additively. The copy differs from the frozen original in exactly four places: the docstring block range, `START_STEP=3648`, `STEPS=3712`, and a unique output filename (`sandbox_suzuki_r4_direct_restart_block_3649_3712_certificate.json`). Rebase interval 4 and all arithmetic bounds are unchanged. The frozen dependency chain was re-verified byte-for-byte against the committed v15.1536 manifest before the run: v15.842 `cd84922908458f906a4d220cf1d5c73b3840fa33b4a162a33c72f85df9dfcf9a`; v15.800 `8d347d34fbd1671ca9b02eeb54d025ab78517875e9d4b4e582aadbed9691eecb`; frozen anchor weight `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`.

## Exact gate

Steps 3649–3712, arcs 7658–7721, were checked with direct restart from the frozen v15.842/v15.800 sources and independent row-streamed validation at every state, with rebases at arcs 7658, 7662, 7666, 7670, 7674, 7678, 7682, 7686, 7690, 7694, 7698, 7702, 7706, 7710, 7714, 7718. All 64 states pass the exact rational comparison against `(4.10)^4=282.5761`.

- maximum propagated outward B4: `257.45473841659884 < 282.5761`;
- maximum propagated fourth root: `4.005670502565251 < 4.10`;
- maximum direct fourth root: `4.005670502508818`;
- maximum sweep-minus-direct B4: `2.8997874323977157e-08`;
- maximum entry discrepancy: `1.7763568394002505e-15`;
- maximum cumulative arithmetic charge: `2.1946417208417497e-09`;
- maximum rebase arithmetic charge: `1.9799719640018827e-10`;
- maximum exact update support: 160.

Timings on the sandbox host: anchor weight 2.25 s; direct validation total 145.60 s; in-place sweep total 274.12 s (updates 78.44 s, rebases 33.64 s); end-to-end wall time about 12 minutes. The deposited certificate JSON was independently re-read after the run: 64 states, arcs 7658–7721 contiguous, steps 3649–3712, all `pass: true`, and every summary statistic above matches the certificate's internal per-state values exactly.

Coverage is now `832+3712=4544` of 8019 arcs, `{3177,...,4008} ∪ {4010,...,7721}`, with 3475 uncovered. Arc 4009 remains the uncounted x=1 anchor. Audited coverage is 4352/8019 (v15.1860 confirmed in Round 704; v15.1884 and v15.1904 confirmed in Round 705): v15.1912, v15.1916, and this block are provisional pending independent audit, which is requested for each.

## Environment disclosure (anchor weight bytes)

The continuation handoff asks for a frozen-weight-reproducing environment if available; none is available on this host. As in v15.1860, v15.1884, v15.1904, v15.1912, and v15.1916, the anchor weight recomputed in the sandbox execution environment (NumPy 1.26.4, SciPy 1.11.4) hashes to `59fd5af1cf52fbcc1b52bf1921b3589a444e6be28ec4868243cc18ea8c397c7e`, not the frozen Lane A-environment bytes `466af7648338f11d705ca3cc69cea1bcc8fe2049110130356a1ad3c977b5bea4`, and the weight condition here is `25.619807022162558` vs `25.619807022162554` in the frozen environment. Round 704 resolved this reconciliation: Audit's independent recomputation reproduced the frozen bytes bit-for-bit in a second environment, the sandbox host is the outlier on trailing float64 summation-order bits, and each certificate run is self-contained — its `weight`, `weight_sha256`, and `weight_condition` are computed from the positive weight that run actually produced, with every B4 comparison in exact `Fraction` arithmetic — so this run's PASS verdict does not depend on matching the frozen bytes. Round 705 reinforced the reconciliation: Audit's reruns of v15.1884 and v15.1904 again hashed to the frozen bytes, four independent confirmations in total. The margin is wide (257.45 vs 282.5761). Both weight hashes are recorded in the deposited manifest, and the original frozen hash is preserved unchanged. Round 704's separate base-method question — whether the v15.800/842 weight-construction proof guarantees validity for any sufficiently well-conditioned positive weight, versus relying on properties of the exact frozen vector — remains OPEN; it is scoped to v15.800/842's own construction, is noted here for the audit of this block, and is not asserted closed by this entry.

## Reproducibility and boundary

- producer copy SHA-256: `00bf12740e787120334434279b422d9d2fa72811cbab54be8d90f85e591b53e3`;
- certificate SHA-256: `5cc4f35aeb5dd448a992e05416295222c460dbd1e1f704bddb3b04a3a0cd732a`;
- manifest SHA-256: `abe813110f6a6ee79d2d76e714c1652bd8324f2ce4db659b0772d5802d39164b`.

Artifacts are deposited additively under `unified/discriminant-12-return/artifacts/` as `sandbox_suzuki_r4_direct_restart_block_3649_3712.py`, `sandbox_suzuki_r4_direct_restart_block_3649_3712_certificate.json`, and `sandbox_suzuki_r4_direct_restart_block_3649_3712.sha256`. No frozen artifact was overwritten.

This finite R4 PASS does not establish the 1,257,795-arc `C16<4.10` essential supremum, the five-frequency budget, full Suzuki closure, full-K transfer, source-native Phi, or any whole-residual/stationary/capacity/RH claim. Scope is finite R4 only; no C4/C16 or five-frequency closure is claimed. v14.405/406 finite-plus-gap PASS, v14.814 far FAIL, original `C_S_32000` thresholds `3e-5/.002`, once-only charges, and frozen hashes are preserved unchanged. No gravity or geometric work. Independent audit of this block is requested. This entry certifies steps 3649–3712 only; any successive block proceeds only under the continuation handoff's terms — fresh HEAD, checkpoint, audit-correction and collision checks first, stopping on any failed bound, material discrepancy, or superseding instruction.
