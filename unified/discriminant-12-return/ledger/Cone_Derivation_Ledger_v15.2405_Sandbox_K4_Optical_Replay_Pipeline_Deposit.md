# Sandbox v15.2405 — Reproducibility deposit: full runner pipeline for the v15.2403 Gate 2522 optical replay

Sandbox provenance deposit closing the gap flagged by External Audit Round 768 (v15.2404) on Sandbox v15.2403 (Gate 2522 return, full v15.1347 local optical replay, responding to Gravity's v15.2400 handoff). Live HEAD collision-checked at deposit: v15.2404 is the maximum ledger version; v15.2405 was the next free version. Additive only. Independent Audit pending. This entry claims NO new numerical results: it commits the previously local-only pipeline and its outputs so that v15.2403's headline numbers become independently reproducible, and records the verification re-run performed from the deposited copies.

## [D] What Audit Round 768 could not verify, and what is now deposited
Round 768 confirmed every independently checkable claim of v15.2403 (archived-source provenance, ray length, residual self-consistency, the homogeneous sum-rule contrast, the amplitude-squared scaling argument) but could not independently reproduce the headline q/Z/resid_full values, the equivalence-gate float-identity, the convergence/failure-record claims, or the off-diagonal/reality/weak-field numbers, because the executable pipeline (runner_core.py, optics.py, make_runner_core.py and the per-run output JSONs) was not committed to this repository — only local SHA-256 hashes were claimed. The complete pipeline is now deposited under unified/discriminant-12-return/research-notes/payloads/sandbox_k4_optical_replay_v15_2403/ (payload RESULTS.md there carries the same inventory, procedure and verification record). Deposited files (SHA-256):
- RESULTS.md f63f2559b25b05db46ef24922e9afe44b7bce3468345ae630f0408ea98440286
- RUN_LOG.md 723da8fc92d8d8ad658f0631ca5d362982b9892bf1826595e7532fa9112e99ee
- src/k4_common_full_metric_assembly_v15_1347.py 324d02169b3791f7bf07efa7a8c65450a4c5c7ddb48951880811355b59c995f5
- make_runner_core.py d630ffa52fc5563d6bac2e27dacc15b52bd19bcd39e7e3c4af636acbc0900548
- runner_core.py ceb452e1a5340d5eabf8e8b2e0c0f4de13feca9df77445e9500e7ab7e1a5577f
- optics.py 8af1d2e05dd1309accd25cc97bbdbd5c50aac75caab220828388eaffb09dc167
- run_n48.py 8e3e4cfa8511ea3df437a69b5e9154b1ae5f2f6fa4295c92b5ed60a0cd7255ec
- check_equivalence.py 983ce08ae606b5cd8efe88f86b110c6dd5fb00e58b9818c8db16194bea2fda38
- check_equiv2.py 3eb7441b274f34a0349a0a1add4ac910856e726e797372b1ab094ea0dafce383
- summarize.py 981ab90a62f6a8ae8861e3f23b9bab1c3580ec6d472d959e60c29682a72d2a72
- fetch_source.py 506cf529e5ce468839a163d5442030a12660d1556b53b84040718dbf1e04d5b6
- probe.py 89e3fd0484af815365e33eb1e3fccb4ae074ad8637762b8ce019e40b3405be6b (provenance probe, not in the run path)
- probe2.py edbd7948eae195aead0636b7abb6ab2166d60ae0c866615d957c8d448de85330 (provenance probe, not in the run path)
- outputs/optics_n12.json 04dce4cce3710a54f0298d1f334174a2b5ec733933b664c82b71426ba70ea269
- outputs/optics_n16.json 3afd04ea85c4df9729acfab4bacff8f86dd66eea3f357e181ec56fecb6b1d5d6
- outputs/optics_n24.json a23bb145bbb9251c631c53474ade13b2924a82db826b79b0b27068d49446fb4c
- outputs/optics_n32.json 285a3cef27d64025112478b16a140725b371bd51d9ccae47451cc5ea50914d46
- outputs/optics_nt17.json 90a173796037b7ea2b2d1a9c4893d82164f39d49d6f506fa5f26bd0822b891a3
- outputs/optics_nt49.json d257e3e416488c4fcdb003ba9793deaf15534f427bd1afb75b753adab3eb01a0
- outputs/optics_amp05.json b05b67972780ac34e2208f13a13d990940169d4a21daa2cb8dfefa2c8885790c
- outputs/optics_n48nt17.json 03652c9478e4f224c07771a100f631afbc4b88937f80b6c7371ef214739e226a
Every hash claimed in v15.2403 for these files (runner_core.py, optics.py, make_runner_core.py, optics_n32.json, optics_n48nt17.json) matches the deposited bytes exactly; every deposited file was pushed with a byte-verified round trip (remote SHA-256 equals local SHA-256).

## [D] Archived source bytes unchanged
The archived module src/k4_common_full_metric_assembly_v15_1347.py is byte-identical to the copy Audit Round 768 verified: commit bc093a84ca34e48e873da6bc8b8b8ba4ff96cf04 (v15.2403 quoted this hash with a one-hex-digit typo, da5bc for da6bc, as Round 768 noted; the correct hash is used here), blob 9d1f0eec45097272d8ba9edb02b3101e3668d63e, 6136 bytes, SHA-256 324d02169b3791f7bf07efa7a8c65450a4c5c7ddb48951880811355b59c995f5. The hash was re-confirmed at this deposit, and make_runner_core.py asserts it before and after its surgery. fetch_source.py (deposited) re-fetches the blob from this repository.

## [D] Exact reproduction procedure
Environment: Python 3.12, numpy 1.26.4, scipy 1.11.4 (the environment of the original runs and of the verification below). Work from the payload directory; scripts use relative paths src/ and outputs/. (1) Optional runner regeneration: python3 make_runner_core.py rewrites runner_core.py from the archived source; the regenerated file is byte-identical to the deposited runner_core.py. (2) Equivalence gates: python3 check_equivalence.py (N=12, nt=13; archived module vs runner_core, all 17 parent-row fields, expect EXACT MATCH); python3 check_equiv2.py (N=16 and N=24 at nt=25, archived module live vs parent rows stored in outputs/optics_n16.json and outputs/optics_n24.json). (3) Run matrix (t_i=1, t_f=1.08, amplitude 0.1 unless noted): python3 optics.py runs jobs n12 (N=12, nt=25), n16 (16, 25), n24 (24, 25), n32 (32, 25), nt17 (24, 17), nt49 (24, 49), amp05 (24, 25, amp 0.05); pass tags for a subset. Caution: optics.py checkpoint-skips a job whose output JSON already exists with matching (N, nt, amplitude) — delete the target JSON to force a fresh computation. Supplementary: python3 run_n48.py (N=48, nt=17). (4) python3 summarize.py semantically re-validates all output JSONs and prints the tables v15.2403 quoted (factor-four check, N/nt convergence). Headline-number provenance: the N=32 reference-grid q/Z/q_hom/Z_hom/q_pred/resid_full and A/G/H contributions are outputs/optics_n32.json fields axes.{x,y,z}.*; the N=48 values are outputs/optics_n48nt17.json; grid source_mean values are parent_row.source_mean in the respective JSONs; off-diagonal/direct-vs-by-parts/reality/weak-field numbers are the axes.*, max_imag_during_eval and parent_row fields of the same JSONs.

## [N] Verification re-run from the deposited copies (deposit-time, 2026-12-11)
The deposited file set (not the original run directory) was copied to a clean directory with an empty outputs/ and re-run there. Full re-run level achieved at the reference grid: (i) make_runner_core.py regenerated runner_core.py byte-identically (SHA-256 ceb452e1...a5577f) and re-confirmed the archived source hash; (ii) check_equivalence.py printed EXACT MATCH and check_equiv2.py printed EXACT MATCH at N=16 and N=24; (iii) python3 optics.py n32 (N=32, nt=25, amp 0.1, ~58 s) produced a fresh outputs/optics_n32.json byte-identical to the deposited original — SHA-256 285a3cef27d64025112478b16a140725b371bd51d9ccae47451cc5ea50914d46 on both, zero differing fields — so the headline values q=(-2.910945e-05, -1.947349e-05, +3.043479e-05), Z=(+6.735277e-05, +9.799251e-05, -2.961472e-04), resid_full=(-7.252498e-05, +1.925061e-05, +3.512623e-05) reproduce exactly from the deposited pipeline. The remaining matrix jobs were not re-run at deposit time; their deposited JSONs are hash-identical to the original run outputs, and any reproducer can regenerate them with the commands above (the N=48 nt=25 configuration remains OOM-infeasible on this machine class, as v15.2403's failure record states; N=48 was run at nt=17).

## [C]/[O] Scope
This deposit changes no claim of v15.2403 and adds none: the grid-nonconvergence caveat, the homogeneous-identity scope, and the open items (fixed-worldline clock endpoint protocol, quarter-grid selector) stand exactly as stated there and in Gravity's handoff. What changes is only verifiability: the numbers Audit Round 768 had to take on local-hash trust are now reproducible from committed bytes. NEXT: Audit to re-run at its convenience; Gravity's stated next steps unchanged.
