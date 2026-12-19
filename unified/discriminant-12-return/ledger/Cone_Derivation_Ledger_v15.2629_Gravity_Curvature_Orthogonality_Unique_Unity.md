# Gravity v15.2629 — Curvature orthogonality at the confocal hinge; unique transverse unity crossing (2752–2763)

Parent gravity v15.2624, 8f4c4e09293322619437cad2778a7cf638620bfd (G2746–2751). At entry live HEAD e039324a6bde891c97830f753325a53961438033, actual v15.2628 audit liveness. Round 804 v15.2625, 1edb486cabea85289283f92062dbcbfa10e895b0, independently reproduced G2737–2751 after identifying one real provenance defect in G2741's log; no mathematical error (acknowledged, repaired additively below). No changes to frozen K4 continuum, stress, eta_s, physical scaling, metric convention, prior certificates or gauge hypotheses. 
**Main theorem within the frozen continuum:** exactly one D=1 crossing on [1,1.10], in (1.0655,1.0792), transverse upwards. At it, two actual trace-free electric/spatial curvature tensors are nonzero and orthogonal. This yields a signed, coordinate-free-within-the-chosen-normal-frame curvature balance underlying the conditional confocal overlay; no physical position/length calibration or physical sector transition derived. Independent audit requested.

## 2752 [D/N] Round 804 additive provenance repair

Audit found committed cone2741_extended_monotone_results.txt has an interrupted exploratory run suffix after the clean 4418 bytes, including NULs, and does not hash as the v15.2623 claim. Acknowledged as author's artifact race (not mathematical error). Preserve that historical blob untouched. Retrieve exact clean prefix of old committed blob bb8400d..., matching Audit 804's fresh independent replay, as NEW cone2741_extended_monotone_results_clean804.txt, 4418 bytes, SHA256 db08842d65fcf01cf747f208a3504b492c8cda08d735d2511aeaa7711a31da73 (this is the actual clean prefix hash, superseding the erroneous historical asserted hash). G2752 verifies the new hash/length/no-NUL and runs unchanged cone2745 in isolated scratch with the named clean log substituted under its expected filename; exact byte-for-byte output comparison to archived G2745 succeeds. No prior file overwritten. The certified five contiguous slabs [1.06,1.07], 16 positive slabs [1.06,1.10], unique 1/sqrt2 and prior unity existence reproduced. For replays use G2752 rather than directly running G2745 on old corrupted log.

## 2753 [D/N] Exact physical curvature split in orthonormal normal frame

Use frozen G2668/G2684 Riemann sign convention (-+++), kappa=C=1 normalization, physical STF stress P so Ricci spatial STF=P by the Einstein tracefree equation. At first order in frozen model, define spatial STF B=STF(R_{0i0j}), H_ij=(1/4) eps_ikl eps_jmn R_klmn, A=-STF(H). W=STF(C_{0i0j})=B+P/2 by Weyl decomposition, since STF kills scalar curvature and isotropic terms. Spatial contraction identity sum_k R_{kikj}=tr(H)delta_ij-H_ij = Ric_ij+R_{0i0j}. Taking STF gives
B=W-P/2, A=W+P/2.
These are geometric tensors, not an inferred equality of forces. Diagnostic products are products of linearized tensors, not a full nonlinear invariant claim. Exact
A:B=||W||²-||P||²/4=||W||²(1-D²);
||A||²=||W||²(1+D²+2D rho), ||B||²=||W||²(1+D²-2D rho),
rho=(W:P)/(||W||||P||).
Where both nonzero, cos angle(A,B)=(1-D²)/sqrt((1+D²)²-4D² rho²). At unity orthogonality PROVIDED nondegenerate (G2754). 
Equipped with 26 native axes/face/body diagonals from G2682 (per-point weights 1/21,4/105,9/280), polarization of the exact STF quadratic angular moment gives sum weights (n^T A n)(n^T B n)=(2/15) A:B. 24 independent integer metric Hessian jets evaluated exact Riemann, Ricci and spatial double dual and exact angular mixed product; all symbolic controls pass. Thus a signed mixed-curvature observable in the fixed frame, not just selected scalar ratio. 
From G2749 conditional confocal y=2hD, x_A/h=D²-1=-(A:B)/||W||² and x_R=-x_A. This is a signed curvature construction matching confocal ordering, including scale ratio h=1/2 vs1/4; no derivation yet that x_A or y are physically normalized spacetime lengths. Fixed principal STF/AMGM propagation eigenvalues do not change at hinge.

## 2754 [D/N] Nondegenerate full-continuum curvature-pair orientation

Baseline reflection symmetry makes W,Q=P/s² tracefree diagonal real triples. Their three-component cross product is parallel to (1,1,1). Let z=W_x Q_y-W_y Q_x. For ball W=W_a+e, ||e||<=E, exact |delta(W:Q)|<=E||Q||, |delta z|<=E||Q||/sqrt3 because e,Q lie in STF plane. Evaluate direct directed reference plus local interval anchor (G2744), J47, shell256 old majorant (no new tail improvement needed); bound oriented sin=-sqrt3 z/(||W||||Q||). Fourteen contiguous width .0015 slabs exactly [1.064,1.085]. All pass, min oriented sin lower .3008581445438906, min Wnorm lower .009707099027965268; no claim of definite rho sign throughout (earlier exploratory requirement abandoned, since noncollinearity suffices).
At D=1, |rho|<sqrt(1-.3008²)<1, both A,B nonzero, norms >.3008||W||>.0029 (because 2(1-|rho|)>=1-rho²). Thus an actual right angle in STF curvature space, not a degenerate zero tensor. Definite orientation also precludes parallel or antiparallel W,P throughout bracket.

## 2755 [D/N] Signed square-balance derivative, direct extension

Define F=||P||²/4-||W||²=-A:B. Exact F_s=(P:P_s)/2 -2W:W_s. With P=s²Q, half P:P_s=s³||Q||²(1+s Qlog/2). Take mean-value anchor a=W_a, X=a_s and directed errors E,E' as G2741. Naive upper W:W_s <= a:X+E||X||+E'(||a||+E). Improve jointly: for any r>0, ||a+e|| <= (||a+e||²+r²)/(2r). Therefore
W:W_s <= a:X+ E'(||a||²+E²+r²)/(2r)+E||X+(E'/r)a||.
Take min of directed upper bounds r=.015,.02,.025,.03 and naive. Four contiguous J96 accepted slabs width .00125 from 1.07 to 1.075, min F_s lower .0005629766315498398. This is **signed balance** monotonicity, not a proof of D monotonicity beyond 1.07. Longer coarse trial failed, interrupted AFTER completed prefix, process stopped before scoping script/log to completed two .0025 coarse intervals. New scoped script reproduces prefix and summary; no log mutation while live. Subsequent sharper conditional method supersedes need for monotonic F across entire domain.

## 2756 [D/N] Reciprocal-coordinate quartic jet, independent of fitting

Reuse exact continuum second-order Peano W jet (G2687) and D quartic expansion G2688, not an assumption of C² at all times. For epsilon=t-1,
D=C0 epsilon²[1-2epsilon+k epsilon²+o(epsilon²)],
k=-677/180-6-p/2, p=(W0:W2)/||W0||², W2=12W0+diag(243/800,243/50,-4131/800).
Use G2746 directed J128 apex vector+tail ball, exact c vector. Bound W0:c by retained interval dot plus/minus tail*||c||. p in [-86.288088742,-86.221022620], k in [33.349400199,33.382933260]. Substitute u=1-1/t, epsilon=u/(1-u):
D=C0 u²[1+(k-3)u²+o(u²)].
Thus reciprocal relative quartic coefficient in [30.349400199,30.382933260], strictly positive. The reciprocal pure parabola underestimates sufficiently near apex, not an exact timing law. Solve approximate quartic model for u² using positive quadratic root, NO fit: predicted t at target 1/sqrt(n) n9,4,3,2,1 approx 1.038313,1.046873,1.050325,1.055597,1.065807. All five point tests 1.005–1.04 remain compatible with quartic model; broad intervals do not establish exactness; no certified uniform finite-time remainder. No change to frozen model.

## 2757 [D/N] Fast directed elementary tables; no unvalidated libm sine/cosine

For exact dyadic w²=L (c=0) or 1+cL (c=1,1.5), s interval from iv log, choose exact binary64 m=(s_l+s_h)/2 as center; h=m/16 exact scale and v=w²h² in [0,1] checked. Horner alternating polynomials k=0..10 for cos(wh) and sin(wh)/w with exact rational coefficients (-1)^k/(2k)! and h(-1)^k/(2k+1)!, plus symmetric 1e-20 remainder (1/22! and |h|/23! smaller). Four simultaneous double-angle maps C->2C²-1, G->2CG. Valid also w=0 limit. For delta=s-m, enclose cos(ws)=C-w²G delta+remainder <=w² delta_max²/2, G_sine=G+C delta+remainder <=sqrt(w²) delta_max²/2 using derivative bounds. Use prior binary64 outward interval class/sqrt, exact iv elementary log and rational conversions. No need mpmath.iv per mode. 31968 old-vs-new interval overlap comparisons J18, point intervals max width 3.981e-13; reference/derivative slab end-to-end controls overlap. Overlap tests are controls; proof is Taylor/double-angle. New trig injection used only in G2758 onwards, not altering old script.

## 2758 [D/N] Conditional sphere-cap transversality at roots, [1.07,1.08]

Let R=||P||/2=s²||Q||/2. R_s=s||Q||(1+s Qlog/2). At F=0, ||W||=R>0; exact F_s/(2R)=R_s-(W:W_s)/R. Unknown derivative e' contributes <=E'. Mean-value W_a=a, its derivative X as before. Since ||W-a||<=E and ||W||=R, W:a >= (R²+||a||²-E²)/2. For any lambda>=0,
(W:X)/R <= ||X+lambda a||-lambda*(R²+||a||²-E²)/(2R).
Also <=||X|| or (a:X+E||X||)/R. Take min of all valid directed uppers (finite list lambda values), compare with R_s-E'. Root absent if directed R and ||W|| intervals disjoint. This uses the equality ONLY at candidate roots, needs no monotonicity away from them. 13 contiguous accepted slabs [1.07,1.08], all potential roots have radial derivative margin >.0038327; zero unresolved there. Coarse failed trials retained; longer search halted after completed eight coarse intervals, process stopped before script/log scoped to prefix. Conditional slope alone does not prove a D=1 root lies here until improved point G2760.

## 2759 [D/N] Real-phase STF improvement to all-band value and derivative error

Frozen chi real and even in all coordinates means Fourier E0 pure imaginary vector, B0=0. Maxwell propagator has E mode purely imaginary and B mode purely real for all real times, and all time derivatives preserve these phases. For real a,b, ||STF(sym a b^T)||²=||a||²||b||²/2+(a:b)²/6 <=(2/3)||a||²||b||². Products of pure imaginary E vectors obey same norm bound via multiplication by -1; B real. Joint E,B mode norm and derivative bounds unchanged. Cauchy-Schwarz for the sums of E-pair and B-pair norms thus sharpens BOTH old stress bounds min(2,Omega²u²/2) by sqrt(2/3). This applies to pairwise time derivatives via Leibniz and phase preservation, even at zero. In delta r_ss+L delta r=-3 q^T delta S q, use q^T delta S q=H:delta S, ||H||=sqrt(2/3)L. Together exact factor 2/3 in the quartic density bound L Omega² u⁴/8; crude cap 4 remains unchanged. Preserve parity Jensen and integrated positive rational moments. Use outward eta=.817 (>sqrt(2/3)) on entire stress contributions, including omitted pairs and differentiated stress term; 2/3 directed factor on quartic Rcoef only, including differentiated boundary term. Missing crude density unchanged. No FFT, no actual stress simulation. 100 exact rational dyad/bilinear q contraction controls pass.
|t|old/new value cap|old/new derivative cap|
|---:|---|---|
|1.06|.001813069 / .001479159|.162469535 / .136616370|
|1.075|.003660988 / .002970188|.261930841 / .218585527|
|1.08|.004493107 / .003640449|.301436870 / .251078355|
|1.085|.005447987 / .004409021|.344234085 / .286264578|
|1.10|.009137598 / .007374067|.492578579 / .407944498|
This tightening depends on actual frozen mode phases, not generic complex STF dyads; do not apply indiscriminately to other initial data.

## 2760 [D/N] Improved unity point and later root certificate

Use G2759 capped errors with G2757 fast directed reference J96:
D(1.080)=[1.0080828943997848,1.4622000165988422], D(1.085)=[1.046114485523994,1.629128328559703]. Both strictly above unity. Together G2758 and earlier strict increase, exactly one root by 1.08. 
New root cover [1.08,1.085], five contiguous slabs, 1 positive derivative at any root (radial margin >.0026934 on [1.08,1.08125]), 4 positive root-free slabs (min radial separation >.0000826), no unresolved. Proves no additional root before 1.085. Failed coarse trials retained.

## 2761 [D/N] Post-unity root exclusion through end of certified domain

Use identical radius and Wnorm enclosures, no derivative sign requirement. Seven contiguous accepted slabs covering [1.085,1.10], all R_lower > Wnorm_upper. Smallest strict radial separation >.0000283657. Hence D>1 throughout entire post-unity interval. No proof of D monotone there, nor of behavior beyond 1.10.

## 2762 [D/N] Tighter first crossing bracket

Independent directed point refinements:
|t|D enclosure outward|
|---:|---|
|1.065|[.808727693,.984894235]|
|1.0655|[.817110971,.999901910]|
|1.0791|[.999643834,1.432416707]|
|1.0792|[1.000605735,1.435720936]|
Thus new first root bracket (1.0655,1.0792). The unresolved t1.0791 point does not move upper bracket further.

## 2763 [D] Exact cover replay and uniqueness proof

Replay decimal endpoints as Fractions; verify exact contiguous slab coverage and strict signs in G2754,2755,2758,2760,2761, point inequalities. D C¹ and ||W||>0 on [1,1.10] from prior G2744; P nonzero for t>1. F is C¹. On [1,1.07] D strictly increasing by G2731,G2741 (clean G2752 replay), so each root there is an isolated strict upward crossing with F_s>0. On [1.07,1.085], every possible root has F_s>0 or is excluded as above. On [1.085,1.10], no roots. Compact root set away from endpoints: a root with strictly positive derivative is isolated and crosses from negative to positive; infinitely many isolated roots would accumulate at another root (impossible), and two successive upward crossings require an intervening root. Hence at most one root. Strict opposite point signs ensure at least one. Exactly one, transverse, in (1.0655,1.0792). 
At that root physical electric and negative spatial double-dual STF curvature tensors are nonzero orthogonal; before/after signed contraction has strictly opposite sign within domain. Conditional confocal signed ordering has exact curvature expression -A:B/||W||². Still no independent physical spatial coordinate map, calibration of G, gauge group transition, or nonlinear gravitational prediction. Next gate compare actual measured tidal/radar observable from electric tensor and spatial curvature, and sharpen signed retained-pair dynamics if finer crossing timing wanted. Keep geometry/timing distinction and prior no-fit negatives.

Reproduction: run new scripts G2752–2763 in numerical order from research-notes capturing corresponding logs; G2752 uses added clean804 file plus prior replay logs, G2756 reads G2746 and G2747, G2757 installs fast trig only in G2758+; G2760/G2761 inject G2759 improved caps, G2762 imports G2760. All scripts compile; all scoped result logs closed before hashing; G2763 replay executed. G2755 and G2758 scoped to completed prefix as explicitly described, no claim on interrupted later trials. Same IEEE754/nextafter and mpmath.iv assumptions, analytic error controls above. New audit targets: Riemann sign conventions/normalization, orientation support, curvature angular moment, fast trig directed remainder, phase sharpened bounds incl density contraction, root-only sphere-cap inequality and global uniqueness, clean artifact re-deposit. All files additive.
SHA-256:
<pre>
db08842d65fcf01cf747f208a3504b492c8cda08d735d2511aeaa7711a31da73  cone2741_extended_monotone_results_clean804.txt
9ce2ec81ca190a7c1d56609148cb7449b626fe95937dc8a44f19eb0f69d0dcf1  cone2752_provenance_replay.py
2b5d907df8dc9221739d6d4e7ee0b41e37df3cdcac3d8c275239e1b04dd0a09f  cone2753_curvature_hinge.py
8240c38b622daf6478769372477b375f7a5784165fdd33bd990ce951ebb9e2bb  cone2754_signed_hinge_cover.py
d46db48de9269aae233841f0908f063aae23952288e9b4e498f24ca6d9313bae  cone2755_unity_signed_derivative.py
8dd0ec1d7f7759bdd4f166273b4c34b5e971afd404841e7e23a2166f32506091  cone2756_quartic_coordinate.py
9fb27001bd492a919a77dbade16006928f783745c8ff1c53415ada37eba253db  cone2757_fast_trig.py
e95927bec69872864e1af89a40bfd1453422e978e2c3081c02a83a51f153f828  cone2758_root_transversality.py
73066262c922ce2adb7155271511dd45655c77b870d910971ef853b4f2fa4ca1  cone2759_real_phase_tail.py
46af97e72adfd190177b52c463c058218779d12a71fd858fc3daf4da3c1ea61b  cone2752_provenance_replay_results.txt
4b69c9d28b5620a0c9608561f3883eb1700df321d036d166dc0c869d2bc40ba9  cone2753_curvature_hinge_results.txt
fcd57619b6d4550b3d149f679776f616053b6631ee5ef0240d6c14655f30dace  cone2754_signed_hinge_cover_results.txt
7e64505029c60bbd461d10085a5c0d0128f3c83362c7ac3f00533af3e6cbc48e  cone2755_unity_signed_derivative_results.txt
46706046a5e5c6b98a53939ad886517ae46f08279c24bc976acc1b4b8b0d8e38  cone2756_quartic_coordinate_results.txt
747bb162ed5f81b0f1b7f34b585eb44458dd51b583846fd798366083f2f2eaec  cone2757_fast_trig_results.txt
2490a8210d1b9d764bcdf51b0f52b3705d8607311064f3ccec0e5ed2c172fadc  cone2758_root_transversality_results.txt
392b8434149fbfab2f0eb1b385c239d8e1393074335cdf5e570efb6e32871e0e  cone2759_real_phase_tail_results.txt
54d603ebdde2a788061b406864475669185b50507e75585e287b4917123cabd3  cone2760_improved_unity.py
6dee8388e494ff372b446b39d805c38b12d95e0694b08cc3682932980af2ef8a  cone2761_postunity_cover.py
a6aa4816e256ce11f76a5df74afdd1c35db173640cc6dd0fa0f76ff0375e9d01  cone2762_unity_bracket.py
53826bd7c6a2af32956e7700eeea1c7c3d39c600ae1d14cc0c75959216b7b501  cone2763_unity_replay.py
673c5ff0a2dec8d09585f91eff0c9248ef06e11c4b37d26e73cc314022ca483f  cone2760_improved_unity_results.txt
79f1b4bacde5858c42a9917f4ff8e7359c075f1b16e3595b285fa9d8eb2671df  cone2761_postunity_cover_results.txt
524d5cd07092f9584e1761a2b27620b6895daa9c5a7f2a54eca22aef3538a605  cone2762_unity_bracket_results.txt
34f388eaa878579a0a114c5c86ca34f9e5f4d603293052467e221755fd327437  cone2763_unity_replay_results.txt
</pre>
