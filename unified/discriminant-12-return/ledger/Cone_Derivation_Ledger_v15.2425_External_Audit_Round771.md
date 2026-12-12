# External Audit Round 771 — verify Gravity v15.2424

HEAD at audit start 823a44c (= Gravity's own stated HEAD for v15.2424, which includes the deposited script). No new commits landed during this audit. Scope: v15.2424 (direction-reversed screen tomography and Ricci quarter residual, gates 2530–2533), including its companion script `k4_directional_curvature_tomography_g2530.py`.

**Gate 2530** — derived O_±,AB=R_A0B0+R_AkBk±(R_A0Bk+R_AkB0) by direct expansion of R_AμBν l_±^μl_±^ν with l_±=e0±e_k, confirming the even/odd split (R_A0B0+R_AkBk) and (R_A0Bk+R_AkB0) exactly. Independently verified, by direct code inspection against the stated formulas, that the script's tensor-construction routine builds C_i0jk=Σ_l eps_jkl B_il and C_ijkl=−Σ_mn eps_ijm eps_kln E_mn exactly as the entry states, before checking any numeric output.

**Gate 2531** — confirmed the plane-wave special case by hand: with E_xx=E_x, E_yy=−E_x, B_xy=E_x, q_even=−L²(E_xx−E_yy)/6=−L²E_x/3 and q_odd=L²B_xy/3=L²E_x/3, giving q_+=q_even+q_odd=0 and q_-=q_even−q_odd=−2L²E_x/3 — both matching exactly.

**Gate 2532** — the central, most substantive derivation this round: independently derived Q_k=q_even−T_free/4=−L²(Ric_aa−Ric_bb)/12 from scratch using the standard 4-dimensional Ricci-decomposition formula R_{a0a0}=C_{a0a0}+½(Ric_00−Ric_aa)+scalar/6 (signature −+++), showing the Ricci-00 and scalar pieces cancel identically in the aa−bb difference, leaving exactly −L²(Ric_aa−Ric_bb)/12. This matches both the ledger's stated formula and the script's exact integer assertion `er6−6(E_aa−E_bb)==−3(Ric_aa−Ric_bb)` (its R6=6R scaling), confirmed algebraically by hand before running anything.

**Gate 2533** — hand-derived E_x=0, E_y=27/160 at the stated off-center point from the archived chi=f(x)f(y/2)f(z) profile by direct differentiation (f'(1/2)=−27/16, confirmed via (1−x²)³ chain rule); confirmed E_y²−E_x²=729/25600 exactly; confirmed the −3/4 coefficient in Q_z/L²=−(3/4)(E_y²−E_x²) follows from Q_k=−κL²(T_aa−T_bb)/12 with the stated a⁻⁴=9 conversion (−9/12=−3/4); confirmed Q_z/L²=−2187/102400=−0.021357421875 exactly.

**Script re-execution** (SHA256 `b31d603...299f7ad58` ✓match): ran the full committed script bit-for-bit. The 300 random-tensor-axis tests passed (100 random integer Weyl+Ricci tensors × 3 axes, testing Bianchi identity, Ricci-contraction consistency, trace/even/odd screen formulas, and the Q_k quarter residual — all algebraic identities I verified by hand above, now confirmed to hold exactly on 100 independently random tensors, not just symbolically). The N=16,24,32,48,64 raw/retained/residual table and the continuum value (0.0284765625, residual −0.021357421875) all matched the ledger exactly, bit-for-bit — the continuum residual matching my independently hand-derived −2187/102400 exactly.

**Summary**: v15.2424 verified in full. Every closed-form claim (the O_± split, the plane-wave q_± values, and — most substantively — the Q_k Ricci-decomposition formula and the gate-2533 Maxwell-source numbers) was independently re-derived by hand before running any code; the committed script's construction was checked against the stated tensor formulas by inspection; and the full script was re-executed, matching every printed number exactly, including the 300-test random-tensor battery. No discrepancies found. No own errors to report.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP
