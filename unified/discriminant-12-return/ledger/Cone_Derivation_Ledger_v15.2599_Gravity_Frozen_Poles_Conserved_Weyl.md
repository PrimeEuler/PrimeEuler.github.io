# Gravity v15.2599 — Frozen complement pole obstruction, SU(3) compact dual, conserved Weyl reference and continuum tail gates (2706–2712)

Continuation of v15.2598 (2700–2705; complementary oscillator comparator), v15.2570 (2684–2689; frozen screened Weyl and initial jets). User noted the earlier Standard Model gauge symmetry entries; do not switch lanes or alter frozen K4. Park wireless power. Results below are derivations [D], numerical controls [N], and explicit limitations [O], not a physical gauge or denominator certificate.

## 2706 [D] The existing divergence is not an independent oscillator

For the frozen linear strain U symmetric tracefree (STF), with log-time s and Fourier q, L=q·q, define D_q U=STF[q(Uq)^T+(Uq)q^T]. The source-free equation from G2671/G2684 is
U_ss+2U_s+(2+A)U=0, A=3L I-3D_q/2=3L K_n (n=q/sqrt L for L>0).
For V=e^s U and conformal time xi=sqrt(3)s, V_xixi+(I/3+L K_n)V=0. Thus the unforced frozen carrier has one quadratic frequency denominator d_lambda-x per polarization, x=omega^2, d_lambda=1/3+L lambda, lambda_T,V,S=1,1/2,1/3.

The divergence C_q U=Uq obeys the exact intertwining
C_q A=(3L I/2-qq^T/2) C_q, and q^T A(U)q=L q^T Uq.
Thus C_q U inherits the V,S poles only; neither C_q nor another screened instantaneous linear map of U and its time derivatives adds a homogeneous state. For q!=0 the SVT map from original scalar P, transverse vector v and transverse tracefree h to U is invertible sectorwise: U_L=-2LP STF(nn^T), U_V=-i(q v^T+v q^T), U_T=-h. The frozen reconstruction of phi,psi,shift from cone2667 has screened *spatial* denominators, not independent time-evolution equations. The scalar Y=3e^-2s r-q^TUq/2 below is likewise reconstructed. Maxwell stress is independently evolved and drives U; there is no reciprocal Maxwell backreaction in this frozen linear run. This is not a statement that more general coupled gravity-matter equations cannot possess additional modes. At q=0 treat the mean separately; divergence vanishes.

## 2707 [D/N/O] No-go for hiding the complementary oscillator in the frozen carrier

Allow even a retuning d1 of the bare squared modal frequency. The positive-energy complement model G2703 has scalar/vector transfer from a unit U-force to U
H_ext(x)=(Omega^2-x)/[(d1-x)(Omega^2-x)-b x], b>0,
where at saturation b=(1-lambda)L (normalized units). Frozen H_0=1/(d0-x). Cross-multiplication gives (d0-d1)(Omega^2-x)+b x=0 identically only if d1=d0 and b=0, since Omega^2>0. At the numerator zero x=Omega^2 the denominator is -b Omega^2, so no pole cancellation. For d1,Omega^2,b>0 the two roots obey 0<r_-<Omega^2<r_+ and
H_ext=w_-/(r_--x)+w_+/(r_+-x),
w_-=(Omega^2-r_-)/(r_+-r_-), w_+=(r_+-Omega^2)/(r_+-r_-).
Both weights strictly positive and sum to one. Both extra branch and original branch are observable by U forcing. Tensor kernel b=0 unaffected; no coupling at q=0. At lambda=1/3, L=1, Omega^2=1/3, original d0=2/3, extended roots .1461490623970566, 1.520517604269610, weights .1361965624455005, .8638034375544995. 100 random q full 8D spectral controls with the actual 1/3 gap, max absolute disagreement 8.89e-15.

NEGATIVE: no exact realization of the G2703 independent complement as the source-free frozen K4 transfer. It is an enlarged conditional comparator, not a recovered gravitational DOF. Front saturation and band edges from G2704 do not become physical predictions of frozen K4.

## 2708 [D/C/O] Exact compact/noncompact algebraic correspondence, not color gauging

The five real STF components and three real vector components of the enlarged comparator have a precise Lie algebra organization. Identify a vector with its antisymmetric cross-product matrix A. Then su(3) consists exactly of A+iS, S real symmetric tracefree, and under the real SO(3) subgroup the adjoint decomposes as the spin-1 (3) plus spin-2 (5). Commutators satisfy
[A,A'] in so(3), [A,iS]=i[A,S] in iSym_0(3), [iS,iT]=-[S,T] in so(3).
The exact real noncompact counterpart sl(3,R)=so(3)+Sym_0(3), with the last bracket sign opposite. Determinant-one positive symmetric stretches are exp(S) and form SL(3,R)/SO(3); compact symmetric-space dual SU(3)/SO(3). Continuation S -> iS is a tangent compact-dual construction, NOT a real Lie algebra isomorphism or a physical Wick-rotation derivation. This is a reusable link to the determinant-preserving AMGM stretches (real exponential, cosh versus cosine).

Exact SymPy controls: 8 independent generators; all 64 brackets close with stated signs; commutator span rank8; positive invariant inner product -tr(XY). Adjoint centralizer dimension1 (linear system rank63). The 5/3 grading projector fails to commute with the five imaginary symmetric adjoints (commutator ranks 6,4,6,6,6; three rotation commutators zero). In the saturated derivative comparator the leading stiffness symbol at nonzero q is L times projector onto the STF five, not an invariant under the full adjoint action at fixed q. Even tuning Omega at q=0 does not repair this. Spatial SO(3) acts also on q; no evidence for an independent internal SU(3) action on the equations.

Historical cross-check: v15.388 payload weak_force_cone_v15_388/REPORT.md at cbf273e4bcc2eec3fc43b2133822afe9e7eea1f2, lines455–536, concerns the representation-label reconstruction (k=2 Schwinger weak labels, k=3 p,q color completion and triality p-q checks on assigned table); it imports the SM assignment tau_SM rather than independently deriving all interactions. v15.391 distinguishes chiral flavor SU(3) from gauged color. The new 3+5 identity is a different representation-level correspondence. The Standard Model Lie algebra is su(3)_c + su(2)_L + u(1)_Y, with U(1) electromagnetic arising after electroweak breaking. No derivation here of local color gauge action, gluons, Ward identities, chiral weak action, hypercharge, mixing, couplings, confinement, or other open doors. In particular do not equate a geometric rotation subgroup with independent weak SU(2).

## 2709 [D] Conservation-compatible exact-in-time initial-source anchor for Weyl

Return to frozen continuum aim: electric Weyl W=(3/2)e^-2s STF(C_loc+R), with C_loc from exact local polynomial prescription v15.2570. Write J=i sqrt(3) F (Fourier momentum), T=S+r I/3, S=STF(T). Stress conservation: r_s=-q·J, J_s=3Tq, U_ss+2U_s+(2+A)U=-18e^-2s S.
R=R1+R2+R3, H=STF(qq^T):
R1=H Y/(1+L), Y=3e^-2s r-q^TUq/2;
R2=[D_q U_s+6e^-2s STF(qJ^T+Jq^T)]/(4+3L);
R3=-H[(q^TU_s q)/2+3e^-2s q·J]/[(1+L)(4+3L)].
All q=0 residual terms vanish.

Choose an explicit conserved *reference source*, not a claim of an actual Maxwell solution: S_ref(s)=S0, J0=0, original initial r0 and zero elastic initial data. For L>0 define a=3q^TS0q/L. Then
r_ref=(r0+a)cos(s sqrt L)-a,
J_ref=3s S0q+q[(r0+a) sin(s sqrt L)/sqrt L-a s].
Direct differentiation gives the two conservation equations; the 0th, first and second stress-density/momentum jets needed for the G2687 second-order R jet equal actual Maxwell jets (B0=E_s(0)=0, S_s(0)=0; no claim S_ss coincides). Solve the elastic equation on each SVT sector c=1,3/2,3:
U_ref,c=-18/(2+cL) [e^-2s-e^-s(cos(omega s)-sin(omega s)/omega)] S0,c,
omega=sqrt(1+cL).
Differentiation gives U_ref,c,s; insert in same screened residual. No new fit or frequency. Exact per-mode R_ref(0)=R(0), R_ref,s(0)=-R(0), R_ref,ss(0)=-L R(0), using G2687 identity and conservation. The l1 second-order Peano argument of G2687 applies to reference too (S constant, r,r_s continuous in l1; initial weighted l1 order2). Therefore actual minus continuum reference is o(s^2) in the summed residual. This is a continuum initial-jet result, not an all-time equality.

For band N (strict |j_i|<N/2 on 4pi torus, q=j/2), use EXACTLY the same retained initial Fourier field and stress for actual and reference. Center estimate
R_matched(N,J)=R_ref,exact-initial,J+R_actual,N-R_ref,N.
Reference J is inclusive |j_i|<=J and independently summed from continuous initial products. As N,J->infty and time quadrature refined this is a consistent reference subtraction (quantitative ideal bounds below), unlike an arbitrary damping profile for second spatial jet. Local polynomial C_loc and numerator P are unchanged. No alteration of conserved source of the actual frozen solve. Reference is a computational control variate.

## 2710 [N] Initial exact Fourier products and retained-band numerical improvement

Initial E=(.1 partial_y chi,-.1 partial_x chi,0), chi=f(x)f(y/2)f(z), f(u)=(1-u^2)^3 inside |u|<=1, zero outside. Let F_a be Fourier coefficient of f(x/a)^2; D_a of [partial_x f(x/a)]^2. Exact ideal transforms
F_a=fhat_6(a,q), D_a=36/a^2(fhat_4-fhat_5)(a,q).
Ex^2 coefficient=.01 F_1(qx)D_2(qy)F_1(qz); Ey^2=.01 D_1(qx)F_2(qy)F_1(qz); Ex Ey=.0025 qx qy F_1(qx)F_2(qy)F_1(qz). Last sign positive in Fourier, shear Sxy negative. Sii=2r/3-Ei^2. Positive-octant symmetry weights are used only for center diagonal. Independent W0 heat-kernel control at J=32,64,128,256 and 100 direct full-tensor forced ODE controls of reference mode, max absolute ODE error 4.885e-15. For actual bands use archived G2684 analytic-source quadrature runs; no new large actual FFT claimed. J256 reference sum performed numerically.

D=||P||/(2||W||), new matched estimates:
| t | N48 | N64 | N96 | new spread | old spread | reduction |
|---|---:|---:|---:|---:|---:|---:|
|1.02|.091469262415615|.091469247176810|.091469272046169|2.48694e-8|3.44102e-6|138.36|
|1.04|.360699638627157|.360697653495262|.360700672054094|3.01856e-6|1.22045e-4|40.43|
|1.06|.775851610606000|.775819532541873|.775862930202631|4.33977e-5|9.35382e-4|21.55|

W at N96, t=1.06 diagonal=(-.01627005775566511,.010316556350569562,.005953501405095551). The spread is not an error bound; digits are reproducibility, not accuracy. Floating-point controls not interval validation. No comparison with measurement, no new G or scale.

## 2711 [D] Explicit rational bound on infinite exact-initial reference tail

Y obeys Y_ss+2Y_s+(2+L)Y=6e^-2s(r-r_s) (G2687). Integrate by parts with g=exp(-s)sin(omega s)/omega, omega=sqrt(1+L):
Y(s)=3e^-s(cos(omega s)+sin(omega s)/omega)r0 -6 integral_0^s e^(-s-u) cos(omega(s-u))r(u) du.
For reference, using absolute value for complex coefficients and Frobenius tensor norm,
|r|<=|r0|+6||S0||, ||J||/sqrt L<=s(|r0|+9||S0||), ||U_s||<=36s||S0||.
Bounds on R1, R2, R3 respectively:
(3+9s)|r0|+36s||S0||;
4s|r0|+60s||S0||;
s|r0|+15s||S0||.
Use ||H||/(1+L)<=1, U_s multipliers <=2/3,1/6 and J/sqrt L multipliers <=4,1. Hence total ||Rref||<=4|r0|+7||S0|| on 0<=s<=.06, covering t<=1.06. For absolute initial Fourier product coefficients A=|Ex^2hat|, B=|Ey^2hat|, C=|Ex Ey hat|, |r0|<=(A+B)/2, ||S0||<=2(A+B)+2C. Physical W tail <=(3/2)[16 sum_tail(A+B)+14 sum_tail C].

Explicit coefficients on q=j/2: fhat_p(a,q)=a/(4pi) 2^(p+1)p! j_p(a|q|)/(a|q|)^p (spherical Bessel). For x>=X>=1, |j_p(x)|<=C_p(X)/x with C0=1, C1=1+1/X, C_{p+1}=(2p+1)C_p/X+C_{p-1}, directly from recurrence and initial sine/cosine bounds. Use pi>=3, sum over integer |j|>J by integral of j^(-p-1+m), m=0 or 1 and J integer; result rational. Full 1D l1 caps from Cauchy/Parseval:
(sum |ghat_j|)^2 <= (5/12) integral (g^2+4(g')^2)dx
since sum_j 1/(1+j^2)<=5 and period 4pi>=12. Polynomial weak derivative integrated exactly, take integer upper root. Product tail bounded by union of three coordinate tails times the two full l1 caps. Exact SymPy rationals, rounded UP in following bounds.

| inclusive J | analytic ideal reference W Frobenius tail cap |
|---:|---:|
|32|.184264711255|
|64|.005998826764|
|128|.000273942690|
|256|.000014694415|
|512|.000000851769|
|1024|.000000051283|

This is a mathematical tail bound for the ideal reference, not an enclosure for its floating-point evaluation. J512/1024 bounds calculated but reference sums NOT evaluated. At J256 cap nonzero, cannot infer continuum denominator from numerical spread alone.

## 2712 [D/O] Stability and explicit ideal dynamic truncation bound (currently too coarse)

For differences of conserved sources with zero initial data in r,J and zero U,U_s, use integrated Y formula above, Duhamel factor |cos d omega-sin(d omega)/omega|<=2 and J_s=3Sq+rq to get
||Delta R(s)||_{l1} <= integral_0^s (11 ||Delta r(u)||_{l1}+45 ||Delta S(u)||_{l1}) du.
Indeed R1<=6 integral |r|, R2+R3 from U_s <=30 integral ||S|| and J <=5 integral(3||S||+|r|). These spatial multipliers need no positive derivative regularity of the dynamic source. Both actual-minus-reference sources have zero initial r,J,S even if each actual and reference pair is truncated differently across N.

For joint Fourier E,B mode Euclidean norm, free Maxwell evolution is unitary in the transverse space. Define M=sum ||E0hat_j||, T(J)=sum_{outside inclusive cube J}||E0hat_j||, and projector P_J. Product difference for fully retained fields bounded in unweighted Wiener norm by 2M T(J). The unretained part of exact product has at least one field factor outside cube floor(J/2), so <=2M T(floor(J/2)). Thus E=2M[T(J)+T(floor(J/2))] bounds the STF stress difference ||S-P_J S_truncated||_{l1}, and E/2 bounds density difference. This uses triangle/outer-product Frobenius and orthogonal STF projection, not a numerical FFT assertion. The independently conserved reference built from truncated initial source has ||r_ref-r_ref,J||<=E/2+6E (from formula G2709) and S difference <=E. Hence actual-minus-reference errors satisfy ||Delta S||<=2E, ||Delta r||<=7E, uniformly in time. Combined physical W error cap (3/2)*167*s*E <= (3/2)*167*.06*E. The bound holds for ideal exact projected Maxwell fields and exact time integrations; actual numerical quadrature/floating errors are additional.

Same rational Bessel tail with p=3 and m=0,1 on E0 factors gives T(J)=O(J^-2). M<=15/2 by integer 1D l1 caps. Explicit ideal residual W caps at actual N48,64,96 (J=23,31,47 inclusive) <394,154,48 respectively, and at J=256,512,1024 <.890,.209,.051. These are orders of magnitude above the observed ||W||; not useful for certification at tested bands. This proves ideal convergence and an explicit computable error path with reference cap plus residual cap; does not demonstrate a useful actual finite-time interval. In particular no claim that observed spread encloses the continuum D. Next gate: exploit time-even S and exact initial-jet cancellation with shellwise weighted bounds/high-band integration (use direct continuum frequency convolution if feasible), tighten finite-time residual and enclose time/rounding, then certify D(t) away from apex. Maintain frozen observables and negative oscillator result.

## Reproducibility

Additive scripts/results in research-notes; from that directory run python cone2706_frozen_pole_gauge.py, python cone2707_conserved_anchor.py (uses earlier cone2684/2685/2671/2667 and G2684 archived result blocks), python cone2708_anchor_bounds.py, python cone2709_anchor_control.py. NumPy/SciPy/SymPy. Exact rational coefficient identities separate from floating checks. No sandbox handoff needed here. Suggested independent audit: G2707 equality and poles, G2708 bracket and fixed-q obstruction, G2711/2712 rational bounds and precise integer box convention, then reference control ODE and archive replay.

SHA-256:
<pre>
88d54a9c6ee38c1bcbd8862091a390d29a208e3d4fcef3020840d225d0efaa25  cone2706_frozen_pole_gauge.py
422e495f8c398e34e071eb16538d56a489c4cc303a3620da75c879f8621d1242  cone2706_frozen_pole_gauge_results.txt
aa9ceccaaaf67b2c170517dc97f2f623e58c03f86135420ca800d3265a7db3b9  cone2707_conserved_anchor.py
6dac6e51b13ce71f2a7a0e8a750fe66c8665fa774f37b4f5d2933e01a1d46479  cone2707_conserved_anchor_results.txt
6a227c23176bb1ef2593e4e67e9733bba15179d7219bbe87b75b3e0240b081a5  cone2708_anchor_bounds.py
7e97bedb82af27eaf61a0ff5854f75b2e7a1544172bc9b8812bf7b01385d05f0  cone2708_anchor_bounds_results.txt
69e07cddd84dfa2b901afc5dbc011dcad2639d0cfc8fd5ddebf7913882b08c63  cone2709_anchor_control.py
cce5cea708deb2a6e3bf5a020b05411905aac8330f98d2d434d533c211b2505a  cone2709_anchor_control_results.txt
</pre>
