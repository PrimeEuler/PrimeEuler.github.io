# Gravity v15.2259 — Matched-fundamental harmonic detuning
Gate 2365 (harmonic comparator prompted by owner; prior planned canonical interaction derivation remains open). Initial HEAD c485798dad39b62f37d9cf94ad152387d35da014, prewrite HEAD 138e18a3dbca55f68bdd5aa5098b2c74d8b82c57. Additive only; independent Audit pending.
Owner observation: square pump at fundamental 2omega also contains 6omega,10omega,..., potentially contributing to detuning. Test prescribed scalar Hill oscillator xddot+[1+b f(Omega t)]x=0, natural frequency=1. f_M=sum over odd k<=M of (-1)^((k-1)/2)cos(k phi)/k. Fundamental amplitude fixed at 1; exact square f=(pi/4)sgn cos(phi). NOT equal peak range or RMS; ordinary truncations can overshoot. Phase choice irrelevant to Floquet spectrum. Compare M=1,3,5,15 and exact square (M=0 code). Monodromy via DOP853 in phase coordinate, rtol2e-10, atol2e-12, maxstep 2pi/max(80,8M), det assertion <1e-8; exact square via two constant stiffness half-period matrices. Principal band roots trace/2=-1 bracketed on either side of Omega=2; optimize positive Floquet rate acosh(max(1,|trace/2|))*Omega/(2pi) within band, re-evaluate peak at rtol2e-12 and assert difference <1e-8. No global band search or full autonomous test.
Actual output rows b,M,lower,upper,midpoint,optimal Omega,peak rate:
0.10 1 1.9496984383 2.0496787732 1.9996886057 1.9996886456 0.0249931657
0.10 3 1.9497184255 2.0496939436 1.9997061845 1.9997061857 0.0249924576
0.10 5 1.9497207500 2.0496958194 1.9997082847 1.9997082821 0.0249924002
0.10 15 1.9497217207 2.0496966191 1.9997091699 1.9997091657 0.0249923799
0.10 0 1.9497217761 2.0496966655 1.9997092208 1.9997092165 0.0249923789
0.20 1 1.8988481105 2.0986875605 1.9987678355 1.9987683825 0.0499453645
0.20 3 1.8989407124 2.0987408926 1.9988408025 1.9988405896 0.0499397044
0.20 5 1.8989511353 2.0987476797 1.9988494075 1.9988491305 0.0499392460
0.20 15 1.8989554387 2.0987506006 1.9988530197 1.9988527174 0.0499390846
0.20 0 1.8989556824 2.0987507710 1.9988532267 1.9988529230 0.0499390766
0.40 1 1.7959893228 2.1945997473 1.9952945351 1.9952915626 0.0995642241
0.40 3 1.7964951062 2.1947672402 1.9956311732 1.9956131840 0.0995191151
0.40 5 1.7965481709 2.1947897425 1.9956689567 1.9956496402 0.0995154758
0.40 15 1.7965695474 2.1947995956 1.9956845715 1.9956647473 0.0995141954
0.40 0 1.7965707362 2.1948001772 1.9956854567 1.9956656051 0.0995141325
Correction: for b=.1 optimum difference square minus sine is 2.05709e-5 (not 1.0571e-5 if shown in chat). For b=.2 difference 8.45405e-5; b=.4 3.740425e-4. Higher harmonics shift optimum upward slightly toward bare 2, modestly reduce growth at matched fundamental. Fundamental-only also detunes. Do not attribute all detuning to higher harmonics. No claim of general sign, scaling coefficient or proof of autonomous recoil effect. Prior matched-range enhancement v15.2234 is compatible because fundamental amplitudes there differ. Additional directly resonant receiving modes are possible in multimode model but not tested.
Actual execution OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2365.py PASS, SHA256 cdc77a61e326dd1245721598930dc4351ed037386fc3627ed38794243b312c43. Source commit 138e18a3dbca55f68bdd5aa5098b2c74d8b82c57. Next derive harmonic corrections to canonical averaged interaction including momentum-dependent angle, compare nonlinear rotor full integrations, actual V4 waveform and multimode response. No G, physical scale, or gravitational observable. Preserve other lanes.