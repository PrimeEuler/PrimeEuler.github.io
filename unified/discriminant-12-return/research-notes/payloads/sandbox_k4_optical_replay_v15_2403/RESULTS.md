# K4 local optical replay — runner pipeline for Sandbox v15.2403 (Gate 2522 return)

Provenance/reproducibility payload deposited by the Sandbox to close the gap
flagged in External Audit Round 768 (ledger v15.2404): v15.2403's headline
q/Z/resid_full numbers rested on a runner pipeline that existed only in a local
run directory. Everything an independent reproducer needs is here: the archived
source, the runner built from it, the evaluation driver, the equivalence-gate
checks, and the per-run output JSONs the headline numbers were read from.
No new results are claimed by this deposit.

## Archived source provenance

- `src/k4_common_full_metric_assembly_v15_1347.py` — the archived v15.1347
  module, recovered unmodified from commit
  bc093a84ca34e48e873da6bc8b8b8ba4ff96cf04 (note: v15.2403 quoted this hash
  with a one-digit transcription typo, `...da5bc...` for `...da6bc...`; the
  correct hash is the one shown here, as Audit Round 768 confirmed), blob
  9d1f0eec45097272d8ba9edb02b3101e3668d63e, 6136 bytes, SHA-256
  324d02169b3791f7bf07efa7a8c65450a4c5c7ddb48951880811355b59c995f5.
  `fetch_source.py` re-fetches the blob from the repo and rewrites `src/`
  (it asserts nothing itself; verify the SHA-256 after running it).
  `probe.py` / `probe2.py` are the one-off provenance probes used to locate
  the commit/blob; kept for the record, not part of the run path.

## File inventory (SHA-256)

- src/k4_common_full_metric_assembly_v15_1347.py  324d02169b3791f7bf07efa7a8c65450a4c5c7ddb48951880811355b59c995f5
- make_runner_core.py  d630ffa52fc5563d6bac2e27dacc15b52bd19bcd39e7e3c4af636acbc0900548
- runner_core.py  ceb452e1a5340d5eabf8e8b2e0c0f4de13feca9df77445e9500e7ab7e1a5577f
- optics.py  8af1d2e05dd1309accd25cc97bbdbd5c50aac75caab220828388eaffb09dc167
- run_n48.py  8e3e4cfa8511ea3df437a69b5e9154b1ae5f2f6fa4295c92b5ed60a0cd7255ec
- check_equivalence.py  983ce08ae606b5cd8efe88f86b110c6dd5fb00e58b9818c8db16194bea2fda38
- check_equiv2.py  3eb7441b274f34a0349a0a1add4ac910856e726e797372b1ab094ea0dafce383
- summarize.py  981ab90a62f6a8ae8861e3f23b9bab1c3580ec6d472d959e60c29682a72d2a72
- fetch_source.py  506cf529e5ce468839a163d5442030a12660d1556b53b84040718dbf1e04d5b6
- probe.py  89e3fd0484af815365e33eb1e3fccb4ae074ad8637762b8ce019e40b3405be6b
- probe2.py  edbd7948eae195aead0636b7abb6ab2166d60ae0c866615d957c8d448de85330
- outputs/optics_n12.json  04dce4cce3710a54f0298d1f334174a2b5ec733933b664c82b71426ba70ea269
- outputs/optics_n16.json  3afd04ea85c4df9729acfab4bacff8f86dd66eea3f357e181ec56fecb6b1d5d6
- outputs/optics_n24.json  a23bb145bbb9251c631c53474ade13b2924a82db826b79b0b27068d49446fb4c
- outputs/optics_n32.json  285a3cef27d64025112478b16a140725b371bd51d9ccae47451cc5ea50914d46
- outputs/optics_nt17.json  90a173796037b7ea2b2d1a9c4893d82164f39d49d6f506fa5f26bd0822b891a3
- outputs/optics_nt49.json  d257e3e416488c4fcdb003ba9793deaf15534f427bd1afb75b753adab3eb01a0
- outputs/optics_amp05.json  b05b67972780ac34e2208f13a13d990940169d4a21daa2cb8dfefa2c8885790c
- outputs/optics_n48nt17.json  03652c9478e4f224c07771a100f631afbc4b88937f80b6c7371ef214739e226a
- RUN_LOG.md  723da8fc92d8d8ad658f0631ca5d362982b9892bf1826595e7532fa9112e99ee

## Reproduction procedure

Environment used for the original runs and the verification re-run:
Python 3.12, numpy 1.26.4, scipy 1.11.4. Work from this payload directory
(the scripts use relative paths `src/`, `outputs/`).

1. (Optional) Regenerate the runner from the archived source:
   `python3 make_runner_core.py`
   It asserts the archived source SHA-256 before and after, and rewrites
   `runner_core.py`. The regenerated file is byte-identical to the deposited
   `runner_core.py` (SHA-256 ceb452e1...a5577f).
2. Equivalence gate (runner_core vs untouched archived module, parent rows
   float-identical, all 17 fields):
   `python3 check_equivalence.py`  (N=12, nt=13; expect `EXACT MATCH`)
   `python3 check_equiv2.py`       (N=16 and N=24 at nt=25, archived module
   live vs the parent rows stored in outputs/optics_n16.json / optics_n24.json)
3. Run matrix (amplitude 0.1 unless noted; t_i=1, t_f=1.08):
   `python3 optics.py` runs all seven standard jobs — n12 (N=12, nt=25),
   n16 (16, 25), n24 (24, 25), n32 (32, 25), nt17 (24, 17), nt49 (24, 49),
   amp05 (24, 25, amplitude 0.05) — or pass tags to run a subset, e.g.
   `python3 optics.py n32`. NOTE: optics.py checkpoint-skips a job whose
   output JSON already exists with matching (N, nt, amplitude); delete the
   target JSON first to force a fresh computation.
   Supplementary: `python3 run_n48.py` (N=48, nt=17, amplitude 0.1).
4. `python3 summarize.py` re-validates every output JSON semantically
   (parent residual gates, weak-field bounds, resid_hom and off-diagonal
   bounds) and prints the comparison tables, including the factor-four
   amplitude check and the N/nt convergence tables quoted in v15.2403.

## Which output file each v15.2403 headline number comes from

- Reference grid N=32, nt=25, amp 0.1 (the headline q/Z/q_hom/Z_hom/q_pred/
  resid_full per axis, and contributions A/G/H): `outputs/optics_n32.json`,
  fields `axes.{x,y,z}.{contrib_A, contrib_G, contrib_H, q_byparts,
  Z_byparts_final, q_hom, Z_hom_final, q_pred_crossaxis, resid_full}`.
- N=48, nt=17 supplementary values: `outputs/optics_n48nt17.json`, same fields.
- Grid sweep source_mean values (N=12..48): `parent_row.source_mean` in
  optics_n12/n16/n24/n32/n48nt17.json respectively.
- nt sweep and amplitude ratio: optics_nt17.json, optics_n24.json,
  optics_nt49.json, optics_amp05.json (ratios computed by summarize.py).
- Off-diagonal bound, direct-vs-by-parts discrepancies, reality bound,
  weak-field maxima: `axes.*.{q_offdiag, q_direct_minus_byparts,
  Z_direct_minus_byparts}`, `max_imag_during_eval`, and `parent_row` fields
  of the same JSONs.

## Verification performed at deposit time (2026-12-11)

The deposited copies (not the original run directory) were copied to a clean
directory with an empty `outputs/` and re-run:

- `make_runner_core.py` regenerated `runner_core.py` byte-identically
  (SHA-256 ceb452e1...a5577f) and re-confirmed the archived source SHA-256.
- `check_equivalence.py`: EXACT MATCH (all 17 parent-row fields, N=12).
- `check_equiv2.py`: EXACT MATCH at N=16 and N=24.
- `python3 optics.py n32` (reference grid, ~58 s): the freshly computed
  `outputs/optics_n32.json` is **byte-identical** to the deposited original
  (SHA-256 285a3cef...14d46 both), i.e. every stored float — including the
  headline q = (-2.910945e-05, -1.947349e-05, +3.043479e-05),
  Z = (+6.735277e-05, +9.799251e-05, -2.961472e-04) and
  resid_full = (-7.252498e-05, +1.925061e-05, +3.512623e-05) — reproduces
  exactly from the deposited pipeline on this environment.
