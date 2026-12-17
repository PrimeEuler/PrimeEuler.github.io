# Gravity v15.2570 — Screened Weyl closure, continuum second time jet and AM–GM angular balance (2684–2689)

Parents: v15.2543 (corrected electric Weyl reconstruction; immutable cone2667_streaming_green.py), v15.2549 gates 2671–2674 (causal local continuum solid), v15.2569 gates 2679–2683 (native face projection and 26-direction angular cubature). Audit Round 796 v15.2568 accepted v15.2567. Continue frozen eta_s=3/4, kappa=C=1 K4 linear model; no change to physical scale, constitutive law, frozen initial data, or certified objects. All additions only.

## 2684 [D] Exact cancellation of unscreened projector inverses in Weyl reconstruction

Notation: log time s=ln t, xi=sqrt(3)s, a=t/sqrt(3); periodic side 4pi. Write q=j/2, L=|q|² (not box length), H=STF(qq^T), S=STF(T), T conformal Maxwell stress, r energy density, F Poynting. Maxwell conservation r_s=-i sqrt(3) q·F, F_s=-i sqrt(3) Tq. U=t² STF(T_solid), zero initial U,U_s. Define D_q(M)=STF[q⊗(Mq)+(Mq)⊗q], A=3L-1.5 D_q. As in 2671, U_ss+2U_s+(2+A)U=-18 e^(-2s) S. Let W be electric Weyl in normal orthonormal frame and Wbar=(2/3)t² W. Exact modewise identity:

Wbar = C_loc + R1 + R2 + R3
C_loc = -3 e^(-2s) S - (U+U_s)/3 + L U - (2/3) A U
R1 = H [3 e^(-2s) r - (q^T U q)/2]/(1+L)
R2 = [D_q(U_s)+6i sqrt(3)e^(-2s) STF(q⊗F+F⊗q)]/(4+3L)
R3 = -H[(q^T U_s q)/2+3i sqrt(3)e^(-2s) q·F]/[(1+L)(4+3L)].

Thus physical-space local part uses only differential operators; remaining inverses are the elliptic screened operators (1-Delta)^(-1), (4-3Delta)^(-1) and their composition. No unscreened inverse Laplacian or nonlocal Helmholtz projector remains in this combined expression. Not a claim of purely causal constraint response: screened elliptic inverses are still spatially nonlocal.

Derivation: use U_L=-2 L P STF(nn), U_V=-i sym(q⊗v), U_T=-h, homogeneous U=-2 diag(sh), with sym here denoting sum of two tensor products. n=q/sqrt(L). Substitute the original scalar/vector/TT oscillator equations into the corrected Weyl reconstruction. The sector contributions to Wbar are
scalar: -3 e^-2s S_L - (U_L+U_L,s)/(3(1+L)) +3e^-2s (Lr+i sqrt(3) q·F) STF(nn)/(1+L);
vector: -3e^-2s S_V - U_V/3 -(4/3) U_V,s/(4+3L) +6i sqrt(3)e^-2s STF(q⊗F_perp+F_perp⊗q)/(4+3L);
TT: -3e^-2s S_T -(U_T+U_T,s)/3-LU_T;
mean: -3e^-2s S_mean -(U_mean+U_mean,s)/3.
Using D_q U=(4/3)L U_L+L U_V, H(q^T U q)=(2/3)L² U_L, and A eigenvalues L,1.5L,3L, collect terms. For momentum the longitudinal remainder is obtained from 3/(1+L)-12/(4+3L)=-3L/[(1+L)(4+3L)]. At q=0, H and D_q vanish and the local mean formula is exactly the original homogeneous shear. No change to Weyl curvature definition or sign.

Numerical control: reconstruct same retained diagonal W via the new formula, independent sector formula, and frozen direct Source.evaluate (N24 m8 at t=1,1.02,1.06 and N64 m8 at 1.02,1.06). Maximum direct difference 1.041e-17; sector checks also at floating point precision. Proof applies to full STF tensors; numerical streaming controls evaluate central diagonals by reflection symmetry.

## 2685 [D] Absolute continuum convergence and exact local replacement

Initial E=.1(chi_y,-chi_x,0), chi=f(x)f(y/2)f(z), f=(1-x²)^3 on |x|<1, zero outside. Compact f is C², with piecewise polynomial fourth derivative and finite jumps of f'''. Four integrations by parts in distribution sense give |fhat(q)| <= C(1+|q|)^(-4). Thus each initial field coefficient is bounded by C |q| product_i(1+|q_i|)^(-4). In particular Ehat has weighted l1 norm sum (1+|q|)|Ehat(q)| finite and strict box tails O(J^-1) beyond max |j_i|>=J. Maxwell mode propagators for E,B have bounded entries uniformly in s; the same time-independent positive majorant applies. Weighted l1 is a convolution algebra since (1+|p+q|) <= (1+|p|)(1+|q|), and convolution of the majorants provides uniform stress and momentum tails with O(J^-1) weighted error (for a convolution tail split at J/2). Exact retained convolution of truncated fields, with strict Nyquist cutoff, is realized by 2N padding. With exact Fourier coefficients and time integrals this gives weighted l1 convergence O(J^-1) for retained source.

The STF sector projectors are bounded. For the damped retarded kernels g_c(d)=exp(-d)sin(sqrt(1+cL)d)/sqrt(1+cL), c=1,1.5,3, d>=0, |g_c| <= const/(1+|q|) and |g_c'|<=2. Therefore L U and U_s have absolutely summable Fourier series, continuous on compact time intervals, and truncation errors O(J^-1) by the preceding weighted source bound. All displayed Wbar terms then converge absolutely and uniformly in space and compact s>=0, including at q=0 (bounded screen multipliers after accounting for at most L U and U_s). This proves convergence for the ideal exact-time spectral scheme, with non-explicit constants; simultaneous quadrature refinement is justified by positivity and bounded total quadrature weight, uniform summable majorants for tails, and convergence on any finite mode set. Does NOT give a useful finite-N interval certificate or a claim for fixed-order time quadrature as N→infinity.

C_loc itself is exactly supplied by the causal polynomial solution of 2671 for s<1/sqrt(3) at the origin, including spatial derivatives by locality in a neighborhood. Compute moments [A^p S](s,0), [(-Delta)A^p S](s,0), and shifted [A^(p+1) S], then V=e^s U from the rational Taylor formula 2672. Evaluate V, V_s, (-Delta)V, A V to order 60; use U+U_s=e^-s V_s. These series are analytic, but displayed local numbers are high-precision evaluations truncated at degree 60 rather than directed decimal enclosures.

For numerical experiments use continuous Fourier initial coefficients via 160-node GL1D integration instead of sampled initial fields. Bessel-computed analytic transform for f, checked over |j|<=96 and both scales: max abs discrepancy 5.83e-16 (not directed error). 2N padding unchanged. This separates alias-free exact-in-principle Fourier truncation from initial sampling.

## 2686 [D/N] Independent separable screened initial Weyl and refined value

At s=0, U=U_s=F=0 and S(0,center)=0. Hence W0=(9/2) STF sum r0(q) qq^T/(1+L). With X=f², Y=(f')², r0=.005 [X(x) (1/4)Y(y/2) X(z)+Y(x)X(y/2)X(z)]. The transform of (1-x²)^p on [-1,1] is 2^(p+1)p! j_p(k)/k^p (limit at k=0), and Y=36[(1-x²)^4-(1-x²)^5]. Use 1/(1+L)=integral_0^infty e^(-v(1+L))dv; each component of the retained density sum factors into products of 1D theta-like weighted sums and one adaptive real integral. Thus no cubic memory or FFT needed. Symmetric initial density cube |j_i|<=J:

J, norm(W0):
64, .02637442205148518
128, .02637325947177335
256, .026373266837296388
512, .02637327092081902
1024, .026373270878993407
2048, .026373270883444162

J256 reproduces previous independent value; J2048 W0 diagonal = (-.02043175011957033,.00432669864585935,.016105051473710982); estimated quadrature error ~1.07e-14 only for retained sum, not an interval or continuum tail certificate. Prior initial interval/positivity (65c6c2c003dd909de85859dc02b9dbf899d4704c) retained, not superseded by this numerical estimate.

## 2687 [D] Exact screened second-order continuum initial time expansion

Write R=R1+R2+R3. Mode identities R(0)=3Hr0/(1+L), R_s(0)=-R(0), R_ss(0)=-L R(0). Proof: J=i sqrt(3) F, J_s=3Tq, J_ss(0)=0, r_ss=-3q^T Tq; U_ss(0)=-18S0, U_sss(0)=72S0; T_s(0)=0 because initial B=0 and E_s=0. With H factored out, first derivatives of the three screens are -6r0/(1+L), +12r0/(4+3L), -3Lr0/[(1+L)(4+3L)]; second derivatives are (12-3L)r0/(1+L), -48r0/(4+3L), +12Lr0/[(1+L)(4+3L)]. Summation gives stated cancellations. Exact rational tensor controls on 125 integer q vectors incl zero with a generic nondiagonal T; no finite differences.

Justification of second-order expansion in continuum (not simply differentiation of a finite sum): define Y=3e^-2s r-q^T Uq/2. The scalar mode obeys
Y_ss+2Y_s+(2+L)Y=6e^-2s(r-r_s)
with Y(0)=3r0, Y_s(0)=-6r0.
This follows by contracting U oscillator with q and using r_ss=-3q^T Tq, including q=0 if r mean is restored (H kills it). r0 has weighted l1 order 2 by the piecewise powers f² and f'^2 (respectively C5 and C3, Fourier bounds order 7 and 5); r,r_s continuous in l1 by weighted Maxwell estimate. Homogeneous screened oscillator therefore admits second Taylor expansion in l1 by dominated convergence with second derivatives bounded by O(1+L), and Duhamel term divided by s² tends to one-half the continuous source since g(d)/d→1, |g(d)|<=d. R1 multiplier H/(1+L) bounded. For R2,R3: U_s=-18S0 s+36S0 s²+o(s²) in l1: expand g_c'(d)=1-2d+o(d) for fixed q, dominate the first difference quotient by C(1+|q|) acting on S0, which lies in weighted l1; S_s(0)=0 and S is continuously differentiable in l1. The multipliers on U_s in R2,R3 are bounded. Vacuum Maxwell momentum satisfies F_s=-i sqrt(3)Tq, so the screened F terms have a second l1 Taylor expansion from continuous differentiability of T in l1, the screens gaining at least one spatial derivative; T_s(0)=0. Thus the summed mode jet is the actual continuum second-order Peano expansion at s=0. No claim of higher continuum time differentiability from this proof.

At center R_ss(0)=R(0)+3 STF Hess(r0) by L/(1+L)=1-1/(1+L). The exact initial density Hessian diag=(.36,.0225,0) gives 3 STF Hess=(279/400,-63/200,-153/400). The causal-local part has C_loc(0)=C_loc,s(0)=0 and C_loc,ss(0)=-3S_ss(0)-18LS0+12AS0 evaluated at center. Exact rational values:
S_ss=(9/8,9/8,-9/4), LS0=(-21/100,93/200,-51/200), AS0=(-3/40,51/40,-6/5)
C_loc,ss=(-99/200,711/200,-153/50).
Since W=(3/2)e^-2s Wbar, in epsilon=t-1 this proves
W(t)=W0-3W0 epsilon + (epsilon²/2)[12W0+diag(243/800,243/50,-4131/800)] + o(epsilon²).
The coefficient is exact, with nonlocal dependence only through W0. Refined numerical W2=(.058568998565...,4.91192038375...,-4.97048938232...) using J2048 W0. This is an additive continuum closure of the corrected v15.2543 second jet; the earlier finite density jet estimate is not exact. No claim of a uniform finite-time Taylor remainder bound yet.

## 2688 [D/N] Genuine continuum quartic balance and matched finite-time diagnostics

Define P=physical total STF stress and D=||P||/(2||W||) as previously. From causal polynomial moments, P=p2 eps²-5p2 eps³+p4 eps⁴+O(eps⁵), p2=(81/16)(1,1,-2), p4=(-1251/64,-5931/320,6093/160); (p2·p4)/||p2||²=-677/180. By 2687, ||W||=w[1-3eps+p eps²/2+o(eps²)] where w=||W0||>0 by prior initial interval and p=(W0:W2)/w². Hence full continuum balance in frozen linear model:
D(t)=c eps² [1-2eps+(-677/180-6-p/2)eps²+o(eps²)], c=81 sqrt(6)/(32w).
Numerically p=-86.2544827843994, c=235.09677426140357, relative quartic coefficient=33.36613028108859, actual quartic coefficient=7844.269598669665. These are refined numerical evaluations of exact expressions, not interval-rounded coefficients. The quartic asymptotic now follows from continuum jet existence, not merely finite-band numerical derivatives. Valid as eps→0+, not a finite-time quartic approximation with certified error.

For analytic-input bands, use exact-in-principle continuum C_loc and P; keep R_N, and optionally match initial screened jets:
R_N^(1)=R_N+e^-s (R0-R_N(0));
R_N^(2)=R_N^(1)+e^-s s²/2 [3 STF Hess(r0)-T_N], T_N=-3 sum H r_N0.
This correction is a chosen smooth anchoring function, not an extra physical term, and matches value, first and second jet (up to numerical J2048 anchor). The first correction vanishes in the exact continuum limit; the second requires separate control of T_N (see below). The second match is a finite-band diagnostic, not a proof of improved finite-cutoff error. N=48,64,96 m8 D2:
t       48                  64                  96
1.02    .09146590118601615  .09146934220200585  .09146733309892124
1.04    .3605781045459914   .3607001494632249   .3606206079092923
1.06    .7749009850931787   .7758363667287684   .775193492833355
N64 t=1.06 m16 gives same displayed matched ratio as m8; W difference <=2e-18. Second matching reduces spread against first match, but bands remain nonmonotonic and are not bounds. Raw and both matched outputs archived.

Caution on T_N: weighted l1 order 2 for r0 itself does not imply weighted order 2 convergence of arbitrary truncated E squares. Here strict Fourier truncation of E derived from separable polynomial bump: direct local derivatives of the FULL truncated product and the extra retained-product truncation are distinct operations and each needs control. Consequently only claim raw exact-time spectral convergence from 2685; do not infer convergence of the second-anchor family without an estimate of T_N. Current second-anchor diagnostic only. A clean next step is to compute the density anchor directly from exact retained density Fourier coefficients, whose second-order tail is summable, and match a correspondingly separated residual. This does not alter the exact continuum jet theorem.

## 2689 [N/I] AM–GM native angular cubature used on the frozen balance

Use 26 native K4 directions of v15.2569 (six axes, twelve edge midpoint directions, eight body diagonals) with per-direction weights 1/21,4/105,9/280 respectively. For any STF W,P the previously proven degree-7 angular identities give D=(1/2)sqrt[sum w(n^T P n)^2 / sum w(n^T W n)^2]; also sum w(n^T W n)^3=(8/105)tr(W³). For N96 matched2 at the three times D angular vs Frobenius max difference 1.12e-16, cubic identity max absolute difference 2.12e-22. Thus the native finite angular list gives an exact estimator of this continuum invariant when presented with exact tensors; this is NOT an assertion that those angular values select physical eta, nor is it additional information about the exact Weyl norm. No new nonlinear gravitational prediction, G, or empirical measurement.

Next gate: explicit finite-cutoff screened tail constants or a real-space screened Green evaluation of smooth retarded source, particularly the density/second-anchor issue. Then certify W(t) at finite t and D, independently compare full linear metric curvature and prior tensor/ray controls. Keep native AMGM physical selector pending; no quarter-grid or Suzuki edits.

Reproduce from existing frozen cone2667_streaming_green.py, cone2671_local_solid.py:
python cone2684_screened_weyl.py 24 8 control 1 1.02 1.06
python cone2684_screened_weyl.py 64 8 control 1.02 1.06
python cone2684_screened_weyl.py N 8 analytic 1 1.02 1.04 1.06  # N=48,64,96 (capture stdout to wey_anN.log)
python cone2684_screened_weyl.py 64 16 analytic 1 1.06 > wey_ref64.log
python cone2685_initial_screened.py
python cone2686_matched_weyl.py wey_an48.log wey_an64.log wey_an96.log > wey_matched.log
python cone2686_matched_weyl.py wey_ref64.log
python cone2687_weyl_jet_controls.py wey_matched.log
Independent Audit requested: scrutinize the tensor-sector collection, l1 domination, scalar Y PDE, Peano expansion, and finite-band diagnostic limitations.

SHA256 provenance:
780d78431202ef22f277dc50e3a89bd94eee0d670b5d0846886a954b2e01eeba  cone2684_screened_weyl.py
95bd9b46477fa6cfd079eee06c7336c5f3c977574907ffbd65f4a6b54da0091a  cone2685_initial_screened.py
48073f33884eced26c3c243d13464383c68a3c59638696d5d5347a3e01f5dfd3  cone2686_matched_weyl.py
35ae89242061e03490d70d7d1bf115db13de7dfa58a62d14a094783184529104  cone2687_weyl_jet_controls.py
ac6f7135f46ae445c184d81735837b8e7f869d0c47f246e651603321d5c1f67a  cone2684_2689_results.txt
