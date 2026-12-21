# Gravity v15.2701 — Conformal optical moment, magnetic shear, refined unity and comparable-arm clocks (G2784–2793)

Parent / live starting HEAD 0db0ab84e6e4bfe0a67f86cda6d2a75e5dccb9d1 (Gravity v15.2700). Round806/v15.2698 remains the last audit at entry (G2764–2773 accepted); no newer audit/sandbox return observed. All prior objects unchanged. Frozen linear prescribed-source K4 conventions G2774–2783; conditional continuum bounds only. No dimensional calibration, nonlinear detector/finite amplitude, new gravity law, or independent audit promotion.

**New result:** within the frozen linear continuum, equal-order optical affine and mirror proper arms (at conformal length H=1.5e-5) certify opposite signs of the measured S=A:B at t0=1.06 and 1.085, for Fermi-fixed and initially Fermi-rest free mirrors. This replaces the previous extreme arm hierarchy (G2777/G2783) with comparable normalized arm lengths, but not a common-endpoint engineering detector. Also refine the unique transverse **pointwise** D=1 crossing to (1.065575,1.0789), using G2763 uniqueness unchanged. The finite estimators themselves give opposite signs at the closer measurement endpoints t0=1.064,1.08 with H=1.5e-6 and matched-scale clocks. Do not confuse this measured bracket with the narrower pointwise one, or claim a unique zero of the finite estimator.

## G2784 — Exact conformal beta kernel; reciprocal protocol (D/N)

For a background coasting ray of sign tau=+1 (future) or -1 (past) from the central event, take u=|s-s0|, 0<=u<=H, x=n sqrt(3) u for the SAME spatial half-line, t=t0 exp(tau u). Affine magnitude lambda=t0*tau*(exp(2 tau u)-1)/2, d lambda/du=t²/t0 >0, tangent normal frequency magnitude t0/t. Background scalar Jacobi j0=t u and Green G(lambda,v)=t(lambda)t(v)/t0*(u(lambda)-u(v)), with K0=t0²/t⁴. G2777 first-order tracefree Jacobi source then yields

 -delta J_TF/(t_end t0² H³/6)
 = integral_0^H [6u(H-u)/H³] exp(2 tau u) [2 STF2 W_screen + tau mixed_screen] du.

The exact beta density has mass one, E[u]=H/2, E[u²]=3H²/10. Normalization uses the background vertex/event and end factors; no finite amplitude identification. Define Wtilde=e^(2(s-s0))W and similarly Mtilde. Average future and past same-half-line beams: mixed contribution is a temporal difference of the rescaled M at identical spatial point, cancelling exactly for time-independent Mtilde. This is not the two-outward-ray cancellation disproved in G2773. Past-directed map is a mathematical retrodictive/reciprocal measurement construct, not sending signals backward in time. 12 direct first-order affine Jacobi solves on both time orientations at H=.003,.03,.08 manufactured forces: max bg error 2.78e-17, normalized estimator error 4.32e-12. Exact symbolic beta moment/mixed controls pass.

## G2785 — Actual center directed rates on symmetric slabs (D/N)

Using J64 directed reference derivative G2724/G2757 with local Q and Q_s G2740 and G2759 dynamic derivative shell256 + G2741 reference derivative tail, evaluate ||W_s|| and ||B_s|| on [t0-.002,t0+.002], B=W-P/2, P_s=2sQ+s²Q_s. Upward rational constants (W_s, B_s):
1.06 (.722060,.522573); 1.064 (.753368,.544010); 1.08 (.883649,.635338); 1.085 (.926326,.666519).
All subsequent optics H<=.001 and comparable clocks here lie inside these slabs (G2781 Fermi map + t=t0 exp(u)); written clock rate bounds are used only on those slabs. Inherited point norm rows G2772; t=1.08 additionally from G2760 J96 outward norm row (.01650919458,.02394619007,.04827948919,.04827948920).

## G2786 — Reciprocal dynamic tail obstruction (D/N/negative)

From unscaled Sigma coefficient estimates of G2776: ||Mtilde_q||<=A(k)c_q, A=42+1.8k, ||d_s Mtilde_q||<=D(k)c_q, D=396+116k+4k². The latter follows from sqrt(3)<2 times scalar 42+9k, vector 156+36k, tensor 12.6k+1.8k² bounds for k||Sigma_s||; t0>=1. The odd spatial phase at x=sqrt(3)u n gives sin phase <=min(1,2ku). Half temporal difference mean per pair bounded by f(k)=min(A,D H/2,A k H, (3/5)D k H²). Screen norm <=2 times mixed block norm. Sum positive inside pair shells using G2737 directed arithmetic; outside input cube J128 at least one of six coordinate integers has maximal abs j>J, k_out<=sqrt(3)j<2j, so assign f(2j) to the maximizing coordinate then overcount all six. Separate sums through K4096 and dyadic bands with tail_p mass at lower boundary, f at upper boundary; last tail beyond 2^24 uses A(2j). All outer sums exact rationals. At H=1e-6 mixed screen bound .001049281, H=1e-5 .009909913 (dominated by outer tails). This is NOT a useful improvement over G2777 for certifying the hinge; static cancellation holds but time-dependent high-band control remains too loose. No claim of signal absence. In G2787 onward use the future-outward protocol rather than this reciprocal estimate.

## G2787 — Magnetic-only screen, positive beta moments (D/N)

For R0ikl=eps_jkl M_ij, the symmetric screen mixed block C_ab=R_a0bn+R_anb0 has TF part depending only on sym(M); scalar/antisymmetric Ricci-momentum contribution cancels exactly. In cyclic axes i,j,k the squared Frobenius norm of STF2 C equals 2[(M_jk+M_kj)^2+(M_jj-M_kk)^2] <=4||sym M||². Symbolic controls on three generic screens pass. From G2774 Sigma scalar curl antisymmetric (zero symmetric part), vector M=(3/2)t^-2 q tensor (q cross Bv); sym outer norm is k²|Bv|/sqrt(2), since factors orthogonal. G2776 k²|Bv|<=7.8 c and k||h_s||<=1.8 k c give the conformally rescaled magnetic coefficient bound (8.3+1.56 k)c, using 8.3²>=9*7.8²/8 and 1.56²>=3*1.8²/4. No assertion magnetic Weyl itself vanishes.

Thus substitute 8.3,1.56 for G2776's 42,1.8 in positive even-pair odd-phase bound. Use Jensen in r (the underlying min(1,r |q_i|) envelope concave, and evaluate rational upper at mean r), r_mean<=.867H. For W, G2771 cap concave in r², E[r²]<=.9H², use R_eff=H. With w_s from G2785 and w_max center norm, the conformal W drift <=[38.371645 H²+cap(H)+(w_s+2 w_max)H/2]/(1-2H) (e^(2H)<=1/(1-2H)). Per-screen error <=2(drift+magnetic). Diagonal target tomography has T*T=6 I in Frobenius metric (G2765), use diagonal projection even if estimated screen not diagonal, then least-squares reconstruction sqrt(sum e_i²/6), <=.708*max e_i. This is a true estimator on potentially inconsistent finite screen measurements, not assuming their diagonal differences sum to zero.

Clock rates and weighted spatial caps G2783 with G2785 time slabs. G2787 old triangle error formula for S, free L=.0003, H=3e-6 early S>5.0670163e-5 and late S<-3.504438e-6; H=5e-6 inconclusive late. At shorter clock L=.00004 and H=3e-7 opposite signs at 1.064,1.08. All H are conformal log-time lengths, not the affine endpoint lambda; exact relation G2784.

## G2788–2789, G2791 — Pointwise unity refinement (D/N; excludes new uniqueness claim)

G2759 positive source/Green cap permits any segment count n (exact rational integrals on subsegments, min valid independently on each); increase n from 8 to 16,32,64, shell from 256 to384/512. No alteration to physical source, J96 directed local+reference anchor, or previous transversality certificate. G2788 uses widened exact prior anchor rows G2760/G2762. At t=1.0791, shell256 n32 D lower 1.0008303976; at 1.079 shell384 n32 lower 1.0007566596. At 1.066 and 1.0775 remaining pointwise intervals contain one. G2789 fresh J96 reference anchors shell512 n32: t=1.06555 D upper .999071763031, t=1.0656 upper 1.000571581583 (inconclusive); t=1.0789 lower .999991774780 (inconclusive). Therefore intermediate interval (1.06555,1.079). G2791 shell512 n64 fresh directed evaluation:
 t=1.065575: D in [.8199596756298181,.9997722509369379]
 t=1.0789: D in [1.0000594981048345,1.4210246196893708].
Both strict, so inherited unique transverse root G2763 lies in (1.065575,1.0789). Width .013325 vs previous .0137, modest improvement (2.74%); no assertion of resolving a sharp physical transition. D=||P||/(2||W||) (not D²).

## G2790 — Exact axial phase selects one coordinate (D/N)

For an axial x=n_i sqrt(3) u, sin(q·x) uses only q_i; in each bound D=sum a_p d_p, Dw=sum w_p a_p d_p use only d_p=min(1,r|p_i|). Other positive moment factors unchanged. Thus three separate magnetic caps and exact rational sqrt(sum e_i²/6) diagonal least squares. Sum three axial caps equals old G2787 common cap (exact controls). At free L=.0003, H=7e-6: early lower 5.3508382e-5, late upper -7.328147e-6; H=9e-6 inconclusive under old triangle bound. Closer measurement endpoints 1.064,1.08 pass at H=1e-6,L=.00004, fail at H=1.5e-6 with prior triangle.

## G2792 — Shared-error scalar enclosure (D/N)

Rather than independent A,B triangle, exact S_hat=2 W_hat:B_hat-||B_hat||². With errors dW,dB, P=2(W-B),
 S_hat-S =2 dW:B+P:dB+2 dW:dB-||dB||².
Set err=2 eW Bmax+Pmax eB+2 eW eB. Lower subtract err+eB², upper add err (the square is nonpositive). Direct Bmax at t=1.06,1.085 from G2781 widened B anchor boxes and W-tail eWref, respectively .031452003037 and .037255911035. Else use Wmax+Pmax/2. At L=.0003 (free), H=.000012 passes early >4.7470518e-5, late <-6.189563e-6. H=.000014 inconclusive late (upper +1.614642e-6). This improves both measured sign margins using correlation, not shrinking the actual W or B error. H=.000012 has affine length >t0 H, >120x G2777's 1e-7.

## G2793 — Comparable normalized arm lengths (D/N)

Set L=t0 H for both Fermi protocols; affine optical lambda=t0(exp(2H)-1)/2, ratio lambda/L in [1,1/(1-2H)]. This deliberately matches normalized lengths, not clock/optical worldline endpoints. With G2792 correlated bounds, G2790 axis optics and actual G2785 clock time rates, obtain:

|H|Clock protocol|S_hat(1.06) lower|S_hat(1.085) upper|Both signs|
|---:|---|---:|---:|---|
|.000012|fixed|5.0543658e-5|-1.230334e-5|yes|
|.000012|free|5.0648349e-5|-1.2530723e-5|yes|
|.000014|fixed|4.3953892e-5|-4.443349e-6|yes|
|.000014|free|4.4076694e-5|-4.709442e-6|yes|
|.000015|fixed|4.065881e-5|-5.13093e-7|yes|
|.000015|free|4.0790737e-5|-7.98627e-7|yes|
|.000016|fixed|3.7363593e-5|+3.417338e-6|inconclusive|
|.000016|free|3.7504693e-5|+3.112305e-6|inconclusive|

Largest sampled passing H=.000015; normalized L=.0000159 and .000016275 at the two centers. Affine span >159x old optical length at early center and >162x at late center. Prefer H=.000014 for more robust margin. For closer measurement endpoints t0=1.064,1.08 and H=.0000015, matched clock L=t0 H, fixed early >6.920655e-6 late <-5.85116e-7; free early >6.935377e-6 late <-6.09499e-7. H=.000002 inconclusive there. The finite first-order detector gives opposite endpoint signs; if continuously varied in these parameters, continuity gives at least one measured sign crossing between these endpoints (not uniqueness or equality to exact pointwise root). Unresolved earlier held-comoving clock sign G2779 remains unresolved; Fermi protocols different. No SI accuracy/detection sensitivity claimed.

## Audit / next gate

Independent replay requested: verify affine normalization in both time orientations; exact mixed screen projection and magnetic coefficient estimates; axial moment/Jensen bounds and diagonal least-squares estimator; G2792 shared-error scalar upper/lower (negative quadratic only omitted in upper); new pointwise root bounds n64 shell512 and comparable-arm sign tests. Negative reciprocal tail and larger H cases recorded. Next: leverage sign-specific measured scalar/axis information to improve margins (or develop more accurate continuum dynamic reference near crossing), investigate same-endpoint optical/clock design and finite amplitude regularity separately. No coupling, G, gauge symmetry, or physical units inferred. Keep all older objects frozen.

## Reproduction

Run the ten scripts G2784–G2793 in order with earlier research-notes dependencies and frozen reference payloads. All ten completed normally; G2784 manufactured check also ran to completion. G2785, G2788/89/91 use inherited directed reference/cap algorithms; G2787/90/92/93 primarily rational enclosures. Exact artifact hashes below.

```
57855bf0b0c3966f76e519ec82eb4fbc1071a78118b9aa28b360867392a97d39  cone2784_reciprocal_optics.py
cfb00bfd02c0b97c0524bb56c144762b2e20c78f4f9104b8e06f88162cb731b9  cone2785_center_rates.py
9ce734249cb658636c1b15cf01948b6e73735587bcf4e5b147a8fab1a1697212  cone2786_mixed_reciprocal.py
d5bcea655c9d028c96cad8ae44aea094b8b0431d6188ba7d23ffd6ccd6a83964  cone2787_weighted_magnetic.py
a6d9a07f16cb916707ced3c6bb6e2111587a63ebca41d2c4b2740a0ff780f669  cone2788_root_piecewise.py
86c84525b10be79a45b386f092e651b8b7fb203557ab2f3f15dd2b53c9edf7cd  cone2789_root_refinement.py
1ec7a867f3b9d8e0da87fe80ba25ee2b434592cede923d1fd5fcf3fa7ed2df18  cone2790_axial_optics.py
cd150e9641dccb9c160fa8378993431955955bba4aa23b5f5c8943b28c9dcfe7  cone2791_final_root_bracket.py
b582b7597c85a1ed5f93ba041cee89f678546bfd8fb7c047eacbaf4e2e38878b  cone2792_correlated_scalar.py
e79d325bee1ad8c0ba017f870dce14a5ea6bd944767c0693cb4634f6be6245bb  cone2793_comparable_arms.py
ec61de84d1851b9a3ddd2c3680f60ea4b2b5bb5baf735d6f2dba03a71d8dc26d  cone2784_reciprocal_optics_results.txt
f6d4cfeb83621b01afd3229496efa5ef08fd8bf57d58a67f95e0deda3046c8af  cone2785_center_rates_results.txt
de7b4e0dcd766bff2ffe48d9d0f42dd3e1bd041267af986f30e77191f2e2adb4  cone2786_mixed_reciprocal_results.txt
553a870d3af1b48b8875e3895f15045494f3e3123c2137adeb057893761ed9a3  cone2787_weighted_magnetic_results.txt
cd48cfa627e09bcd60b0dc7128e2cbe20f74c79bfc949f93f113b849e49288eb  cone2788_root_piecewise_results.txt
f5a6ba32b600cee6b410bc50d4d9cd284f79b013f852c9093d44ce045e998466  cone2789_root_refinement_results.txt
291c9fc04ef1924c7f680d8389c0b9050be605da0e5aa70a142e6c319269b558  cone2790_axial_optics_results.txt
114bab5d378646182fbfe85e9ef779394e8d5da0d22e70e2ebe795ee00c2ad95  cone2791_final_root_bracket_results.txt
445480c44fa332b1ca99ce14a98898dc4478cba08cbb63d4c18769e544cbf447  cone2792_correlated_scalar_results.txt
1e1ab74e733ba04702f74b7a7605d6062247926efd18f188aca85b34c16595e5  cone2793_comparable_arms_results.txt
```
