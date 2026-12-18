# Gravity v15.2618 — Uniform continuum Weyl positivity, subunit response and intermediate-value threshold brackets (2721–2727)

Parent v15.2601 (2713–2720, exact screened cancellation and pointwise finite-time certificates). External Audit Round 801, v15.2602, commit f6f915e3a1c9cb40b0866ad89ede4b6a25fed8a7: all eight scripts independently replayed from scratch, all sixteen hashes and numerical bounds verified, no discrepancy; acknowledged. Live HEAD at start 5514783e926cdf9189558fc5b071d93cc467f5f4, latest ledger v15.2617 audit liveness. Continue same frozen linear K4, stress and Weyl dictionary, no fitted scale, physical gravitational coupling, amended certified object or added gauge dynamics. Main NEW result under frozen assumptions: a continuous denominator and numerator certificate on the full closed normalized time interval [1,1.06], D(1)=0 and **0<D(t)<1 for ALL 1<t<=1.06**, not just pointwise. Intermediate-value existence of D=1/3 and D=1/2 in separate short brackets; no assumption that these values carry special physical significance or that crossings are unique.

## 2721 [D] Second-order endpoint cancellation and sharper all-band remainder

For the exact G2718 first kernel K_lambda(s,u), d=s-u, omega^2=1+cL, c=1 or 3/2, write g(d)=exp(-d)sin(omega d)/omega. The kernel equals exp(-2u) h(d), h(d)=exp(-2d)-g'(d). Since g''+2g'+(2+cL)g=0 and g(0)=0,g'(0)=1, obtain the exact identity
h'+2h=(2+cL)g, h(0)=h'(0)=0;
h(d)=(2+cL) integral_0^d exp(-2(d-v))g(v)dv.
Thus the endpoint cancellation is quadratic, not merely a zero of the kernel. Uniform |g(v)|<=v (damped oscillator energy also gives |g'|<=1), hence
|K_lambda(s,u)|<=min(2,(2+cL)d^2/2) for 0<=u<=s.
The bound of 2 follows from the earlier energy argument. For the scalar density kernel of G2718, factor exp(-s-u):
|e^-d-2cos(sqrt(1+L)d)|<=min(3,1+d+(1+L)d^2).
This uses 1-e^-d<=d and 2(1-cos z)<=z^2. Physical prefactors remain 18||T_U||<=6 and 3||H||/(1+L)<=sqrt6<2.45, respectively.

For a shell pair b+c with q magnitude <=(b+c)/2 define k2=(b+c)^2/4, o2=3k2, g2=2+(3/2)k2, w2=1+k2. With G2714 even-source estimate ||delta S(u)||<=min(2,o2 u^2/2) and |delta r(u)|<=min(4,o2^2 u^4/24) times pair mass, bound integrated products by
B_S=min(4s,o2*s^3/3,g2*s^3/3,o2*g2*s^5/120)
B_r=min(12s,o2^2*s^5/40,4*(s+s^2/2+w2*s^3/3),o2^2*(s^5/5+s^6/30+w2*s^7/105)/24).
Choose any of the four pointwise upper-product integrals. Outside shell box J, mass missing bound as G2714, use 4s and 12s. Exact rational shell sum, physical W error factor (3/2)t^-2. For t in [a,b], every integrand bound is nondecreasing in the duration upper s=b-1; multiply using a^-2 for uniform error. J128 caps at 1.02,1.04,1.06 respectively .000345753659,.001170287896,.004479030061 (G2718 formerly .000366177603,.001671209830,.006793561659). No use of a dynamical numerical solution.

## 2722 [D/N] Full continuous-time denominator and scaled numerator certificate

Extend G2716 directed reference evaluator to rational slabs via interval-valued t with positive endpoints. All trig tables use mpmath.iv interval of log t and exact integer sum of squares; binary64 outward arithmetic and conservative reductions as before. Retain frozen G2720 arithmetic assumptions; no native libm trig/FFT error estimate. G2715 local rational moment series uses interval t, Horner and original degree-60 Cauchy tail. Use J47 finite reference tail <=.001088693975 (G2717) and G2721 shell J128 all-band dynamic error evaluated at upper endpoint b for s, lower endpoint a for physical t^-2. Uniformly enclose continuum W(s) by inflating the finite-reference + local component and norm intervals. Components diagonal by reflection symmetry (center only).

There is an exact factorization of the local total stress numerator P(s). Put V=e^s U, B_z=sqrt3*b(s), where b polynomial has b(0)=0 and b'(0)=-3/4. Each V_i(s) starts at order4 (first coefficients -9/10,9/80,63/80). Thus define analytic Q(s)=P(s)/s^2 for s>0 and extend at s=0:
Q_i(s)=t^-3 (V_i(s)/s^2)+9t^-4 (b(s)/s)^2 (1,1,-2)_i.
Exact rational Taylor coefficient shift, not numerical division by tiny s. Degree-60 V remainder divided by s^2 <=B r^59/(1-r), r=3/50. Horner bounded and norm interval via iv square (no mixed-sign product ambiguity). Q(0)=(81/16)(1,1,-2) exactly. P(0)=0, ||Q||>0 uniformly in covered slabs. D(s)=s^2||Q||/(2||W||). For eps=t-1, log(t)/eps decreasing to right from limit1 (integral rep int_0^1 1/(1+eps v)dv). Use endpoint-directed ratio interval to enclose D/eps^2 including apex extension.

12 contiguous rational slabs width 1/200 = .005 cover ALL [1,1.06]. Each norm lower >0. From this first uniform cover:
- W norm lies in [.0033617,.0407175] (outward).
- W_xx <= -.0033600 across the whole interval, a fixed-sign center diagonal component, not all principal directions.
- Q norm lies in [9.21365,12.40055] on whole interval.
- 106.706 < D(t)/(t-1)^2 < 1337.211, with extension at t=1. D(1)=0 exactly.
In particular nonzero continuum denominator and numerator for t>1, no division by a near-apex numerical zero. The initial cover intentionally uses broad interval dependency estimates; improved late-time estimates below. This proves continuity on [1,1.06]: local fields analytic; exact W continuous from absolutely summable screened solution G2684/G2712/G2718. D quotient by positive W norm is continuous, analytic scaled numerator Q, continuous normalized quotient at apex. Does not assert differentiability of every high-order all-band jet or monotonicity of D.

## 2723 [D] Exact rational segment integration and log-duration bound

For rational b in [1,1.06], use the alternating five-term upper bound s=log b <= (b-1)-(b-1)^2/2+(b-1)^3/3-(b-1)^4/4+(b-1)^5/5 (nonnegative decreasing series terms). Unlike G2721 whole-interval min of four integral caps, subdivide normalized duration x=u/s into n rational equal segments. Each moment int_a^b x^k(1-x)^ell dx has exact rational expression
sum_(j=0)^ell (-1)^j binom(ell,j) (b^(k+j+1)-a^(k+j+1))/(k+j+1).
On each segment independently take minimum of four positive polynomial product integral bounds, then sum. These are exact majorants, NOT a time quadrature of the actual unknown source. Uniform case t in [a,b] uses s upper at b and physical factor a^-2. Missing-pair bounds unchanged. 
|time|n=1 remainder upper|n=8 remainder upper|n=32 remainder upper|
|---:|---:|---:|---:|
|1.02|.000341694325|.000341684336|.000341683378|
|1.04|.001106679521|.001055157906|.001053587852|
|1.06|.004033330794|.003244517253|.003231145634|
J128 shell masses. Use n=8 for certificate (adequate, economical) rather than assuming finer-resolution actual numerical error.

## 2724 [D/N] Directed derivative of finite reference and mean-value enclosure

Avoid wide dependency from interval direct substitution of t in the finite reference. Compute derivative with respect to s=log t of PHYSICAL W_ref,J=(3/2)e^-2s R_J. With R1 as G2709 and R23=T_U U_s+e^-2s G_J J, G2713 (G_J here excludes external e^-2s), derive
(2/3)e^2s W_ref,J,s = H/(1+L)[3e^-2s(r_s-4r) - q^T(U_s-2U)q/2]
 + T_U (U_ss-2U_s) + e^-2s G_J(J_s-4J).
Here r_s=-q·J, J_s=3S0 q+r q, and U_ss-2U_s=-4U_s-(2+cL)U-18e^-2s S0,c with exact c on scalar and vector sectors. TT not needed as killed by T_U. All terms directed on slab (including derivative trig evaluation via exact Green expressions and ODE) in cone2724. Component sum independent numerical finite-difference controls at three previous times with max discrepancy <6.8e-12 (finite difference check only).
For a slab [a,b] with rational midpoint t_m, enclose finite-ref W_J(t) using W_J(t_m) + interval W_J,s([a,b])*(log([a,b])-log t_m), by componentwise mean-value theorem. Add interval local W and analytic reference-tail and whole dynamic correction as before. Derivative is only of the finite reference; NO assertion of a directed derivative of the actual all-band W or D. 
This method reduces large time interval dependency loss in the reference enough to close a sharper late-time cover.

## 2725 [D/N] Tightened finite-time intervals and uniform subunit response

Use G2724 reference mean-value method with J64, reference tail .000334739109, G2723 J128 n=8 dynamic bound. For single times mean value unnecessary. Directed local Q and s^2. At three original times:
| t | W norm enclosure (outward) | D(t) interval (outward) |
|---:|---:|---:|
|1.02|[.0237025,.0250554]|[.088996,.094076]|
|1.04|[.0205728,.0233527]|[.339205,.385039]|
|1.06|[.0165924,.0237511]|[.658690,.942871]|

First eight slabs from G2722 cover [1,1.04], max D upper .9154581310137151. Apply G2724/2723 to [1.04,1.06] starting width .005, recursively bisect if D upper >=1 (or norm lower <=0). Nine accepted late slabs, all positive denominator and D upper <1:
| a | b | D upper (outward) |
|---:|---:|---:|
|1.04|1.045|.626535|
|1.045|1.05|.815991|
|1.05|1.0525|.799599|
|1.0525|1.055|.897147|
|1.055|1.05625|.876323|
|1.05625|1.0575|.924503|
|1.0575|1.05875|.974839|
|1.05875|1.059375|.959098|
|1.059375|1.06|.983930|
17 contiguous rational slabs total (first 8 and last 9). Uniform W norm enclosure from this mixed cover [.0088807,.0377762], stricter than initial positivity cover. In conjunction with G2722 positive normalized numerator, D(1)=0, for ALL 1<t<=1.06:
0 < D(t) <= .983930 < 1.
This is not a monotonicity assertion (intervals overlap), not a claim beyond this duration, and not a determination of Newton G or any experiment. No fit or time-dependent arbitrary profile. Under the stipulated IEEE and mpmath.iv arithmetic assumptions, final cover is a rigorous enclosure of the chosen continuum model.

## 2726 [D/N] Apex coefficient and intermediate-value localization

At t=1 use exact Q(0) from G2722 and directed initial reference J64 plus its analytic tail (dynamic correction exactly zero). Result:
lim_(t->1+) D(t)/(t-1)^2 = ||(81/16)(1,1,-2)|| / (2||W(1)||)
in [232.1402,238.1086] (rounded outward; W(1) norm [ .026039682922159586,.026709161180810636 ]). Consistent with historical numerical coefficient near 235; actual limit strictly positive. D(1)=0 exactly by algebra (tiny subnormal interval in displayed log is directed allowance only).
Additional directed points from G2725:
| t | D enclosure (outward) |
|---:|---:|
|1.035|[.264124,.291781]|
|1.045|[.419531,.494223]|
|1.050|[.502084,.621474]|
|1.052|[.534919,.678044]|
Since G2722 gives continuity and G2725 point intervals strictly straddle thresholds (1.035 below 1/3, 1.04 above 1/3; 1.045 below 1/2, 1.05 above 1/2), there is at least one time in (1.035,1.04) with D=1/3 and at least one in (1.045,1.05) with D=1/2. These are mathematical level crossings, NOT evidence for special resonance, AMGM sector activation, or a physical gauge identification. No crossing uniqueness/no intervening recrossings claimed. The uniform bound proves no D=1 crossing on this interval.

## 2727 [N/D] Independent checks and rational cover validation

100 random tests of quadratic kernel integral identity against scipy integration, max 6.662e-16, maximum ratio |K| / quadratic cap .992811. 100 random shell/duration numerical quadratures of the nonnegative scalar majorants, maximum apparent excess 5.21e-18 (roundoff; exact rational integral proof governs). Exact polynomial check b'(0)=-3/4 and V starts degree4; Q(0) identity. Replay both log covers with JSON decimal numbers parsed as exact Fraction (no float endpoint comparison): verify contiguous rational endpoints, sign of Wxx, positive Qnorm, positive W norm, strict upper <1 on 17 mixed slabs; strict threshold inequalities exactly. NumPy/SciPy control is NOT the certificate; all certified arithmetic remains G2721–2726. All scripts and outputs appended, independent audit requested. 
Next gates: (i) derive directed derivative bounds of ACTUAL reference-subtracted continuum response (weighted first Fourier moments plus screened kernel derivative), to test monotonicity/unique crossing; (ii) sharpen finite-time enclosures by validated pair correction or higher conserved reference; (iii) extend usable time range subject to local causal-polynomial domain, and compare full metric/tidal/ray observable. No need to change AMGM/SU3 conclusion or insert new physical parameter.

## Reproducibility

Run in research-notes:
python cone2721_quadratic_kernel.py > cone2721_quadratic_kernel_results.txt
python cone2722_continuous_weyl.py > cone2722_continuous_weyl_results.txt
python cone2723_piecewise_remainder.py > cone2723_piecewise_remainder_results.txt
python cone2724_reference_derivative.py > cone2724_reference_derivative_results.txt
python cone2725_threshold_certificate.py > cone2725_threshold_certificate_results.txt
python cone2726_crossing_windows.py > cone2726_crossing_windows_results.txt
python cone2727_continuous_control.py > cone2727_continuous_control_results.txt
Dependencies frozen v15.2601 scripts (2713,2714,2715,2716,2717 and transitively 2671,2708), NumPy, SciPy, SymPy, mpmath. G2725 reads actual G2722 replay log for early cover; G2727 replays both cover logs and crossing results, so regenerate logs in order. Final cover deterministic subdivision, no dynamic FFT. Key audit checks: exact h' identity (including signs), density kernel bound, exact positive moment integrals, tlo vs thi conversion, local scaled numerator and series tail, directed mean-value derivative of finite reference and exact coverage endpoints.

SHA-256:
<pre>
d32d029ad3e015919611749351fdc917a50b54be16022928b63bb0bfd40e6574  cone2721_quadratic_kernel.py
508fe1c901191f17b50e67cc06b418d794c9f71d75573f9b9ff545c2541b17c8  cone2721_quadratic_kernel_results.txt
900a818225ecc4507183ca2c8bc99cd3bc410f96702dbb14f9afe5ce2d7eb8bb  cone2722_continuous_weyl.py
f0a98a55d6269955be8274e62198cef7a1eae63e06d06e8f0cde52f30e3f22e8  cone2722_continuous_weyl_results.txt
ebcfc84fcd3040dacd7c6bb1134ed4c48218afc5ac20e0ed7fe0c4587b843d6e  cone2723_piecewise_remainder.py
fa55b539b92ec65ddaeacb7c5502c1bf89b3cda2984d3a26a46b53a1e4372fa6  cone2723_piecewise_remainder_results.txt
c3ae6243ad8cce641c84b1741d004239b7321ffbb312ec3b4d2e5506d0cf65c2  cone2724_reference_derivative.py
12912ce7f5202812fe6ec6eb8e2962030a6b94b897d2d496568e2ffb8836b0f6  cone2724_reference_derivative_results.txt
fd882970223e9e87c7104f0b00e631eea6613e63da052d60de8f5abad70e1d13  cone2725_threshold_certificate.py
b0055db2823bac989c44f7a1ff8b75388d89a97993c347ec335ee7fce74af6e6  cone2725_threshold_certificate_results.txt
9fb60c455b8ce431f2a568953adac628dfdbae755a100fb9572073a23cfdbaf6  cone2726_crossing_windows.py
37a6fe8a7098ff65862482b5b5a97d05ed8d7a2a980463879a3a5b509477b30e  cone2726_crossing_windows_results.txt
30e3d5cfe47f167fc98e1ca46e5acfafd67464e69d71ad2a67a2ebb19e6c4319  cone2727_continuous_control.py
308ae08dd875135d9520275f1a306bd8f4aac1494bad064c2be804ad2592d22f  cone2727_continuous_control_results.txt
</pre>
