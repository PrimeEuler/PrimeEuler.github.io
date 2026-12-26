# Cone Derivation Ledger v15.2819 — Gravity: quantitative retarded bandwidth, centered phase and angular conditioning (G2872–2878)

2026-12-25. Additive continuation from v15.2817 (b4a4d57). External Audit Round 820 v15.2818 (4bee304) independently cleared G2860–2871, zero discrepancies numerical/logical. Latest live HEAD at drafting v15.2818. New gates require independent audit.

**Scope:** same three cyclic parabolic planes, ideal reference quotient, static and actual first-order vacuum pp-wave retarded curvature response as G2848–2871. Fixed synchronized complex phasor reference, normalized omega in the existing geometry h=.5,L=5,c=1; do not interpret numbers as physical Hz or noise/sensitivity of an apparatus. Unit directions real. Polarization phase margin eta=|Im(conj(A)B)|/(|A|²+|B|²), 0<eta<=1/2. Two compared nonzero amplitudes each have at least this fixed margin, otherwise global angular claim does not apply. All quantitative estimates conservative sufficient conditions, not maximal bandwidth. Numerical survey separate from exact certificates. No inferred G or new interaction.

## G2872 — Improve normalized global inverse denominator by common-chart comparison

G2868 certified max |Q_j(p/||p||)|/L_j >1e-13 using separate worst-case ||p||<=1011 and d<=2. Reduce that pessimism by putting numerator and norm square on the SAME chart and with the same degree. For each chart p_j^chart=d^7 p_j(k), and Q_j^chart=d^14 Q_j(p(k)) (Q_j physical polynomial degree13 from G2867, multiply chart numerator by d). Then
|Q_j(p/||p||)|/L_j = |Q_j^chart|/[L_j sum_i (p_i^chart)^2].
All polynomials degree<=28 in each variable. Construct exact common degree(28,28) Bernstein coefficients; independently scale each by its positive max m_j as in G2868, outward rounded 2^60 integer intervals. Same common Bernstein multiplier cancels in ratios. At each patch, best normalized lower score = max over j of sign-separated numerator endpoint * m_j / (L_j * m_norm * positive upper norm endpoint). Accept only if exact Fraction score exceeds target, otherwise subdivide with outward rounding; exclude boxes only by exact disk test. Integer additions safe within 2^61 and +1 upper rounding, as G2868.

 North target 1/20000: 76 accepted,4 outside,79 splits,max depth11, min certified patch lower displayed 5.315066184935233e-5. South same target unresolved at depth24 (not a pass). South target 1/40000: 141 accepted,7 outside,147 splits,max depth16, minimum displayed 2.5566886606375653e-5. Exact comparison yields common all-direction **delta>1/40000=2.5e-5**, over 8 orders stronger than 1e-13. No claim 1/20000 impossible south; exploratory sampled scan suggests below target but not a certificate. G2869 argument now gives global unweighted plane projector separation
||F(k)-F(l)||_F > gamma ||k-l||_2, gamma=delta/4=1/160000
for distinct real directions (take delta=1/40000). Still much weaker than observed ~0.58 ratio G2862.

## G2873 — Exact first retarded moment and static/derivative Lipschitz bounds

Extend algebraic transfer on each real unit direction k and complex symmetric tracefree E, not necessarily transverse when used for intermediate estimates. Use ambient norm e=||E||_F. The five independent entries E_xx,E_xy,E_yy,E_xz,E_yz have Euclidean norm<=e. For physical E=A E+ + B Ex, e=sqrt(2) sqrt(|A|²+|B|²). On each ray segment, n nominal unit ray tangent, X position, u=t-k·X, sigma=1-k·n,
alpha0=-2 sigma k_z X·E n - sigma²(EX)_z,
beta=-i sigma² k_z f/2, f=-X·E X,
so actual complex acceleration alpha_omega=(alpha0+omega beta) exp(-i omega u). Integrate against the tilt-null kernel from G2848. Exact derivative at omega=0 is -i times integrated [alpha0 u + sigma² k_z f/2]. Build two symbolic polynomials (including segment r²/a² weights) by integrating powers of segment parameter l on [0,1]. Static degree5, first moment degree7 in D. G2854's high coefficients agree exactly: coefficient of D^4,D^5 = H4/12,H5/12. Independent finite-difference diagnostic against G2848 quadrature (3 rays, generic tracefree tensor) max discrepancy 1.191e-8 (not exact evidence; polynomial differentiation is exact).

For exact weighted nuisance quotient of D^j, pair +/-sqrt(q), q=2..7. Even and odd parity blocks polynomial q^floor(j/2), weights 2 q^parity/[2+(11-q)^2+(q+1)^2]. Project against {1,q}; Gram entries exact rational inner products of residualized powers (zero across parity). Group moment polynomial by k-monomials and five E-coordinate coefficient columns. For each monomial m, squared Frobenius of projected coefficient matrix = tr(B_m^T G B_m). Take rational upward square-root bound by exact integer isqrt then ceil to .001. Sum these over monomials to bound E Lipschitz, and sum multiplied by degree(m) for k Lipschitz (telescoping coordinate monomials on unit cube). This works in complex ambient E via Frobenius. Each plane rotation preserves chord/norm; stack three planes /sqrt3 preserves per-plane upper bound. Thus for static T0 and integrated first moment T1 (actual derivative -i T1), with two physical states (k,E),(l,F), d=||k-l||, e=||E-F||_F, m=max(||E||_F,||F||_F):
||T_j(k,E)-T_j(l,F)|| <= L_je e+L_jk md,
L0e=401/200=2.005, L0k=2869/1000=2.869 (9 blocks);
L1e=37363/1000=37.363, L1k=72083/1000=72.083 (16 blocks).

Remainder estimate: |X|<=6, |u|<=18, |sigma|<=2, |alpha0|<=48||E||, |beta|<=72||E||. For fixed E and direction chord d, |delta sigma|,|delta k_z|<=d, |delta alpha0|<=60||E||d (2*3*6+4*6), |delta beta|<=144||E||d (.5*(4+4)*36), |delta u|<=6d. Real omega: |exp(-i omega u)-1|<=|omega u|; |exp(-i omega u)-1+i omega u|<=omega² u²/2; difference of latter function at u,v bounded by omega² max(|u|,|v|)|u-v|. R_omega=alpha0(exp-1+i omega u)+omega beta(exp-1). Fixed-direction E coefficient bound 9072 omega², direction difference 17928 omega²; exact formulas re=48*18²/2+72*18, rk=60*18²/2+48*18*6+144*18+72*6. Integrated kernel norm<=12, whitened noise>=8, QR contraction, 12 signed rays and three-plane /sqrt3 imply multiplication <=(12/8)sqrt(12)<6. Therefore
||[T_omega-T0](k,E)-[T_omega-T0](l,F)||
 <= |omega|(37.363 e+72.083 md)+omega²(55000 e+108000 md).
No use of small-omega series truncation without explicit remainder.

## G2874 — Quantitative global bandwidth from static pair-distance and perturbation

Let epsilon=||T0(k,E)-T0(l,F)|| in weighted projected full readout space. G2872 gamma=1/160000. Unweighted compressed static quadrature matrices Y,Z; their Frobenius difference <=23 epsilon (min row weight>17/375, fixed compact orthonormal compression). For amplitude of larger Frobenius norm m, sqrt(tau)=m/sqrt(2). Quadrature coefficient minimum singular value >= eta sqrt(tau), since det C=Delta, sigma_max(C)<=sqrt(tau). By G2858 sigma_min(Y)>(3/4) eta m/sqrt(2)>eta m/2. For equal rank two response matrices, ||F(k)-F(l)||_F=sqrt(2)||(I-F(l))Q_Y||_F <=sqrt(2)||Y-Z||_F/sigma_min(Y) < 92 epsilon/(eta m), choosing larger state as Y. Consequently
md <= Kd epsilon, Kd=92/(eta gamma)=14720000/eta.
If k=l this also holds trivially.

To bound E difference, rotate l to k by a proper minimal rotation R (at antipodal choose any perpendicular rotation axis), ||R-I||op=d, then F'=R F R^T transverse to k and ||F-F'||_F<=2md. Fixed-direction gain G2859 >17/500 on amplitude -> >3/125=.024 on Frobenius TT norm (exact square comparison). Static moment Lipschitz G2873 yields ||T0(k,F')-T0(l,F)||<= (L0k+2 L0e) md. Therefore
e <= epsilon/.024 + [2+(L0k+2L0e)/.024] md <= 42 epsilon +289 md <= Ke epsilon,
Ke=42+289 Kd.
Substitute into G2873:
||T_omega(k,E)-T_omega(l,F)|| >= (1-A|omega|-B omega²) epsilon,
A=37.363 Ke+72.083 Kd, B=55000 Ke+108000 Kd.
Exact rational comparison at eta=1/2 suffices for all eta<=1/2 because eta A and eta² B increase in eta. For |omega|<=3e-12 eta, A|omega|+B omega²<=.480018762 (exact bound checked <1/2). Thus retain >.51998 static pair separation, not merely injectivity; and direction-error bound from md <= Kd epsilon. This converts G2871's nonconstructive existence to constructive uniform interval for any fixed phase floor. Also separate known-direction bound: ||T_omega-T0||op <= (3/2)(L1e|omega|+55000 omega²) on amplitude (sqrt2<3/2). At |omega|<=1/4000, gain>.014832625. Further centered improvement G2876 below.

## G2875 — Numerical directional conditioning and sampled pair survey through omega=1.2

Vectorized G2848 transfer (32-point Gauss quadrature as inherited), full whitened projected 24x2 response. Against original scalar dynamic at direction index7 for each frequency, max difference <1e-12. Directions: 300 Fibonacci sphere samples plus six exact coordinate axes, total306. For each eta=.05,.25,.5, construct unit amplitude elliptic (A0, +/- i B0) with A0 B0=eta; four real polarization-coordinate rotations 0,pi/4,pi/2,3pi/4 and both helicities (eight states per direction per eta). Directions moved along orthonormal tangent p,q by +/-1e-5 radians with transported frames; centered differences of complex transfer; project angular columns orthogonally off complex amplitude range, then real/imag stack and smallest singular value. Relative gain divides by response norm. Also each true data vector normalized and fit against all other 305 candidate directions, allowing arbitrary complex candidate amplitudes (not imposing eta on candidate). Sample ratio best residual norm / chord. 306*305*8*3*9 = 20,159,280 pair comparisons over nine frequencies. All sampled local and pair ratios positive; illustrative numbers:

| omega | sampled known-k gain | eta=.25 min local relative | eta=.25 min pair residual/chord |
|---:|---:|---:|---:|
| 0 | .0413161 | .128359 | .0572920 |
| .002 | .0413193 | .127165 | .0569550 |
| .01 | .0413970 | .118975 | .0580451 |
| .03 | .0420315 | .120532 | .0567134 |
| .1 | .0480545 | .0783412 | .0864662 |
| .2 | .0551443 | .0929060 | .0865675 |
| .4 | .0539439 | .109836 | .0757796 |
| .8 | .0398921 | .0791087 | .0505157 |
| 1.2 | .0574764 | .0838491 | .0439310 |

Worst sample pair ratio across all tested phases/frequencies .0234558 (eta .05, omega .4). Important: sampled finite difference, grid and 32-point quadrature diagnostic, not continuum verification, no lower bound between points. Local gain does not imply global uniqueness. This is evidence that crude all-direction perturbation bounds vastly under-use structure, not evidence of physically useful bandwidth.

## G2876 — Common clock center controls propagation phase

All nominal ray paths from the common focus t=6 are null piecewise unit speed until exit t=12, hence |X|<=t-6, u=t-k·X in [6,18]. Reference complex data by common known phase exp(+i 12 omega), identical for every state, preserving all equalities and norms of data differences. Then centered u'=u-12 in [-6,6], direction difference still <=6d. New exact first moment polynomial T1-12 T0. Scan integer clock references in script for diagnostics; choose 12 by causal minimax phase interval, not asserted optimal moment. New constants L1e=5059/250=20.236, L1k=45109/1000=45.109. Remainder estimates as G2873, now 6 instead of 18 in u magnitude only: re=1296,rk=4104; with factor6, RE=7776,RK=24624. Same known-direction g and static pair constants. Global A=20.236 Ke+45.109 Kd,B=7776 Ke+24624 Kd. Exact check at eta=1/2 gives |omega|<=5e-12 eta retains >.56625216 static pair separation over all eta<=1/2; state comparison uses centered data but identical norm of difference in original. Thus on that interval
||T_omega(k,E)-T_omega(l,F)|| > (1/2) epsilon >= (eta gamma/184) m d
for distinct k (and injective on all admitted states, even same k different nonzero amplitudes). Quantitative, conservative inverse stability. Not a physical noise/error bound. Known direction |omega|<=1/1500~.000666667 gives amplitude gain>.00858 (prior G2859 interval 2e-6); at .001 and .00125 simple bound negative, not a pass, not proof of rank loss.

## G2877 — Exact local angular metric rather than just immersion

Use chart lift P=d^7 p as G2863, normalized w=P/||P||. Let C=[P,P_u,P_v]. For normalized derivative J=[w_u,w_v], det(J^T J)=sum of squared 3x3 row minors of C / ||P||^6 (wedge identity); trace<= (||P_u||²+||P_v||²)/||P||². Thus sigma_min(J)^2 >= S/[||P||^4(||P_u||²+||P_v||²)] for any subset S of squared row minors. Construct common-scale degree(14,14) Bernstein polynomials for 45 entries, positive common multiplier and max used for outward rounding (2^60 int64 intervals, G2868). At box, bound norm squares above by sum of squared maximum abs component endpoints. Rank candidate minors by midpoint float only to select up to48 rows triples; bound each determinant with exact integer interval arithmetic, sum lower abs(det)^2. Accept only if exact comparison proves ratio >1/100, i.e. chart sigma_min(J)>1/10. Split and outside-disk test as before. Results:
north 7321 accepted,376 outside,7696 splits,max depth18;
south 16419 accepted,675 outside,17093 splits,max depth20.
All exact accepted, no unresolved. Stereographic conformal factor 2/d<=2 yields sphere unit tangent **normalized Plucker derivative gain >1/20**, projector derivative Frobenius gain >sqrt(2)/20 (canonical Grassmann tangent identity). This is a quantitative local certificate, not global pair separation.

## G2878 — Explicit larger LOCAL angular recovery window

At static, for unit direction tangent v, unweighted six-coefficient M, plane projector P, normalized Plucker derivative norm = ||(I-P) D_v M (M^T M)^(-1/2)||_F (orthonormal frame moving plane; derivative tangential gauge removed). Thus ||(I-P) D_v M||_F>sigma_min(M)/20>3/80 by G2877/2858. For unit complex amplitude with phase margin>=eta, sigma_min(C)>=eta; real/imag stack of directional derivative after eliminating arbitrary complex amplitude changes has norm >3 eta/80. With positive compact row weights, weighted residual is min over b of ||W(D_v M a-M b)||>=min W times unweighted residual, so >17 eta/10000 (G2859 min W>17/375). Local angular gain after elimination, invariant under polarization basis rotation.

At nonzero omega use centered T_omega G2876. Choose parallel-transported transverse frame along tangent, physical derivative tensor norm<=2||E||_F (unit tangent generator rotation norm1), unit amplitude ||E||_F=sqrt2<1.5. Static derivative bound D0=(3/2)(L0k+2L0e)=10.3185. Directional derivative correction bounded by D=(3/2)[(L1k+2L1e)|omega|+(RK+2RE)omega²] using G2876 pair Lipschitz and chord limit. Known-direction matrix difference Mdiff<=(3/2)(L1e|omega|+RE omega²), g=17/500; Mdiff<g ensures full rank. Equal-rank complex projectors P_omega,P_0 have op distance <= Mdiff/g from (I-P_omega)Q_0. Thus angular residual derivative difference <=D+(Mdiff/g)D0. Exact rational calculation for |omega|<=8e-8 eta and eta<=1/2 gives perturbation <(17/20000)eta, remaining angular gain >.00095275935 eta (display). In particular uniform local full differential rank of complex response with unknown amplitude DOFs on phase-margin set, all physical directions. This is larger than global band but not a global theorem beyond G2876. At eta=.5, local halfwidth 4e-8, global halfwidth 2.5e-12, known-direction .000666667. None optimal; large gap to empirical G2875 remains.

## Decision / next gates

G2871 now explicit global interval; G2876 phase centering improves bounds; G2877/2878 supply separate local directional metric certificate. Most conservative bottleneck is global static plane separation vs observed values and large ambient derivative comparison. Next: certify stronger global pair separation directly (near diagonal via local differential and far pairs via interval/Bernstein bounding of actual Plucker/projector geometry), then frequency-specific derivative and pair residual bounds instead of small-frequency perturbation. Consider using full-frequency response for optimization, extra nuisance/flexure model still open. All certificates conditional on idealized geometry and phase-margin; no physical G/strain calibration. Audit pending.

## Reproduction artifacts

Python, NumPy, SciPy, SymPy, OPENBLAS_NUM_THREADS=1. Dependencies G2860/G2863/G2866/G2867/G2868/G2870/G2858/G2854/G2848/G2843/G2838 and their dependencies. Seven new scripts executed, including noncertified target and surveys explicitly marked. SHA-256:
9bf95a0b209eaf55a5e8d63df15b5243e25c5ab9d53698c185e93d9eca64fa8e  cone2872_sharp_margin.py
a852cebf5829da022c18523594a365a001d9d11fe6bfee806deb657e02ecff85  cone2873_first_moment.py
789a0299447c89579a5a09862067e041cb0e02ee1b834208223f717335386d6f  cone2874_explicit_bandwidth.py
b713b4fb5c686d91058c01624b2d0dfecfbc574ba4cbc1b7a25c939b601e7693  cone2875_frequency_survey.py
44e94f8ff3eb8f2c5dc6241908b3e2c8306aecabd9ecd1daab148717bd6e09c3  cone2876_clock_center.py
b587221bfffd9c96298faacb7870858bf67a06008b04fd2c3b7d91326ba592a9  cone2877_local_angular_gain.py
9c1b82ea3c4b652b2db53eb6c19c7220b5a8d7822ac59546de058d07568dafd3  cone2878_local_bandwidth.py
ec244e5f805fafe7ac54c334b77377e09a494ecca8dae3d9e5adbd2a4f279181  cone2872_sharp_margin_results.txt
ad9c9ca44f688a94ea99f1e2c8a4734e7b66f7b3418ccd73d64b7c68c5c67219  cone2873_first_moment_results.txt
e980fbee1b106fda87d6e8a10a6316e2ce2304f90bc3bad19c26d02ca9ba5114  cone2874_explicit_bandwidth_results.txt
ed4baa32659cfb3fd21322277f65cbc9457d6fedd92282d21c9b9fefff32d136  cone2875_frequency_survey_results.txt
934fbe353833affd8393e7a4b3d178e3655d2f2f677f4a0259f5e16eb2d70ef4  cone2876_clock_center_results.txt
080baec919dc309951dd9e68535ec599e8ec9a42c814ff7b804a95cee9b50a62  cone2877_local_angular_gain_results.txt
b3da52d011ade03792447435f34c8d09ecc0e97c624b5c54ee72d9cb0a59d0c5  cone2878_local_bandwidth_results.txt
