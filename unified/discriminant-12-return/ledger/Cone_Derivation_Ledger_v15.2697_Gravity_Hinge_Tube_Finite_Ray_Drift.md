# Gravity v15.2697 — Certified nonzero spatial hinge tube and finite-ray drift obstruction (2769–2773)

Parent gravity v15.2696, 534dfd01514019d135d8a681b32574a59329f480. At entry this was live master HEAD; no newer audit return. Prior Round805 accepted v15.2629 (G2752–2763); G2764–2768 audit pending. Commit base 534dfd01514019d135d8a681b32574a59329f480. Frozen linear prescribed-source K4, kappa=C=1, eta_s=3/4, a=t/sqrt3, s=log t, q=j/2 on 4pi torus unchanged. Coordinates x are comoving; all curvature quantities in the previously used normal-frame convention, identified componentwise by the background coordinate axes to linear order. No exact nonlinear metric, actual Fermi tube, SI scale, or new gauge/coupling. Independent audit requested.

## 2769 [D/N] Causal-local polynomial spatial displacement and time derivative caps

From G2671 causal propagation, interior polynomial replacement is valid on |x|_infty<=R=1/20, 0<=s<=1/10: each coordinate of backward initial support has absolute value <=R+sqrt3/10<1, so the initial data are interior polynomial, with no periodic wrap. The Maxwell initial E is odd under full spatial inversion, B0=0; E remains odd, B even (curl changes parity). Thus Maxwell r,S even, F odd. Solid U is even (zero initial data and even forcing), and screened W even by spatial differential parity. All components under full inversion are even, not necessarily under each axis reflection individually. Spatial first derivatives at origin vanish whenever they exist (shown for R in G2770).

For polynomial tensor M(x,s)=sum M_{alpha,m} x^alpha s^m define positive scalar coefficient sums c_m^(d)=sum_{ij,alpha: |alpha|>=d} |M_{ij,alpha,m}| R^(|alpha|-d), d=0 or 2, using exact rational coefficients. d=0 bounds Frobenius norm by entry absolute sum; d=2 bounds center displacement divided by r² for any |x|_infty<=r<=R, because degree 1 absent. Same for time derivatives (parity preserved). For V=e^s U, source -18 e^-s S and retarded operator sin(sqrt(1+A)d)/sqrt(1+A). Nilpotent spatial A on the polynomial hierarchy (18 nonzero powers, indexed 0..17) expansion with A^k coefficient of kernel: sum over l>=0 of (-1)^(k+l) binom(k+l,k) d^(2k+2l+1)/(2k+2l+1)!. Use binom <=2^(k+l) and factorial split to dominate absolute by 2^k d^(2k+1)/(2k+1)! cosh(sqrt2 d); derivative similarly 2^k d^(2k)/(2k)! cosh(sqrt2 d). For d<=.1 cosh(sqrt2 d)<1.011 by geometric tail bound from first nonconstant term 1/100 and subsequent ratio <=1/600. Integrate with e^-u<=1 and each u^m exactly (beta integral). Thus contribution to ||V||, or displacement/r², bounded by sum 18*1.011*2^k c_m(A^k S) m! s_max^(m+2k+2)/(m+2k+2)!; for V_s reduce exponent/factorial by 1; for LV, AV and derivatives replace S with L S or A S, L=-Delta. V_ss=-(1+A)V-18e^-s S. Exact W_loc=(3/2)[-3e^-4s S+e^-3s(-V_s/3+LV-2AV/3)], P=e^-3s V+9e^-4s S. Drop e^-as<=1, apply positive caps including derivatives. Verified exact monomial parity, finite hierarchy and rational beta bounds (no time quadrature).

Outward rounded caps:
|quantity|norm sup|center-displacement coefficient (multiply r²)|
|---|---:|---:|
|W_loc|.764502|38.371645|
|P|.280612|14.645159|
|W_loc,s|22.542981|1065.854092|
|P_s|7.389919|256.009858|
Deliberately coarse, not actual local field values. Remainder cap valid uniformly on the stated comoving tube, not observer Fermi distances.

## 2770 [D/N] Screened actual Weyl spatial and temporal regularity without second source moment

Use all-band actual (not reference) screened residual Rbar = H Y/(1+L)+T_U U_s+e^-2s G_J J from G2713, J=i sqrt3 F, Y integrated G2711 (no reference restriction on that identity). For output q and positive pair mass c_q=sum_{p+k=q} a_p a_k, actual source |r|<=c_q/2, ||S||<=c_q, ||J||/|q|<=s(3+.5)c_q by J_s=3Sq+rq, J(0)=0. ||U_s||<=18s c_q by oscillator energy |g'|<=1. ||T_U||<=1/3, ||G_J(J)||<=2sqrt2 ||J||/|q|<3||J||/|q|. Integrated Y=3e^-s(cos(omega s)+sin(omega s)/omega)r0-6 integral_0^s e^(-s-u)cos(omega(s-u))r(u)du, omega=sqrt(1+L). Thus |Y|<=(1.5+4.5s)c_q, ||H||/(1+L)<=1. For residual W_R=(3/2)e^-2s Rbar (q=0 zero), ||W_R,q||<=(3/2)(1.5+21s)c_q<=5.4 c_q. For time derivative include exterior factor: Y_s-2Y <= [9+15s+(1.5+3s)|q|] c_q in absolute value (omega+1/omega<=|q|+2). Strain derivative <=[6+36s+12s|q|] c_q using ||(2+A)U||<=18s(2+2|q|)c_q (each sector (2+c L)/sqrt(1+c L)<=2+2|q| for c<=3, energy Green bound; sector projectors orthogonal). J term with exterior e^-4s derivative <= [10.5+42s] c_q. Thus ||W_R,q,s|| <= (3/2)[34.8+3|q|] c_q on 0<=s<=.1.

Inherited even positive separable a_j, fixedpoint coefficient intervals and analytic Bessel tail G2713. M=sum a_j <=.365462004914, M1=sum |q|a_j <=2.612778058568 (l1-coordinate bound), M15=sum |q|^(3/2)a_j <=18.757548118025: bound (sum |q_i|)^(3/2)<=2 sum |q_i|^(3/2) and for finite j |q_i|^(3/2)<= |j_i| ceil sqrt(|j_i|)/2, exact integer ceil. Tail coefficient for one |q|^m-weighted transform <= C |j|^(-4+m) with C=tail_p(3,a,K,m)*(3-m)*K^(3-m)/2 from analytic G2708 formula; extra 3/2 moment two-sided tail <= C K^(-(3/2-m))/(3/2-m), K=4096 is perfect square, m=0 or1. Pair masses bounded M², 2 M M1, 3 M M15 (by triangle/power inequality). Hence W_R Fourier series and first spatial and first time derivatives converge absolutely and uniformly, C^1 in (s,x). No assertion of a full 2nd derivative: weighted source order2 not established by this envelope. Caps:
||W_R||<=.721237376, spatial Euclidean Lipschitz <=10.312607963, log-time Lipschitz <=15.565801271. By parity center difference <=111.053772509 |x|_2^(3/2) (|1-cos u|<=|u|^(3/2)), valid also when the full second moment is not available. Both W and P thus C^1 on polynomial tube. No spacetime geodesic transport estimate inferred.

## 2771 [D/N] Sharper centered screened difference via even separable envelope

For actual even W_R coefficients, ||W_R(x)-W_R(0)||<=5.4 sum_{p,k} a_p a_k [1-cos((p+k)·x)]. Evenness of positive a makes the sum exactly M_actual²-C(x)² with C=sum a_p cos(p·x), <=2 M_actual(M_actual-C). For each separable product, cosine sum factors into product of real 1D sums (each even); after normalizing each by its mass, 1-abc<=sum(1-a,1-b,1-c) for a,b,c∈[-1,1] (telescoping). Bound each 1D cosine defect with min(2,j² r²/8) times inherited upper finite weights for |x|_infty<=r; tail min(2 times unweighted analytic tail, r times first weighted tail), since 1-cos u<=|u|. Multiply upper factor masses to get D upper for M_actual-C, then 10.8 M D bound. All arithmetic rational with directed inherited coefficients; retains real positive even envelope, not an assumption of even individual evolving rays. Examples:
|r|screened displacement cap|
|---:|---:|
|.0001|.000001158840|
|.001|.000045820927|
|.002|.000166341483|
|.003|.000355769599|
|.005|.000927071785|
|.01|.003384186509|
This sharper radius-dependent bound avoids large 3/2-moment constant. Add local term 38.371645 r² for total W. P centered bound 14.645159 r². All direct caps from frozen continuum, independent of dynamic numerical mesh.

## 2772 [D/N] Finite comoving hinge tube; qualitative local graph

Use cap G2771 plus time variations |delta s|<=d: epsW=38.371645 r²+cap(r)+38.108783 d (22.5429802598+15.5658012704 widened), epsP=14.645159 r²+7.389919 d. Inherited directed G2738,G2742,G2760 norm endpoints widened to exact decimals. For closed boxes around t=1.06 and1.085, r=.002, d=5e-6, epsW<.000510372, epsP<.000095531. In fixed normal-frame component convention, S=A:B=||W||²-||P||²/4 interval by inflating both norms. S>7.01569e-5 at early box, S<-3.10605e-5 late. Even allowing simultaneous tomography Frobenius errors eps_W,eps_B<=1e-4 relative to local true values, eps_A<=3e-4 and error <=4e-4*(Whi+Phi/2)+3e-8, measured S>5.48277e-5 early and S<-1.02636e-5 late. Thus true signed hinge is robust to displacement and the conditional estimation budget. Units not SI; not measured noise or actual finite-arm accuracy. G2745 inherited center W lower .0040699 across [1.06,1.085]; entire r=.002 spatial tube Wnorm>.00375007 (d=0 at each t). Continuity gives at least one D=1 crossing on every constant comoving x line in the tube.

Smaller r=.0015, no time padding on endpoint planes: t=1.064 S>7.04420e-6, t=1.085 S<-4.93386e-5. G2754 gives center ||W||>.0097070 and oriented sin(W,P)>.3008 throughout [1.064,1.085]. Both center A=W+P/2 and B=W-P/2 have orthogonal projection to P of magnitude ||W||sin(angle)>.009707*.3008. Subtract epsW+epsP/2 for off-center tube; both norms >.00271990 throughout. Every fixed comoving line here therefore meets a nondegenerate curvature right angle. This is an existence bound, not a proof of exactly one crossing on every line of the explicit tube.

Qualitative IFT: S is C^1 by G2769/2770, center unique root t_* transverse from G2762. In a sufficiently small (not explicitly quantified) neighborhood, unique C^1 t_*(x) graph, t_*(-x)=t_*(x) and gradient at zero vanishes. Locally |t_*(x)-t_*(0)|=O(|x|^(3/2)) using center spatial modulus and strict local time slope by continuity. Since center root unique on [1,1.10], compactness and uniform continuity exclude additional roots outside the IFT neighborhood for sufficiently small x; no numerical value of that uniqueness radius certified. Do not identify comoving lines with freely falling mirror worldlines or tube with a physical Fermi detector.

## 2773 [D/N/O] Finite-ray parity obstruction and two-length estimator

Important negative: at one common event, G2765 T_+,T_- average cancels mixed curvature exactly. At different points on opposite rays, inversion symmetry changes sign of mixed time-space tensor AND propagation direction. These two signs can cancel each other: finite ray average need not cancel odd mixed curvature. Exact linearized smooth metric counterexample about Minkowski g_0y=g_y0=a x² z, other perturbations zero, invariant under full spatial inversion as a tensor. Use undeviated rays x=±lambda, t=lambda, screen y,z (valid at first order); direct independent Hessian-Riemann contraction gives T_+=T_-=a lambda [[0,1],[1,0]], although T(0)=0. Optical estimator 6(L I-J(L))/L³ has leading a L/2 off-diagonal, survives opposite-ray averaging. This is a counterexample to an unjustified finite-arm extrapolation, not a new frozen K4 metric or instability.

If K along a given parallel screen/normal-frame path is C^1 and omega1(L)=sup||K'(v)-K'(0)||op, use G2766 Volterra estimate. Optical Khat(L)=K0+L K'_0/2+error <= L omega1(L)/2+M² L² cosh(sqrt(M)L)/20, timelike Khat(L)=K0+L K'_0/3+error <= L omega1(L)/3+M² L² cosh(sqrt(M)L)/12. Follows by integrating (L-v)v (timelike) or (L-v)v² (optical) with normalized estimator weight. Richardson combination 2 Khat(L/2)-Khat(L) eliminates first derivative of K along same path, with error <= L omega1(L)+ (3/2)M² L² cosh(sqrt(M)L)/20 optical, (2/3)L omega1(L)+(3/2)M² L² cosh(sqrt(M)L)/12 timelike. Use same initial tetrad, affine scale and initial conditions for both lengths; no claim two unrelated ray paths cancel. 72 numerical controls with symmetric matrix polynomial K(t) pass, plus exact counterexample. The C^1 regularity proven for electric Weyl and P does NOT automatically imply C^1 for complete pulled-back K (mixed magnetic Weyl, Ricci/trace, changing screen and tangent). Need independent treatment of these before using bound as certified measurement.

## Next gate / sandbox handoff request

Full finite detector remains OPEN. Request sandbox independent reconstruction of full frozen normal-tetrad Riemann (including isotropic Ricci/trace and time-space mixed/magnetic channels), using original scalar/vector/TT metric and constraints, with absolute continuum regularity/modulus and pointwise comparison to G2684/G2753. Identify background curvature and affine/time/proper-length normalization explicitly; verify constraint reconstruction and parallel frame transport along actual null/timelike paths before attempting finite-arm clock solve. If no sufficient smoothness, report obstruction and usable continuity modulus instead. Gravity next: sharper phase-aware bounds for mixed channel, then Jacobi integral estimates and actual photon-mirror-clock protocol; no assumption that even endpoint tomography holds unchanged over finite path. This is a ledger request, not a claim that sandbox has begun or returned. Preserve certified center results; no nonlinear/SM prediction.

## Artifacts (fresh scripts and completed logs)
<pre>
4bd440e76a5f86817a7c68aacc671d7fc2bc5f58f5a8e628177da412028cdf56  cone2769_spatial_polynomial.py
1e597371c8e73badf49128c4649f82706d7b1a6e931657b7e4cbe33800c5e248  cone2770_screen_modulus.py
4ba063a90a9b6f4b528dacff2a3e181c0e5412a4b7d190b1628334e9873b63d6  cone2771_even_envelope.py
f24cd6ea3e750ba8d554ae14662cec586ed9ab6345792611329056d1dafe3920  cone2772_spacetime_tube.py
c294d77cf5e6bb47e53d6426b36f1059c271373277ccbef1a23eb85cde14ce8e  cone2773_finite_ray_odd.py
e3047162844cebc506136502a2dc565b1e6832547d4ab08c1a58780223f8fa07  cone2769_spatial_polynomial_results.txt
ae927b17a9fa7ca6555b7e68d88ce1043ebaa6ad9acb0f256fc079bd76720119  cone2770_screen_modulus_results.txt
c2a879a0eed653262f320b12b7cc0d9a594d9975fea6f3022939c20e1e61d1b2  cone2771_even_envelope_results.txt
1efffd822e11fd54a78067890cfbbf391840da5f269bbac8b90b48f6a7d26bcb  cone2772_spacetime_tube_results.txt
1554e2a4f45bac224b83ac7e3187fe84e27ccbcaa96b4174daacaba46dba0fab  cone2773_finite_ray_odd_results.txt
</pre>
