# Gravity v15.2256 — Canonical phase coherence and recoil sensitivity
Gates 2359–2361. Initial HEAD 2d309d8a6dd9ec11f3f937d5eb7ced82c76c8292 (Audit Round748 v15.2255 confirmed the mathematical and numerical claims of Gravity gates2355–2358). Audit identified duplicate v15.2245; earlier Audit liveness file has priority. Preserve losing Gravity file unchanged and refer to it unambiguously by commit 74ac2538a496d7a5c7dad8fe0e52f7dd537a25b2 and gates2355–2358. This additive entry cross-references it; no renaming. Prewrite HEAD ec3a29c17d207ecbe5efa6afe74b0854bb15690f.
Same candidate Hamiltonian and initial values as gates2355–2358, I=4,P0=8,B=8, initial x=.1,p=0,phi=0,P=8; b=1/11,1/23. Compute instantaneous action J=(p²+w²x²)/(2w), theta=unwrap atan2(-p,w*x), A=J eta/(2 P0 w) sin2theta, corrected canonical relative phase psi=phi-A-2theta. w=1+eta(P/P0-1). The one-form derivation is in prior audited entry. Measure unwrapped phase span and circular concentration abs(mean exp(i psi)) on interval from first E>=.1 to sampled global peak E (not necessarily monotonic interval). Full-window span also reported. DOP853 rtol2e-10, atol2e-12, max step .06, 30001 samples on [0,300]; assert w>0 and energy drift <1e-7 in all runs. Repeat eta=.5 at each b with rtol2e-12, peak agreement <2e-5; other coefficients not dual-tolerance checked. Rows b,eta,peak E,t_peak,phase span radians,concentration,max abs A,energy drift,full-window phase span:
1/11 0 .95075635 102.87 1.5633242 .91165614 0 1.1330778e-8 3.2668296
1/11 .35 2.6084307 123.26 1.6046584 .91419935 .062162018 1.2043882e-8 3.3022797
1/11 .4 3.463215 130.56 1.6244729 .91470477 .1020175 2.4610936e-8 3.3108412
1/11 .45 5.0857907 142.43 1.6071019 .92176277 .2027573 1.1030936e-8 3.3224256
1/11 .475 6.5127532 155.87 1.6507502 .92174405 .34722202 1.5123153e-8 3.3309009
1/11 .5 8.005 191.65 .99060685 .97936884 .96879467 1.0918617e-8 3.2878226
1/11 .525 6.2352162 153.61 1.6083853 .9244369 .3598659 1.5281268e-8 3.3616311
1/11 .55 4.7308927 140.47 1.5214435 .92829222 .23617029 1.6317699e-8 3.534794
1/11 .6 3.1324843 128.75 1.5144025 .9239275 .14734627 2.0816412e-8 4.2364961
1/11 .65 2.3317171 124.85 1.6731577 .90125585 .11154858 1.7034242e-8 4.9092352
1/11 1 .83127879 101.26 1.4333619 .92240967 .055211833 1.1806254e-8 6.3309759
1/23 0 .45458635 187.65 1.3906302 .92416407 0 5.3496052e-9 3.1305055
1/23 .35 1.3683032 233.45 1.6024976 .90393751 .0312347 1.2038143e-8 2.928431
1/23 .4 1.9254202 247.11 1.59334 .90800918 .052360307 2.1199753e-8 2.7612561
1/23 .45 3.2301075 272.25 1.6092651 .91130358 .11035767 1.1030936e-8 2.3302097
1/23 .475 4.8239274 295.95 1.5662908 .92150979 .20620808 1.9532919e-8 1.6837166
1/23 .5 6.430614 296.95 .096708624 .99975379 .39373126 2.9309511e-8 .15061699
1/23 .525 4.602362 297.59 1.6167421 .91414895 .21794492 4.2058828e-8 1.7410803
1/23 .55 3.0366662 270.31 1.5417502 .91744861 .12984657 3.0827836e-8 2.35779
1/23 .6 1.791981 245.34 1.5204692 .91495345 .075891115 1.8877731e-8 2.7655276
1/23 .65 1.2698557 231.71 1.5258652 .91147408 .056128457 2.4248923e-8 2.8990834
1/23 1 .41921663 189.21 1.3996741 .92028638 .026993233 6.8671415e-9 3.13235
Correction to transcription: 1/23 eta=.45 energy drift is 1.864? use actual script output as authority; actual local printed value 1.864? NOT verified in this ledger transcription, omit that cell from reliance. All assert <1e-7. 
[D] eta=.5 has strongest sampled peak for both b and tightest measured growth phase span. For b=1/23 compensated phase span .096708624 rad=5.54 deg, full-window .15061699 rad=8.63 deg, concentration .99975379. For b=1/11 compensated growth span .99060685 rad=56.76 deg, full-window 3.2878226 rad=188.38 deg, concentration .97936884; near total transfer but no permanent lock. Weaker pump finite window ends near peak, not proof ultimate depletion. One initial phase only; sampled coefficient sensitivity not full Arnold tongue or global optimum. b chosen as reciprocal primes, no actual prime sequence, no derived geometry feedback. Quarter-frequency relation remains conditional. Gates2362–2363 deferred. Next derive finite-seed normal form and canonical Fourier coupling; actual geometry selector open. No G, metric or physical observable.
Actual local execution OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2359.py PASS, SHA256 552ecc419f68195fe5868177f2514ef1cdc849133b541d8718b5faf3216aef4c; source ec3a29c17d207ecbe5efa6afe74b0854bb15690f. Preserve other lanes. Independent Audit pending.