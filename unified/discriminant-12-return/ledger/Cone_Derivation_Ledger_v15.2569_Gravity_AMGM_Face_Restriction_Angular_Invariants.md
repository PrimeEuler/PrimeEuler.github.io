# Gravity v15.2569 — Native AM–GM factor deletion, K4 face restriction, dimensional spectrum and angular invariants (2679–2683)

Prewrite live HEAD a02c2d9eac4da27244bbf573e7218bbdb4460cd7, actual latest ledger v15.2568_External_Audit_Round796; atomic additive expected-HEAD commit.

Parents v15.046 list AM–GM, General_K_Factor_AMGM_Hessian_Cone.md (blob 554728456c68f383e44c43ec7d4c1b4529c7e9bb), v15.1706 K4 Hadamard/tetrahedral geometry (blob d0440ac323931df9b61dc5db431268e37a69a72d), gates 2671–2674, v15.2567 (commit 3c7ca7678a41e77326c84ea146a8d1f12d516037). Audit Round 796 v15.2568 independently reproduced v15.2567 exactly, no error/collision. User requests continuation of AMGM midpoint selection, not changes to frozen K4 model. Additive-only; no Suzuki/far-tail, quarter weld, G, or physical parameter declared selected unconditionally.

## 2679 [D] Native deletion + geometric-mean recentering is an exact partial isometry

Let k=d+1 positive factors x_i, u_i=ln x_i, H_k=I-11^T/k, shape V_k=ker(1^T), s=H_k u. In native fixed-product Hessian geometry the shape norm is Euclidean up to common radial conformal factor. Here compare normalized shape spaces, not physical radial scales. Retain subset A of m factors, E_A coordinate extraction; normalized remaining factors x_j/G_A have log shape R_A s=H_m E_A s since H_m kills the old common mean. Thus recentering is precisely the original list-GM normalization, not a fit to tensor speeds.

R_A=H_m E_A|V_k, adjoint R_A* zero-extension on V_m, R_A R_A*=I_{V_m}. Ambient P_A=R_A*R_A=diag(1_A)-1_A 1_A^T/m, with rank t=m-1, symmetric orthogonal projector onto retained zero-sum shape. If m=1 it is zero (single-member list has no shape); m=k gives H_k identity on V_k. For nested B subset A, R_{B in A} R_A=R_B and P_A P_B=P_B P_A=P_B. In original log shapes this is exact deletion/recenter functoriality; no new metric choice per level. Law of total variance: ||s||²=||s_A-mean_A||²+||s_{A^c}-mean_{A^c}||² + m(k-m)/k (mean_A-mean_{A^c})². For single omitted factor i, ||s||²-||R_A s||²=k/(k-1) s_i².

Single omission A={all except i}: u_i=H_k e_i (here a tangent vector, not log coordinate), n_i=sqrt(k/d)u_i, P_i=H_k-n_i n_i^T. The k unit normals are regular simplex normals, n_i·n_j=-1/d (i≠j), sum_i n_i n_i^T=(k/d)H_k, sum_i P_i=k(d-1)H_k/d. This proves maximal normal-column projection from actual recentered list deletion. No attenuation parameter lambda in this partial isometry.

## 2680 [D/I] Exact STF restriction spectrum; 4->3 and 4->2 complementary trace weights

Take M symmetric tracefree endomorphism of V_k. Its literal restriction as a map on the retained input space (range still V_k) is M R_A*. Its Frobenius norm squared =tr(P_A M²), as can also be obtained as Hessian of directional reciprocal-pair AMGM gap tr[P_A(cosh(eps M)-I_V)]. Polarization gives K_A M=STF_{V_k}[(MP_A+P_A M)/2]. This is the compression of an orthogonal column projection in ambient matrix space to symmetric tracefree tensors, hence nonnegative, bounded above by 1. Eigenvalues are squared singular values of the restriction map, equivalently squared cosines of principal angles between the STF space and the column subspace. Only IF adopted as normalized dynamical principal stiffness do these become squared characteristic speeds.

Write V_k=U⊕W with U=Ran P_A dimension t=m-1, W=ker P_A dimension r=k-m, d=t+r; assume t,r>=1. Orthogonal STF blocks:
- internal traceless U block: eigenvalue 1, multiplicity t(t+1)/2-1;
- internal traceless W block: eigenvalue 0, multiplicity r(r+1)/2-1;
- cross symmetric U-W block: eigenvalue 1/2, multiplicity tr (product t times r);
- trace-balanced bridge proportional to r P_A-t(I_V-P_A): eigenvalue r/d, multiplicity 1.

Proof directly by block decomposition: cross norm split equally between columns, trace bridge has retained norm fraction (t r²)/(tr²+rt²)=r/d; trace-free projection removes the remaining isotropic trace. Entire multiplicities sum d(d+1)/2-1. For complementary U/W projections, K_U+K_W=identity and trace weights r/d and t/d sum to 1.

For K4 (d=3), retaining m:
4 factors: {1:5}
3 factors: {1:2,1/2:2,1/3:1}
2 factors: {0:2,1/2:2,2/3:1}
1 factor: {0:5}.
Braces denote eigenvalue:multiplicity. Thus 1/3 and 2/3 appear as exact complementary trace-energy ratios in the four-factor face/edge shape restriction, with 1/2 cross-slot norm. This 2/3 occurrence is not automatically our earlier bath drift, parabolic segment, or a new physical gravitational ratio. Note multiple-omission rank deficiency and zero velocities are algebraic restrictions, not physical extra modes. For single omission r=1, no W-STF block, matches Gate 2671 normalized STF symbol exactly, and matching archived principal acoustic family v15.2567 yields lambda=1, alpha=1/2, eta=d/4=3/4 at d3. The native restriction rule therefore supplies a conditional selector stronger than a fitted coefficient: IF material derivative energy is the norm of the recentered face restriction, no independent lambda remains. Still need derive that specific physical input-output restriction from equations/transport.

## 2681 [D/O] Exact negatives: reciprocal symmetry, omission convention, and discrete-direction obstruction

Plain omission E_A without recentering retains residual mean. Single omitted i gives H_k E_A^T E_A H_k=H_k-(d/k)n_i n_i^T. Its normalized one-sided tensor norm has lambda=d/k, not 1. K4 gives T,V,S squares (1,5/8,1/2), equivalent eta=15/16. This is distinct from native shape deletion and diagnoses why geometric-mean recentering matters. Conversely two-sided restriction P_i M P_i alone has (1,0,1/3) for d3 quadratic Rayleigh/eigenvalues. Both input-only and input-output shape restrictions can be defined canonically; no original factor permutation forces input-only physical transport.

Native factor inversion x_i->G²/x_i fixes full G and reverses shape. It does NOT swap A and G: A(x^-1)=1/Harmonic(x), G(x^-1)=1/G(x). Example (2,3,1/6) G=1, A=31/18, A_inverse=41/18, H=18/41. Pair reciprocal exchange preserves cosh gap; for k>=3 G-normalized A generally not even. Permutation, positive homogeneity and inversion-even shape energy still leave a continuum:
F_alpha=C G(B)[(A(B)/G(B))(A(B^-1)/G(B^-1))]^(alpha/2).
Normalized shape factor is inversion-even and permutation/O(d)-invariant, >=1 for alpha>=0. At B=b0 exp(2eps M), it matches quadratic shear eta=d alpha/2 for arbitrary alpha, just as v15.2567; d3 test M=diag(2,-1,-1) exact coeff 4alpha. Hence no symmetry-only eta selection, even with this stronger inversion condition. Do not equate inversion-even shape energy with full homogeneous energy self-duality F(B)F(B^-1)=C² (different condition). The outer AM/GM exchange symmetry of a mean is an extra choice; an ordered pair A>=G cannot be swapped by positive factor transformation except equality.

K4 Hadamard frame B (4×3 rows sign triples /2) is orthonormal, BB^T=H4. Unit normals are the four signed body diagonals (1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1) divided by sqrt3. All 24 original permutations act as signed coordinate permutations on V4. This supplies four native directions, not a continuum of wavevectors. If a spatial O(3)-covariant symbol is independently available, it transports the single-face formula to every direction; S4 alone cannot. Explicit tetrahedral-covariant principal-symbol deformation L(q)M=STF[D(q)M+M D(q)], D(q)=diag(q_x²,q_y²,q_z²)-|q|² I/3. All four body-diagonal q have D=0, yet at q=e_x and M=diag(0,1,-1), L=-2M/3. For sufficiently small real coefficients, adding this to baseline symbol preserves its strictly positive principal form (bound by operator norms); all four face values agree while other directions differ. All 24 signed-permutation covariance identities verified exactly. Do not infer isotropic full physical propagation solely from four face checks. Frame average of face projectors is (d-1)/d I_V, so averaging before spectral decomposition erases sector distinctions.

## 2682 [D/N] Native K4 26 oriented directions, exact spherical moment rule and STF Weyl readout

In same Hadamard frame, native list subdivisions give:
- balanced 2+2 split (e_i+e_j-1/2*1), six oriented coordinate-axis directions;
- pair edge differences e_i-e_j, twelve oriented face-diagonal directions;
- single omitted factor normal H4 e_i, eight oriented body-diagonal directions including negatives.

Exact normalized coordinates have respectively 1,2,3 nonzero equal magnitude entries 1,1/sqrt2,1/sqrt3. Hence geometry itself has matching direction-cosine sequence, including earlier arccos(1/sqrt3)=54.7356 degrees; this is separate from STF singular values and not identification of spatial direction with velocity. Counts 6+12+8=26. Distinct antipodal points included in weights below.

Solve for orbit-constant weight per point a,b,c by requiring normalized constants, <n_x^4>=1/5 and <n_x² n_y² n_z²>=1/105:
6a+12b+8c=1, 2a+2b+8c/9=1/5, 8c/27=1/105.
Unique positive solution a=1/21,b=4/105,c=9/280. Then all monomial spherical moments total degree<=7 agree exactly, using zero for any odd exponent and (i-1)!!(j-1)!!(k-1)!!/(i+j+k+1)!! for all even exponents. Exact 120 monomial tests. Equal weighting instead gives <n_x^4>=22/117≠1/5. This is a constructed exact spherical cubature on the native directions, not a physical probability or claimed new general cubature theory. Weights selected by matching ordinary isotropic moments, not implied by AMGM alone.

Operational relevance: if local directional values h_W(n)=n^T W n of any real STF electric Weyl tensor W, and h_P(n)=n^T STF(P) n of stress, are available in one orthonormal frame, the standard isotropic moment identities yield EXACTLY with this same finite rule
sum w h_W²=(2/15)||W||_F²,
sum w h_W³=(8/105)tr(W³),
D_balance=sqrt(sum w h_P²)/(2sqrt(sum w h_W²)).
Last formula when W nonzero; all 26 directions need not be separately measured for antipodally even h, 13 axes suffice with double weights. Verified quadratic+cubic formulas with 25 exact random STF matrices including offdiagonals. This gives a finite exact angular contraction control for existing Weyl/pressure apparatus, not a claim that actual ray/radar data have recovered h_W or h_P at sufficient accuracy. Prior Z quarter signal remains too small for archived finite rays. Need use local decomposition and calibrated ray error separately.

## 2683 [N/O] Reproducibility, handoff and next gate
cone2679_amgm_face_restriction.py SHA256 3e618a2040ea66356d7d84f7cb4392c311fd0e736973ff87f254c1b8803bd449, Git blob 9354c59fbb2f5cd29a1032689e8caac8b3a87261; cone2679_amgm_face_restriction_results.txt SHA256 2a764b7f0c81310306856fe01c765f2965d2aa0eae90375c97381fa1cb382bd0, blob db56d4ec731ccf60a5b210ea42064244011f4654. Exact SymPy run completed: 246 deletion/frame/block/nesting controls k=2..10 (all single removals, representative nested prefix subsets; general formulas analytic), all 24 factor perms, spectral counterexamples, inversion-even control, 26 native-direction counts, 120 monomial tests and 25 independent arbitrary STF matrix controls. Independent external audit requested. No old numerical runs or frozen producer modified. Positive selection is conditional on native face restriction as actual material transport, not yet derived; outer mean symmetry and full O(3) physical covariance still independent. Next: seek tensor carrier from actual factor-coordinate transport chain or demonstrate no-go, and use this angular rule as a consistency control for finite-time continuum Weyl denominator (separate still-open gravity program). No new numerical ray or continuum Weyl solve in this entry.
