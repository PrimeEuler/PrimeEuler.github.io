# Cone Derivation Ledger v15.2821 — Gravity: odd retarded phase ladder and direct global bandwidth (G2879–2885)

2026-12-25. Additive continuation from v15.2819 (3bf94fa); independent Audit Round 821 v15.2820 (2d2c9f7) cleared G2872–2878 without discrepancies. New results below are not yet independently audited.

Scope: existing normalized three cyclic parabolic-plane pp-wave detector model, h=.5,L=5,c=1, same tilt-null and weighted nuisance quotient, synchronized common clock and fixed geometry. k real unit propagation direction; E complex TT curvature amplitude with real transverse basis E=A E+ + B Ex, tau=|A|²+|B|², ||E||_F=sqrt(2 tau). Phase margin eta=|Im(conj(A)B)|/tau in (0,1/2]. All compared nonzero physical states have at least the specified margin. No new interaction, strain calibration, physical Hz or claim of an operating apparatus. Distinguish formal exact moments from finite-frequency data.

## G2879 — Odd retarded phase is a direct direction marker

Write H5(k,E) for G2854's unweighted highest odd static coefficient (12 times D^5 coefficient). Local ray parameter D, q=D², plane coordinate x=k_x. Symbolic first retarded moment from G2873 gives
[D^7] f1 = (1+x) H5/96, [D^5] f0 = H5/12.
Subtracting 12 f0 (common clock reference G2876) preserves highest degree. Both exact identities in ambient STF variables, before TT substitution. The squared norm of the real H5 row on any real orthonormal TT plus/cross amplitude basis is exactly (1+x)^4. Verification contracts H5 row against P_ik P_jl + P_il P_jk - P_ij P_kl (P=I-kk^T), reduces modulo k²=1 and compares polynomials. Hence row norm=(1+x)^2.

Cyclic rotations give B_i=H5_i and J_i=(1+k_i)B_i (at the formal centered phase jet, not raw finite frequency). With phase floor eta, the real quadrature coefficient matrix has sigma_min >= eta sqrt(tau), since determinant magnitude=eta_actual tau and sigma_max<=sqrt(tau). Thus |B_i| >= eta sqrt(tau) (1+k_i)^2. B_i=0 iff k_i=-1, for nonzero amplitude and positive eta. Direct exact inverse: k_i=J_i/B_i-1 when B_i!=0, k_i=-1 otherwise. This is a propagation-direction readout independent of unknown polarization amplitude under stated phase floor. The first-moment jet is an additional observable, not obtained by static data alone. No claim for eta=0; real linear polarization can produce further zeros. Existing static injectivity G2869/G2872 remains a separate result.

Use signed ray odd difference o(q)=(raw(+sqrt(q))-raw(-sqrt(q)))/(2 sqrt(q)); q=2,...,7. Odd nuisance is degree <=1 in q. Define L_(degree,coefficient) by rational weighted least-squares on these six points with W_q=2q/[2+(11-q)^2+(q+1)^2]. Both L_(2,2), L_(3,3) annihilate affine q. At static B=12 L_(2,2)o; G2879 also prints cubic-fit q^2/q^3 weights for independent reproduction.

## G2880 — Exact uniform static upper gain

G2859 lower weighted gain >17/500 on polarization amplitude; new exact upper bound <1/2. Use the same two stereographic charts and weight squares, take trace of the 2x2 weighted Gram matrix (squared Frobenius norm), clear positive chart denominator, and certify positivity of (1/4 - trace) via exact Bernstein subdivision (north 4 accepted leaves, south 2). Therefore physical TT tensor norm gain is in (.024,.36) since ||E||_F=sqrt(2)||a||. No approximation to the chart inequality.

## G2881–2882 — The complete highest odd retarded-moment ladder

Centered phase u=t-k·X-12. On each segment absorb integration kernel into polynomials A(D,l) (static acceleration term), B(D,l) (coefficient of -i omega). Then f_n=integral [A u^n + n B u^(n-1)] dl with second term absent n=0, and raw centered response=sum_n (-i omega)^n f_n/n!. Symbolic f0 and f1 match G2873/G2876. Exact n=0..4 checks: degrees 5,7,9,11,13; coefficients H5(1+x)^n times 1/12,1/96,1/480,1/1920,1/6720.

All n proof: deg_D A<=6,B<=8,u<=2. In second segment replace l by 1-l; both leading u_2=c l with c=(1+x)/2. Name coefficients a0=[D^6]A, a1=[D^5]A, b0=[D^8]B, b1=[D^7]B, u0=[D²]u, u1=[D]u, primed for second segment after reversal. Exact polynomial checks a0+a0'=0,b0+b0'=0,u0=u0'=cl imply [D^(2n+6)] f_n=0 for all n. For n>=2 the next coefficient is c^(n-2) integral_0^1 l^(n-2) times
c² l²(a1+a1') + n c l[a0(u1-u1')+b1+b1'] + n(n-1)b0(u1-u1').
Integrate each monomial l^j in bracket by factor 1/(n-1+j); symbolic rational simplification with n nonnegative integer yields c² H5/[2(n+1)(n+2)(n+3)]. Base n=0,1 verified separately. Thus all n>=0:
[D^(2n+5)] f_n = (1+x)^n H5/[2^(n+1)(n+1)(n+2)(n+3)].
Polynomial equality extends through c=0; degree is upper bound if H5=0. The sequence is a directional power ladder with known rational prefactors, not the AM/GM 1/sqrt(n) ladder. This is for formal polynomial moments of the model, not extrapolated real mirror apertures at large D. The six physical q samples cannot resolve arbitrarily high polynomial degree, and higher derivatives are not directly accessible from a single frequency.

## G2883 — Exact finite-frequency marker bounds

Let T_w be full whitened projected transfer, stack three cyclic planes /sqrt3, centered by multiply exp(i 12 w). Let o_w be odd ray data in each plane after same centering. Define actual finite-frequency B_w=12 L_(2,2)o_w and J_w=96 i/w L_(3,3)o_w for real nonzero w (unweighted stack of 3 coordinates). Both annihilate nuisance in projection, and exact dual norm via Gram W: ||delta B_w||<=11 epsilon, ||delta J_w||<=66 epsilon/|w|, epsilon=||delta T_w||. The second division is a potential noise penalty, not physically noise-free.

Expansion B_w=B0-iw B1+RB, J_w=J0-iw J1+RJ, B1=12 L_(2,2) f1^odd, J1=48 L_(3,3) f2^odd. J0=(1+k_i)B0 per coordinate. Use exact monomial grouping into 5 E-coordinate coefficients, round each sqrt upward to .001 and sum, degree-weight for k, upper bound sqrt3 by 2. Pair Lipschitz coefficients for B1: (80.634,141.46); J1: (140.1,310.688). Direct residual first correction R1=J1-diag(1+k_i)B1: (88.366,274.132). Here pair bound type L_e e+L_k md with e=||E-F||_F, m=max(||E||,||F||), d=||k-l||.

G2876 remainder multiplied by B dual => ||delta RB||<=w²(85536 e+270864 md). For J, expand centered alpha0 and omega beta through second order. Taylor remainder of exp at real arguments <=|w u|³/6; derivative difference <=w³ max|u|² |delta u|/2 (absolute powers of w); beta term second-order exp remainder analogous. From G2873 |u|<=6, |delta u|<=6d and alpha0,beta bounds, unintegrated cubic remainder coefficients E,k = 48*6³/6+72*6²/2=3024, 60*6³/6+48*6²*6/2+144*6²/2+72*6*6=12528. Multiply by integration/projector factor6, J dual 66/|w|: ||delta RJ||<=w²(1197504e+4961088md).

Define R_w=J_w-diag(1+k_i)B_w. R_w=-iw R1+RJ-diag(1+k_i)RB. Since diag norm<=2, difference norm<=d and ||RB(l,F)||<=85536 w² m, obtain
||delta R_w|| <= |w|(88.366 e+274.132 md)+w²(1368576 e+5588352 md).
All constants rational upper bounds. R_w not assumed zero at finite frequency.

## G2884 — Direct global finite-frequency band (8000x prior halfwidth)

From G2874 and G2876 define Pe=20.236|w|+7776w², Pk=45.109|w|+24624w². Static tensor-transport estimate e<=42 eps0+289 md and eps0<=epsilon+Pe e+Pk md. For |w|<=1e-5 exact rational checks yield e<=43 epsilon+293 md. Also full gain between (.024-Pe)||E|| and (.36+Pe)||E||. If smaller norm < m/16, triangle inequality gives epsilon>(.024-Pe-(.36+Pe)/16)m>.0012m; then md<=1667 epsilon.

Comparable amplitudes: each >=m/16. A good coordinate i has at least one endpoint k_i or l_i >=-5/7; choose that endpoint separately per coordinate. At most one coordinate bad (2*(5/7)^2>1). If bad coordinate j, its difference in magnitude (both endpoints negative) is bounded by sqrt24/5 times norm of other-coordinate differences, via norm-square identity and other-coordinate norms <=sqrt24/7. Thus d<=sqrt2 ||delta good|| <1.5||delta good|| for nonzero d. For chosen endpoint, static |B_i| >= (4/49)eta ||E||/sqrt2 > (8/147)eta ||E||. For |w|<=c eta, c=4e-8, from G2883 correction ||B_w-B0|| <= (80.634|w|+85536w²)||E||, and 8/147-80.634c-85536c²/2>1/19. Hence selected |B_w,i|>eta m/(19*16).

Subtract J_w=diag(1+k_i)B_w+R_w across endpoints, and use selected B_w,i for each good coordinate, other endpoint factor 1+k_i or 1+l_i<=2. Taking good-coordinate vector norms,
md <= (456/eta)(||delta J_w||+2||delta B_w||+||delta R_w||).
Substitute dual and residual bounds and e<=43 epsilon+293 md:
(1-K)md<=C epsilon,
K=(456/eta)[|w|(293*88.366+274.132)+w²(293*1368576+5588352)],
C=(456/eta)[66/|w|+22+43*88.366|w|+43*1368576w²].
For |w|<=c eta, K maximized at |w|=c eta, eta=1/2; exact fraction check gives K<=.477404669593<.5. So md<=2C epsilon in comparable branch and e<=43 epsilon+293 md. At equal data and positive amplitudes this forces k=l and E=F. Nonzero amplitude vs zero separated by gain. At w=0 use prior static global certificate (not the J_w extraction).

Thus GLOBAL injectivity for every nonzero normalized |w|<=4e-8 eta and phase floor eta, plus static. 8000 times G2876 halfwidth 5e-12 eta. At circular eta=.5 halfwidth 2e-8; eta=.25 halfwidth 1e-8; eta=.05 halfwidth 2e-9. This bypasses small static Plucker separation in the finite-frequency proof. The explicit direct inverse error coefficient is very pessimistic and grows as 1/|w| near zero; use G2876 static-based estimate rather than direct ratio there. No claim optimal frequency band or useful physical noise sensitivity.

## G2885 — Numerical direct marker diagnostic and limitations

Vectorized actual G2848 quadrature with centered transfer, as G2875. 306 directions (300 Fibonacci plus 6 axes), 8 unit amplitude elliptic states per direction/phase floor (both helicities, 4 rotations), phase margins .05,.25,.5, eight nonzero frequencies. Verify transfer against scalar dynamic at one direction per frequency (<1e-12). Construct exact contrast dual on projected data and confirm its measured norms 10.9948511,65.1672469 (before 1/w factor), below certified 11,66. Report normalized marker defect ||J_w-diag(1+k)B_w||/||B_w|| and oracle-selected coordinate ratio error |Re(J/B)-1-k_i| for k_i>=-5/7; oracle selection is diagnostic, not a deployable estimator. For eta=.25:
| w | median marker defect | max marker defect | max good-coordinate error |
|---:|---:|---:|---:|
| .000001 | .000001515 | .000003991 | .000004438 |
| .0001 | .00015370 | .00039694 | .00043507 |
| .002 | .00307196 | .00810119 | .00896504 |
| .01 | .01535336 | .04419909 | .05134172 |
| .03 | .04608615 | .16653599 | .23971829 |
| .1 | .15075533 | .74177806 | 1.82211204 |
| .2 | .27947316 | 1.38804841 | 4.60957329 |
| .4 | .50617491 | 3.74676335 | 28.16773236 |

Illustrative six eta=.25 directions: select two largest measured |B_i|, use real ratios clipped to [-1,1], normalize if their joint norm>1, infer missing component via sphere constraint with both signs, select sign with smallest actual full-frequency transfer least-squares residual. Max angular errors .3097° at .002, 1.5175° at .01, 4.3379° at .03, 12.0667° at .1, 19.7318° at .2, 81.7042° at .4. These are six examples, not a certified estimator. Across broader survey large ratio errors at higher w, especially low eta, show that raw finite-frequency moments cannot be treated as exact static direction ratios. Noiseless quadrature only; no stochastic experiment or continuum bound above G2884.

Next: exploit the exact highest odd moment ladder for coherent two-frequency or multi-frequency synthesis (cancel first-order bias while preserving nuisance cancellation). Compare direct marker initialization followed by variable projection versus static-only initialization using same held-out states; separately certify finite-frequency gain and curvature with intervals if aiming at practical bandwidth. Maintain separate claims for eta=0 and for experimental readout/physical scale. Independent audit requested G2879–2885.

## Reproduction artifacts

Python, NumPy, SciPy, SymPy; OPENBLAS_NUM_THREADS=1. Imports of earlier G2873, G2875, G2870, G2854, G2866, G2858/G2859, G2843, G2838 and transitive dependencies from research-notes. Seven new scripts and seven captured outputs; SHA-256:
59d245efb74200cd7764d94afea4dff5ea8f27d5df547537190278aa0d831519  cone2879_odd_phase_identity.py
2eb143a35ae4ad9e6ef4b8a80657511d1b698bc2bff7d8a73815ac93a3796981  cone2879_odd_phase_identity_results.txt
c38d1d13b1f177b0ca545db4cbc59293280ccf3f4a0e74964555afa84e46f90d  cone2880_static_upper.py
acc993a5507891aba4001e68b363ad0806b8479c0bb9af4e442b9541dada7cae  cone2880_static_upper_results.txt
c79eafc8c96eb869ab4b56363ef7a02012893167daadc3ff979ebe806661f7ad  cone2881_phase_moments.py
36ddd5132b9e32e2c07ec1ec226a0011c882d1b2b145addf69b591085fd1cc23  cone2881_phase_moments_results.txt
2c24e00a0f97760823ebe961a453bc7b4f26d1f11b9ab05de868fed53ae8bc38  cone2882_odd_ladder_proof.py
0a16f9cbcf40cacc236e1c51290049cb38d1798034023c89fcdc1ba0750dea46  cone2882_odd_ladder_proof_results.txt
d3dc0387714003b70ad08924ecc996ba7e5634a8064cbbb5f562c9d2ee5a9449  cone2883_jet_bounds.py
cef988e0a6c166361189ab2d1606144794b38156c2fb0b6cbbb8cffacd094ecd  cone2883_jet_bounds_results.txt
b2d7ed191e4e912bfa06906bd52d2c517990afbd8ae6658aa89ddb23fb242369  cone2884_direct_phase_band.py
24729925c55a585e9595fa3dc7aae21e6c73526ec41a4d3c50e655a83dca587e  cone2884_direct_phase_band_results.txt
0d5b14cc99776e76a474f493ea3f3cdc81cbaa3e87a4eb08f580d40355fe7e45  cone2885_direct_marker_survey.py
401bcab23de47acfe2ae9407897b709c7a28d00a4dc7a8341786791add60b546  cone2885_direct_marker_survey_results.txt
