# Gravity v15.2549 — Local tensor-wave solid response and resolved continuum Z quarter channel (2671–2674)

Prewrite HEAD 53c8dd71c349ad91a52312467a51eaaf3c1d604b; latest version v15.2548 (Audit Round 794). Atomic additive commit with expected HEAD lease. Results SHA256 99d3493bc04357830cbe3c5a74e43b2453f46e99f11f9dd969a0e7144af48bb6, Git blob 0744b0ba5b26db7e247e4f1b580b4e3d48b69e8d.

Parents v15.2539, v15.2543; v15.2544 Audit Round 793 independently reproduced corrected Weyl jets and streaming runs; v15.2547 Sandbox trace-discriminator return and v15.2548 Audit Round 794 checked local matrices and controls (not production ray reintegration). Sandbox time refinements were memory-blocked; its archived data do not resolve the solid quartic or include later solid events. This additive entry addresses the continuum **linear prescribed-source** normal-frame solid stress, not full nonlinear metric/ray closure. Frozen A=.1, kappa=C=1, eta_s=3/4, a=t/sqrt3, initial B=0 and E=.1(chi_y,-chi_x,0), chi=f(x)f(y/2)f(z), f=(1-x²)^3 inside |x|<1 and zero outside. No new scale or G, no arithmetic-unity identification, no modification of frozen files or Suzuki.

## 2671 [D] Local tensor PDE, including causal locality
Let s=ln(t), S=STF(T_EM) in the unscaled conformal Maxwell fields, and U=t² STF(T_solid), with the v15.2543 normal-frame solid U=STF(2 Hess P-sym grad v-h-2 diag(sh)). In Fourier space split S into scalar L=(3 Tnn-r)/2 STF(nn), vector V=n⊗Tp+Tp⊗n, TT H; the mean is STF(Tbar). These are the standard orthogonal STF sectors. The streaming mode forces for U are respectively -18 L,-18 V,-18 H,-18 Sbar, times exp(-2s) with zero initial U,U_s. Hence the actual continuum solid equation is the **local** tensor wave equation

U_ss+2 U_s+2 U+A U=-18 exp(-2s) S,
A M=-3 Δ M+(3/2) STF[grad(div M)+grad(div M)^T].

Proof: A(q) M=3 k² M-(3/2) STF[q⊗(Mq)+(Mq)⊗q]. For scalar STF(nn), the second term is 2 k² times that tensor; for vector, 1.5 k² times; for TT, zero. Thus eigenvalues k²,1.5k²,3k² and zero at q=0, matching all four frozen response propagators, including the homogeneous shear. No inverse spatial operator remains in the combined constitutive strain. In log time characteristic speeds 1,sqrt(3/2),sqrt3; in conformal time xi=sqrt3 s they are 1/sqrt3,1/sqrt2,1. This is an identity in the specified model.

Domain of dependence: write D=partial_s²+2partial_s+2 and B=-Δ; the commuting principal symbol satisfies (A-B)(A-1.5B)(A-3B)=0 on STF tensors by the above sector calculation (also k=0). Consequently product of three scalar damped wave operators (D+B)(D+1.5B)(D+3B) acting on U equals a local differential operator on its forcing (polynomial division by D+A). Factor sequentially into scalar causal waves; initial jets through order five agree locally by original second-order equation with zero initial U,U_s and local source jets. This gives finite propagation with maximum log-time speed sqrt3, also for distributional solutions by scalar wave uniqueness. Maxwell obeys wave speed sqrt3 in s; its initial E is globally weakly divergence-free (mixed derivatives of chi commute), so continuum transverse projection changes nothing. For a center event s<1/sqrt3 the full backward propagation through solid and Maxwell only sees the initial interior polynomial: at intermediate u, backward solid radius sqrt3(s-u), plus Maxwell radius sqrt3 u. Initial interior ball of radius 1 fits |x|,|z|<1 and |y|<2; no periodic wrap for this region. Therefore polynomial replacement of the initial bump is exact for this continuum center solution, not a smoothing or a finite-band extrapolation. Finite retained stress is nonlocal and does NOT share this identity with the polynomial forcing.

## 2672 [D/N] Rational polynomial calculation and independently integrated hierarchy
E(s)=sum_j (3s²)^j Δ^j E0/(2j)! and B(s)=-sqrt3 sum_j 3^j s^(2j+1) Δ^j curl E0/(2j+1)! terminate spatially. Exact rational polynomial computation using B/sqrt3; its square carries factor 3. E=0 and Bx=By=0 exactly at center, Bz agrees term-by-term with v15.2533's independent Kirchhoff polynomial after xi=sqrt3 s substitution. S=STF[-EE^T-BB^T]. Set V=e^s U, so V_ss+(1+A)V=-18e^-s S. Let M_p(s)=[A^p S](0,s), 18 nonzero layers, A^18S=0. Exact rational Taylor coefficients from sin(sqrt(1+A)d)/sqrt(1+A) expansion, binomial (1+A)^l and integration of u^m e^-u. For time power n=m+j+2l+2, contribution to V(0,s) coefficient -18 (-1)^(l+j) binom(l,p) M_{p,m} (m+j)!/[j! n!]. Compute through n=60 in QQ. Independently integrate the closed hierarchy V_p''+V_p+V_{p+1}=-18e^-s M_p, V_p(0)=V_p'(0)=0, V_18=0, scaled by s_end^(2p) and independent DOP853 integration in tau=s/s_end. Max absolute component discrepancy over t=1.005,1.01,1.02,1.04,1.06,1.1,1.2,1.4 is 2.06e-18; order40 vs order60 max 1.393e-28 (at 1.4). The ODE and Taylor share the exact polynomial moments, but use independent time integration.

Analytic series tail (not a rounded-decimal interval computation): on complex |s|=1, use |e^-u|<=e<3, binom(p+l,p)<=2^(p+l), (2p+2l+1)! >= (2p+1)!(2l)!, cosh(sqrt2)<3. Bound each V component by M=162 max_i sum_{p,m} abs(M_{p,m,i}) 2^p/(2p+1)!, exactly rational, <2.434e10. Cauchy coefficient tail after degree60 is <= M |s|^61/(1-|s|); physical solid=e^-3s V for real s>=0 only reduces it. At t=1.02 bound ~3.126e-94; t=1.06 ~1.2703e-65; t=1.4 ~5.108e-19. Displayed values evaluated at 75-digit precision then rounded to float; no directed decimal-rounding certificate claimed.

## 2673 [D/N] Resolved signed Z quarter channel and positivity
Qhat_z=-(Pxx-Pyy)/12. Maxwell center Sxx=Syy exactly for the causal interval; Qhat_z(total)=Qhat_z(solid). The exact series for e^(3s) Qhat_z begins 27/320 s^4 -27/1600 s^5 -23931/32000 s^6 +6471/44800 s^7 +5721831/1792000 s^8. In epsilon=t-1, Qhat_z=27/320 epsilon^4 -351/800 epsilon^5+O(epsilon^6), independently reproducing the prior quartic coefficient and adding fifth order.
Exact rational lower bound on 0<s<=3/50: subtract sum of absolute higher coefficients times (3/50)^(n-4) and the bounded tail M/6*(3/50)^57/(1-3/50) from 27/320. Result >0.08059. Hence Qhat_z >=0.08059 e^(-3s)s^4>0 throughout this early interval (1<t<=exp(.06)), not just sampled endpoints.

t, continuum solid Qz, Qz/(t-1)^4:
1.005,5.137271379116372e-11,.08219634206586196
1.01,8.004854953633814e-10,.08004854953633814
1.02,1.213588059431596e-8,.07584925371447473
1.04,1.7371258324029227e-7,.06785647782823917
1.06,7.831967088039826e-7,.060431844815122114
1.1,4.7336044373474146e-6,.04733604437347414
1.2,3.8646080073887105e-5,.024153800046179442
1.4,.00013274860296382568,.00518549230327444
At t=1.02 solid STF diag=(-1.2847309198378687e-7,1.715747514800464e-8,1.1131561683578222e-7); total Qhat=(-.0004551691112862944,.0004551569754057001,1.213588059431596e-8). At t=1.04 total Qhat=(-.001617023261176898,.0016168495485936578,1.7371258324029227e-7), t=1.06 (-.003193825083323153,.0031930418866143494,7.831967088039826e-7). This lifts the Maxwell-only equal transverse-pressure degeneracy in the model, not a new measurement or nonlinear gravitational prediction. Full local Ricci/Weyl balance still needs continuum Weyl denominator, independent curvature closure and ray sensitivity.

## 2674 [N/O] Matched retained-leakage diagnostic — successful sign recovery, nonmonotonic spatial error
With h_c(d)=sin(sqrt(1+c k²)d)/sqrt(1+c k²), h0=sin(d), d=s-u, original solid Qz = (3/2)t^-2 integral exp(-d-2u)[sum sectors h_c times (Sxx-Syy)+mean h0]du. Algebraic subtraction of h0 times the actual retained Maxwell conformal xx-yy stress at EACH SOURCE TIME, not initial-only or instantaneous endpoint subtraction, leaves h_c-h0 in nonzero modes and zero homogeneous residual. In continuum this removes exactly zero due to local Maxwell symmetry. In finite band it is a diagnostic, not original finite-band evolution. Using frozen cone2667 Source with m8:
N,t,raw,corrected,relative corrected error:
48,1.02,-1.8291086775364726e-7,1.3890555689194815e-8,+14.46%
48,1.04,-5.036738718149641e-7,1.985893293857121e-7,+14.32%
48,1.06,-4.937171244150064e-7,8.936281355790133e-7,+14.10%
64,1.02,-1.359404469351939e-8,1.2440284558712682e-8,+2.51%
64,1.04,9.280653792496664e-8,1.7774421512310445e-7,+2.32%
64,1.06,6.555472010908163e-7,7.991421193073416e-7,+2.04%
96,1.02,-1.2756152122109609e-8,1.2993419854232129e-8,+7.07%
96,1.04,1.0437775767443708e-7,1.8477587641138316e-7,+6.37%
96,1.06,6.980696330383954e-7,8.251993450727934e-7,+5.36%
All 9 corrected values positive and closer to continuum. Sector decomposition residual <=2.81e-18, raw minus common-kernel leakage minus corrected residual <=1.38e-21. N64 t=1.06 m16 corrected 7.991421193073407e-7; m8 difference ~9e-22. Only this endpoint refined. N96 improves on N48 but is worse than N64; no monotone spatial convergence, no error bound inferred from these sampled bands. Even corrected finite-band values are not exact and cannot substitute for full-curvature/ray results.

Provenance: cone2671_local_solid.py SHA256 5dd0134a2a012ca1a658676bf94f64ece70e99efb58daf9cb14e6ec80017351f Git blob ab3454d50de310521177885e791af9412181e4e8; cone2672_matched_leakage.py SHA256 4abf444f1f10d5dbe36ae16f07db8cdedd6d83a43233342eae61bc078b80cf34 Git blob de674839fa6687342ecd42c0a35ec685eca4012c. Uses unchanged cone2667_streaming_green.py SHA256 6c9aa75c684eafb9449dbe46ca97360e747e9d22bcdc1ef7d7dc1a45d8137c06. Raw output cone2671_2672_results.txt deposited alongside. Reproduce: python cone2671_local_solid.py; python cone2672_matched_leakage.py N 8 1.02 1.04 1.06 (N=48,64,96); python cone2672_matched_leakage.py 64 16 1.06. Independent audit requested; Sandbox return v15.2547 accepted within stated limits. Next: continuum finite-time Weyl via local+screened nonlocal decomposition, and equivalence-checked streaming full curvature/ray extraction above archived bands, using this exact solid numerator as a reference; do not force tiny Z resolution with existing finite-ray noise. No new full-field runs, no resolution of G or other physical parameter.
