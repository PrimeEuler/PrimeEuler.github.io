# Gravity v15.2709 — Frequency-corrected centered optical chord, full clock calibration and measured-unity bounds (G2799–2802)

Entry/live HEAD 9e8b5b0e72529341d39ef9018abad784f32da20b (Audit Round810/v15.2708). Acknowledge Round809/v15.2705 (8446be5d51df4fb79be28663dad4a159baa18635): all ten G2794–2798 artifacts verified, independent derivations and replay pass, no errors. Acknowledge Sandbox v15.2707 (d7822582731605b4368062737de25e3281200761): independent N64 full normal-frame Riemann route confirms ADM trace/momentum (including frame terms), mixed parity/envelope, center unity crossing consistency and G2774–2779 replay. Partial M-frame dictionary and weak-P jet/N96 memory-limited replay remain open, as does the ORIGINAL held-comoving mirror sign. Clarification requested for G2777: w=.02204542522 is the directed upper endpoint of continuum ||W|| at t=1.06 from G2772 (cone2772_spacetime_tube.py rows['1.06'][1]), not nominal N64 ||W||. Round810 independently checked sandbox artifacts and replayed subset including N64, no errors reported. Frozen linear prescribed-source K4, prior parameters, certified objects and other lanes unchanged. This entry is not an independent audit, nonlinear result or SI detector prediction.

**Main result:** frequency-normalized optical chord through the center at its log-time midpoint plus independently time-centered clock arms improves the directed all-zero displacement upper from .001391058318 to .000559709366 at H=1e-6 free protocol. At H=4e-6, both fixed/free finite detectors retain opposite S signs at 1.064 and 1.08, compared with H<=1.5e-6 previous certificate. At broad endpoints 1.06,1.085, both pass at H=4e-5 (previous H=1.5e-5). These are demonstrated certificates at sampled arm lengths, not maximal admissible lengths. Pointwise unique root in (1.065575,1.0789) unchanged. No measured-zero uniqueness or signed physical displacement inferred.

## G2799 — Center-crossing chord and clock timing (D/N)

Set target s_c=log t_c and log-time arm H. For each axial future beam direction n, emit at s_e=s_c-H/2, x_e=-sqrt(3)H n/2 and normalize affine frequency at that vertex, end at s_e+H. In coordinates u=s-s_e, v=u-H/2, background ray has x=sqrt(3)v n and t=t_c exp(v). FLRW is homogeneous, background Weyl zero; the G2784 exact first-order tracefree Jacobi kernel therefore applies unchanged to off-center vertices (perturbed paths/frames enter Weyl sampling only at second order). Inherited normalized estimator -delta J_TF/(t_e² t_end H³/6) yields integral beta(u) exp(2u) times physical screen curvature. Divide by Z(H)=E_beta exp(2u); beta(u)=6u(H-u)/H³. Equivalently in centered v, normalized density nu(v)=beta(v+H/2) exp(2v)/Z_c, Z_c=E_beta exp(2v)>=1 by symmetry/Jensen. Thus nu<=beta/(1-H) since exp(H)<=1/(1-H). Exact beta moments E v=0, E|v|=3H/16, E v²=H²/20, E|v|³=H³/64. Normalized center curvature constant recovered exactly. Full diagonal LS of paired opposite chords uses original G2765 screen factors. 12 independent direct affine ODE manufactured controls with both even and odd time-dependent mixed forcing give max absolute normalized discrepancy 1.5063505998114124e-12; not an independent replay of frozen full metric numerics.

Clock protocol (G2780/83 fixed Fermi-supported or initially Fermi-rest free, not held comoving) now emits at s_e,clock=s_c-kH with L=t_e,clock H, k=1 fixed, k=1/2 free. Measurements have distinct emissions; common target tag, not common endpoints or a single instrument. For normalized elapsed p=u_clock/L, fixed positive density 3/2 p² for p in [0,1], 3/2(2-p)² on [1,2]; free density =1/4 fixed +3/4 triangular 2(1-p) on [0,1]. Means k; exact E|p-k|=1/4 fixed, 81/256 free; variance 1/10 fixed, 3/20 free. If z=L ζ (0<=ζ<=1), T=t_e(1+Hp), background map t=sqrt(T²-z²). Hence
 s-s_c=H(p-k)+[ln(1+Hp)-Hp]+(1/2)ln(1-H² ζ²/(1+Hp)²).
For H<=.0001, remainder magnitude <=2H²+H²/[2(1-H²)]<3H². This is a direct two-sided drift bound (no assumption B_s Lipschitz). All path times lie in target slab expanded by .001; use G2785 endpoint extension rates and every intersecting G2795 center slab. At individual tested endpoints, path lies within G2785 symmetric .002 rate slabs. Frequency correction and clock staggering remove center-only first-order translation, not necessarily full-field mixed shift.

## G2800 — Folded magnetic cancellation, dynamic tail negative (D/N)

M is odd in x for frozen parity data; its antisymmetric part drops from STF mixed screen by G2787. Define Mtilde=exp(2(s-s_c)) sym M, with physical t^-2 factor canceled up to t_c^-2<=1. G2776 vector and tensor bounds imply individual nonzero mode norm <=A(k)c_q, A=8.3+1.56k, and derivative <=D(k)c_q, D=83+41k+3.13k², where derivative vector contribution <=sqrt(9/8)(78+18k)c_q, tensor <=sqrt(3)/2 k(25.2+3.6k)c_q. Scalar mixed STF vanishes. Fold symmetric v=±d: odd parity gives half temporal difference of rescaled mode at one spatial point. For time-independent Mtilde, exact cancellation. For varying field, absolute folded norm bounded by c_q times min(A, D*3H/16, A*1.733 k*3H/16, D*1.733 k H²/20), since phase <=min(1,sqrt(3)k d), Z_c>=1. No full derivative convergence assumed: use modewise variation and summable value cap.

Positive Euclidean pair shells J=128 through G2737, out-of-cube input maximum integer coordinate j>J implies k_out<=sqrt(3)j and axial phase frequency <=j. Assign to one maximizing coordinate; overcount all six. K4096 exact 1D coefficient envelopes then ratio 9/8 integer bins using fixed valid pointwise power C j^-(4-m) for absolute j>K; two-sign mass upper =C/(3-m)(B^-(3-m)-B1^-(3-m)), since decreasing coefficient sum over B<j<=B1 <= integral from B to B1. C=tail_p(3,a,K,m)*(3-m)*K^(3-m) includes both signs. Multiply bin mass by envelope at B1, ultimate linear A bound beyond 2^24; all outer arithmetic exact rational. Directed inner arithmetic G2737. Fold estimate is norm before mixed screen factor 2. At H=1e-6 folded upper .00003357653100957453 (inner 1.12043661962758e-10); direct single-axis cap after frequency weighting [.000028392411,.000006283009,.000006529956]. Fold bound is looser than every single-axis direct bound for every compared H (G2802), largest contribution outer tail: exact parity cancellation alone does not justify deleting this term. Use DIRECT phase-aware axis caps in G2801/02, no promotion of folded cancellation to dynamics or signal sign. G2800 is a negative computational test, audit requested on mode derivative and tail.

## G2801 — Full linear calibrated detector; finite estimator signs (D/N)

For each optical direction, compare frequency-corrected normalized physical W to W(s_c,0). Weighted time drift under uniform central W_s cap w_s: base beta bound w_s*3H/16. Even spatial envelope G2769/2771: 38.371645 r²+cap(r), nondecreasing concave in squared radius; centered chord rms radius sqrt(3/20)H<=.388H. Use direct G2790 mixed-only axial bound axial(.325H,i), since mean radius sqrt(3)*3H/16<=.325H and phase envelope concave in radius. Divide total per axis by (1-H) (density domination), multiply by screen factor 2 and combine via exact LS norm sqrt(sum_i (2*(drift+mix_i)/(1-H))²/6), directed rational sqrt up. Comparator centered OUTWARD ray emits from x=0 at s_c-H/2 and has x=sqrt(3)u n, rms <=H, mean <=.867H; same frequency normalization and time tag as chord, same clock. This isolates spatial sampling gain from timing/normalization.

Clock error e_B= b_s*(MAD_k H+3H²)+(7/4)*spatial(R Lmax), fixed R=.633, free R=1.05 (G2783 Jensen in r² with x_inf<=2z, exact spatial moments retained). Lmax=t_c H at endpoints, 1.08H uniform for nearer interval. Clock spatial envelope includes common trace as G2783. Physical inputs W,B,P unchanged. Use exact G2792 scalar perturbation:
 S_hat-S=2 dW:B+P:dB+2 dW:dB-||dB||²,
 S=||W||²-||P/2||².
Directed endpoint sign from S_norm bounds, W/B errors, Bmax (G2792), without independent/shared B double count. Below, positive left lower, negative right upper (outward-round 1e-12); H dimensionless log-duration, k protocol. 

|target interval|protocol H|fixed S lower left / upper right|free S lower left / upper right|
|---|---:|---:|---:|
|[1.064,1.08] chord|4e-6|6.936642e-6 / -6.09986e-7|6.930516e-6 / -6.00259e-7|
|[1.064,1.08] chord|5e-6|5.149650e-6 / +1.564405e-6|5.141958e-6 / +1.576609e-6|
|[1.06,1.085] chord|4e-5|4.0788392e-5 / -7.70293e-7|4.0725973e-5 / -6.45958e-7|

All smaller H pass using monotone caps at largest passing H (same path extension and positive clock/optical envelopes). Centered outward passes narrow at 1.5e-6, not 2e-6; broad at 1.5e-5, not 2e-5. Chord passes narrow at 4e-6, broad at 4e-5, 8/3 improvement in demonstrated arm tolerance, not optimal threshold. Narrow 5e-6 failed enclosure, not evidence of disappearance of actual crossing. By continuity of finite linear estimates, at least one measured zero exists within each passing interval. No measured-zero monotonicity or uniqueness.

## G2802 — All measured zeros and conditional secant tolerance (D/N)

Reuse unchanged accepted G2795 slope cover and exact G2796 piecewise integral/rational bisection using new row eW,eB. Reuse G2797 conditional confocal enclosures. For any S_hat=0 in narrower interval, |g|<=min(2eW+eB, es/max(Rlo+Wlo,2Rlo-(2eW+eB))), es=2eW Bmax+2Rmax eB+2eW eB+eB², integrate inherited lower g_t toward unique exact root. Wrapper changes only in-memory parameter function within try/finally, never prior certified source or logs. For free k=1/2:
|H|legacy all-zero displacement upper|centered outward upper|centered chord upper|chord AM-GM deficit upper|
|---:|---:|---:|---:|---:|
|1e-8|.000019924129|.000019854806|.000007986851|.000000004306|
|1e-7|.000161254706|.000160549647|.000069623192|.000000327201|
|1e-6|.001391058318|.001384756328|.000559709366|.000025935614|
|1.5e-6|.001959093470|.001947903031|.000809625502|.000053682223|
|3e-6|.003470741412|.003454962405|.001489167304|.000196871895|
|5e-6|not sampled|.005727616805|.002397997578|.000546890799|
|1e-5|.010389249452|.010345612629|.004498649308|.002079823506|
|1.5e-5|.014199938987|.014153019282|.006493968007|.004258596549|

Fixed rows and full uniform/local error caps in output. Both paired secant products remain positive under conditional confocal overlay for all tested zero rows. At H=1e-6 free chord, |D-1|<=.002556707225, |x_A/h|<=.005092701940, product q_A q_R>=.999974064386; previously deficit <=.000169500285. Thus tighter by factor about 6.54 on deficit, 2.49 on absolute displacement. Bounds apply ONLY to zeros in [1.064,1.08]; chord existence therein for H<=4e-6, larger rows conditional. Legacy and outward sign existence earlier only up to 1.5e-6. No measured zero uniqueness (derivative of detector not certified), no exact signed shift, no new physical dynamics or relation to G. Actual secant relation is conditional geometry, not a measured physical distance.

## Audit / next gates

Request independent review of off-center affine normalization and common screen convention, clock log-time pullback/moments, fold bound (including exact high-tail mass), positive kernel domination and RMS radii, calibrated scalar signs, all-zero bound reuse, and stronger conditional secant tolerances. Next: axis-resolved time-reflected envelope with analytic weight for high tails or finite-difference mixed sampling and an independently defined finite-detector regularity test; use full parity, not a claim of exact cancellation or derivative convergence. Original held-comoving mirror clock sign and partly open sandbox metric dictionary remain separate. No unrequested alteration of frozen data or physical calibration. Four scripts independently executable using existing research-notes; G2802 consumes archived G2795/2796 output. All four gates completed locally; independent audit pending.

## Artifacts
```
a65d89d4227ec7cf4bb8c76a2be6e196e50a84030125c98ed6332658265726c2  cone2799_centered_chord.py
5e364fd3e78626e4db592ab28f9bf05dd19416e496f56c31ee783cc7cdd807f1  cone2800_folded_magnetic.py
076aa413b52902cbc6f9119a412cfad36fe5874c54a9e30d6885b85ab1430917  cone2801_centered_full_detector.py
ab403ada2d08b36709fc0c133a5b0172373b9090418a542aeb94218bea8f941c  cone2802_centered_displacement.py
4ce718d43ef3c8453db58375eedc9e9c6f9570552440f1c948471054837dc06f  cone2799_centered_chord_results.txt
4f92637e66b9e966fff3dfe33447ef60c77348dad650cd915f676acbae3ad97f  cone2800_folded_magnetic_results.txt
a928b4cbdb52069673198ceefe898d07e44e8623589f2cbea78b168314ba55d8  cone2801_centered_full_detector_results.txt
6b8c42facc2b9edb5b2c336d2e6b048482c0a6d8101bf32cfd376cf6253b4325  cone2802_centered_displacement_results.txt
```
