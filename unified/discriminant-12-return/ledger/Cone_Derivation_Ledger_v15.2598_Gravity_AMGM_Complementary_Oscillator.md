# Gravity v15.2598 — Native AMGM complementary oscillator completion, causal fronts and sector stop bands (2700–2705)

User parked wireless-power discussion and requested return to AM–GM frequency-dependent inertia. Parents v15.2569 gates 2679–2683 (native face restriction), v15.2570 local screened Weyl closure, v15.2595 directional inertia / hyperbolic TE comparison. Audit Round 799 (543cefdbe85b189ed51e98fcea0b40b99e1f37f4) independently hand-verified pole and angle calculations and reran entire v15.2595 script without error. This entry makes a NEW positive-energy linear oscillator comparator, NOT a change to frozen gravitational K4, eta, Weyl observable, or any certified object. Keep pending finite-time Weyl denominator gate open. No new physical selector, scale, G, material fit or wireless-power branch.

## 2700 [D] Native face-coupled internal oscillator Schur reduction, exact equal-face cancellation

Let U be a real symmetric tracefree (STF) 3x3 carrier on the K4 zero-sum shape space V4. For unit n define P_n=I-nn^T and B_n U=U P_n with range in ambient matrices (equivalent restriction to retained input space), and C_n U=Un. Then
K_n=B_n^*B_n : U -> STF[(UP_n+P_nU)/2],
J_n=C_n^*C_n : U -> STF[(Un)n^T+n(Un)^T]/2,
K_n+J_n=I_STF.
K_n eigenvalues lambda_T=1 (2), lambda_V=1/2 (2), lambda_S=1/3 (1), J_n complementary 0,1/2,2/3. Multiplicities in parentheses. Proven v15.2569, no oscillator physics assumed there.

For any linear map G, take positive-energy undamped modes U,Y with
L=(m0|Udot|²+mr|Ydot|²)/2 - <U,Kbare U>/2 - mr Omega² |Y-G U|²/2,
m0,mr,Omega>0, Kbare>=0. Fourier in time convention exp(-i omega t) gives
(Kbare - m0 omega² I + mr Omega² G^*G)U - mr Omega² G^*Y=0,
(Omega²-omega²)Y=Omega² G U.
Eliminate Y away from pole: Kbare U=omega² M_eff(omega)U,
M_eff=m0 I+mr Omega²/(Omega²-omega²) G^*G.
Negative effective inertia above internal resonance is possible despite positive energy in expanded variables. It is a Schur response coefficient, not negative rest mass. Damping in Y adds -mr gamma |Ydot|² to energy derivative (gamma>=0); the real pole/zero discussion below is undamped, not asserted as exact lossy frequency intervals.

Tet normals n_i=(±1,±1,±1)/sqrt3 with an even number of minus signs. Equal independent face baths G=(B_1,B_2,B_3,B_4), same mr and Omega, give G^*G=sum K_i=(8/3) I exactly since sum P_i=(8/3)I. Thus native full symmetric independent face bath yields scalar inertia, no splitting. Uniform bath projection on common ambient matrix slot has Gram (1/4)(sum B_i)^*(sum B_i)=(16/9)I and face-difference bath (8/9)I. Even assigning distinct uniform and orthogonal-difference oscillator frequencies remains scalar for THIS coupling. This is not a general no-go for tetrahedral symmetry: a DIFFERENT equal normal-scalar probe G_i(U)=n_i^T U n_i has Gram (8/9) times off-diagonal STF projection in cubic coordinates, rank3 with two diagonal zero modes. It realizes a 2+3 split, not generically the propagation-direction SVT 2+2+1. All identities exact symbolic controls.

## 2701 [D/N] Direction-selected normalized face model: staggered inertia zeros but changed low-speed ratios

Choose G=B_n for a fixed direction, Kbare=m0 c0² k² K_n, r=mr/m0, normalized Omega. Then M_eff/m0 sector m_lambda=1+r lambda/(1-omega²/Omega²). Zero at omega/Omega=sqrt(1+r lambda). Above common pole all three negative initially, then S, V, T recover positive in that order. If n is identified with q/|q| for all q, normalized G(q) is a spatial order-zero NONLOCAL multiplier, not a proved local material theory. If n is fixed by a material interface, it can instead be a preferred direction; these interpretations must not be conflated.

Low-frequency speeds c_lambda²=c0² lambda/(1+r lambda). Thus for any r>0 the normalized speed ratios differ from frozen K4: with illustrative r=1, relative to T, S,V,T squares 1/2,2/3,1 rather than 1/3,1/2,1. No universal AMGM mass ratio or fixed r selected. With r=1, zero frequencies S,V,T sqrt(4/3),sqrt(3/2),sqrt2. Example omega/Omega=1.2: masses (.242424,-.136364,-1.272727); at 1.3: (.516908,.275362,-.449275). This is mixed across polarizations, not by itself a spatial hyperbolic isofrequency surface for one fixed polarization. Equal-face scalar cancellation and normalized-direction results differ by physical hypothesis (selected face vs all faces).

## 2702 [D/N/O] Local retained-face derivative oscillator, common stop band and null-front obstruction

For real q let Qcross(q) denote cross product by q, and define local B(D) as curl applied to the rows of U (up to harmless sign / Fourier i), C(D)=div U. By direct matrix identity
||U Qcross(q)||²=|q|²||U||²-||Uq||²,
B(q)^*B(q)=|q|² K_n, C(q)^*C(q)=|q|² J_n.
In physical space their integrated sum is ||grad U||² (periodic or decaying, modulo boundary term). Kbare=m0 c0² B^*B is the exact G2671 normalized principal spatial operator: eigenvalues c0² lambda |q|²; NOT the full frozen time-dependent sourced solid equation. Both principal-symbol maps are local differential operators.

Use the expanded Lagrangian of 2700 with G=ell B(D), length ell>0, internal ambient matrix Y. Dimensionless variables x=omega²/Omega², kappa=c0 |q|/Omega, delta=mr ell² Omega²/(m0 c0²)>0. For each coupled sector a=lambda kappa², b=delta a, normalized characteristic polynomial from 2x2 block:
x²-(1+a+b)x+a=0.
Both roots positive for kappa>0; discriminant (1+a+b)²-4a=(1-a+b)²+4ab>=0; equivalently positive full stiffness. Additional 4 orthogonal ambient auxiliary oscillator directions at omega=Omega decouple (B(q) rank5 for q!=0). At fixed x, a=x(1-x)/(1-(1+delta)x). Thus ALL sectors have common propagation stop band (Omega/sqrt(1+delta),Omega), not mixed-sector gaps. Low k slopes retain original speeds, but high-k/front speed squares c0² lambda(1+delta) so tensor front exceeds c0 for ANY nonzero delta. Positive retained-face loading cannot preserve both the original low T speed and the original null front by keeping bare stiffness fixed. Restoring high-front speed by lowering c0 alters low-speed normalization. This is a genuine negative for a fundamental vacuum model, not a general prohibition of finite-band effective metamaterials. Test delta=.5625 gives common gap (.8,1)*Omega and T front 1.25*c0. At kappa=1000 T high/kappa=1.250000144. 100 random directions, both normalized and local full 14D eigenvalue comparisons: sector eigenvalue error<=1.23e-15, full eigenvalue error<=1.43e-14, Schur max<=2.44e-15. No negative energy branches.

## 2703 [D] Complementary LOCAL column completion preserves the null cone

Instead couple the oscillator to precisely the omitted/normal column: G=ell C(D), now Y a vector (3 auxiliary DOFs). Same bare Kbare as 2702. For any k!=0, C(q) rank3, tensor sector in kernel, vector and scalar have coupling squares (1-lambda) k². Define same dimensionless delta. Then
a=lambda kappa², b=delta(1-lambda) kappa²,
x²-(1+a+b)x+a=0 (lambda=V,S),
T strictly decoupled omega²=c0²|q|² (two modes); no T auxiliary oscillator associated since C T=0. At k=0 all five U have zero frequency and three Y have Omega. For lambda=V,S and delta>0 both roots positive. Full 8D expansion uses only positive energies.

Causality: write v=Udot, pi=sqrt(mr/m0) Ydot, X=c0 B U, Z=sqrt(mr/m0) Omega(Y-ell C U). The first-order energy variables satisfy
v_t=-c0 B^* X+g C^*Z,
X_t=c0 B v,
Z_t=Omega pi-g C v,
pi_t=-Omega Z,
g=sqrt(mr/m0) Omega ell=c0 sqrt(delta).
Formal adjoints are real spatial L2 adjoints; principal differential blocks are skew-adjoint as evolution generators, giving symmetric hyperbolic first-order energy form and finite propagation bounded by the largest normal characteristic magnitude (zero-speed constrained variables harmless). Total stored energy m0/2*(||v||²+||pi||²+||X||²+||Z||²) is nonnegative; local energy flux bound follows from symmetric principal matrices. Principal squared characteristic speeds are eigenvalues of c0² B(n)^*B(n)+g² C(n)^*C(n), hence
v_front,lambda²=c0²[lambda+delta(1-lambda)].
At low k, omega/k -> c0 sqrt(lambda). T unaffected at all k. Requiring all fronts <= c0 is equivalent to 0<=delta<=1. Requiring all nonzero fronts saturate the *same* c0 uniquely forces delta=1 within this one-parameter family. At delta=1, principal completion c0²(K_n+J_n)=c0² I exactly for all directions, so all nonzero energy characteristic speeds equal c0, while the original low frequency SVT speed spectrum survives. This is a complementary positive-energy local realization, conditional on extra postulate of common front saturation. Geometry alone does not force that saturation, identify Omega, or prove existence of these physical internal DOFs. Scale ell=sqrt(m0/mr)c0/Omega at delta=1, not derived absolute scale. No alteration of gravitational K4 claim.

## 2704 [D/N] Same AMGM ratios now at sector stop-band edges

For V,S with delta>0 and real fixed omega away from pole,
kappa²=x(1-x)/[lambda-(lambda+delta(1-lambda))x].
Define x_*=lambda/[lambda+delta(1-lambda)]<1. Propagating real |q| for 0<x<x_* and x>1; no real |q| for x_*<x<1 (in an interface problem normal wave number may become imaginary; not a cosmological spacetime). T always real wave number; do not use removable expression at x=1. At x=x_* the finite-k description has no real finite root; at x=1 V/S no nonzero real wave number (Omega at q=0). No physical conclusion about UV modes beyond applicability of effective continuum.

At common-front saturation delta=1, exact low-frequency speed ratios reappear as relative lower edges:
S gap (Omega/sqrt3,Omega), V gap (Omega/sqrt2,Omega), T no gap.
For 0<omega/Omega<1/sqrt3 all propagate; between 1/sqrt3 and 1/sqrt2 only V,T; between 1/sqrt2 and 1 only T; above 1 all three again propagate (upper polariton branches for S,V). This is selective absorption-free evanescence in lossless model, not attenuation by dissipative loss. Because isotropic for each polarization, not an indefinite spatial isofrequency cone in a single mode; directional anisotropic physical material would need another hypothesis. Nice structural connection to earlier exterior-wave question within toy model, not solution of copper reflection.
Numerical 8D eigensystem checks at five delta values incl 0,.25,.5,1,1.5 and 100 random directions, full eig error<=2.14e-14, Gram complement/saturated principal residual<=5.03e-15; exact polynomial controls via sympy. At delta=1:
kappa=1 : S roots (.42837299,1.34777468), V (.54119610,1.30656296), T 1.
kappa=1000 : S low .57735008 high 1000.00033, V low .70710660 high 1000.00025, T 1000.
omega/Omega=.6: kappa² S,V,T=(-8.64,1.64571429,.36);
omega/Omega=.8: (-.75130435,-1.64571429,.64);
omega/Omega=1.01: (.02985586,.03942321,1.0201); see raw output for exact numerical values. No unstable expanded eigenfrequency in tested grid, and positive-energy form proves stability in undamped model.

## 2705 [O] Gate status / return to gravity

Complementary input-column completion is an exact *construction* with a new auxiliary pole, not a derivation of physical constitutive energy or a correction to the frozen gravitational model. The different face-bath couplings are not equivalent; explicit negatives preserved. No claim of negative gravitational/rest mass, violation of light cone, or fit to copper. Wireless power parked per user. Next: can the previously frozen covariant K4 source/response equations supply this complement dynamically (not merely a phenomenological oscillator)? If not, keep comparator separate and return to the pending actual finite-time Weyl denominator (v15.2570) using screened Green tails / exact initial density anchor. Independent audit requested of Schur forms, first-order energy signs, causal speed condition and stop-band thresholds.

Reproduce:
python cone2700_amgm_inertia.py
python cone2701_complementary_inertia.py
Outputs archived. No prior scripts modified.

SHA256 provenance:
b50a4ff5fbc67f19c4423e0ea40830d441a3aeb1556ed6dc3efd9d9690a46936  cone2700_amgm_inertia.py
c68b9f61e7468b3c8a0544da385031d7b3a0286bb2d5a7e0482ef1403e764847  cone2700_amgm_inertia_results.txt
a8da9ef1fed32b3cd4a5bcdafa3dffc6125837a6ec62a9f1373a5e09a0f4f4df  cone2701_complementary_inertia.py
f796a59d530f3357e7f5bf22cb99d958f1b9a2c75bb451f686c10073b083f676  cone2701_complementary_inertia_results.txt
