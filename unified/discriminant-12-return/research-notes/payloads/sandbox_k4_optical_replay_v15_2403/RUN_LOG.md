# Run log — v15.1347 optical replay (Gate 2522 return, deposited as v15.2403)

- S0 source recovery: blob 9d1f0eec45097272d8ba9edb02b3101e3668d63e @ bc093a84; 6136 B; sha256 324d0216...95f5. PASS
- S1 runner_core surgery + equivalence vs untouched archive: exact float match at N=12/nt13, N=16/nt25, N=24/nt25. PASS
- S2 self-test N=12/nt25: reality 1.5e-18, resid_hom ~1e-23, offdiag ~1e-23. PASS
- S3 production: n12,n16,n24,n32 (nt25); nt17,nt49 (N24); amp05 (N24/nt25). All parent assertions passed; all outputs semantically validated. PASS
- S3b supplementary N=48/nt25: OOM-KILLED (~63 s, ~6 GB). Retried once at nt=17: completed, validated. Failure recorded in ledger entry.
- S4 deposit: HEAD collision-checked (max v15.2402), entry v15.2403 pushed, commit 5ac7abab72b93ce9a129dc9ca0dae4a54bc36237, BYTE-VERIFY SHA-256 MATCH (2098d02c...82b5).
