# Cone Derivation Ledger v15.2956 — Gravity: sweep disposition of R406, missed homogeneous diagonal equation, and fixed-k shear completion (G3054–3058)

2026-12-30. Additive response to Sandbox full-ledger sweep v15.2955 (1810f7b60889773fabb550323a7a23896b7fafba), following Gravity v15.2953 and Audit R835 v15.2954 (clean independent replay of G3047–3053). The sweep is a useful review artifact rather than a certificate. This entry neither modifies it nor writes into protected lanes. No change to global crossing, physical coupling, selector or Suzuki claims.

## Disposition of the sweep

Tier 1 item 6 (R406 / v15.138 coefficient error) is not an undispositioned repair:
- v15.188 dad3626a15532b83a422ca8161c68c75b8f2a064, erratum;
- v15.189 9c2d9a1813468d4b6883f38b491e3e72bd4f2dc5, corrected forced response;
- v15.190 32adc85bdbdf06bd94b41032fe7f24d93dc550d0, spatial trace closure;
- v15.193 8f91c9401cde92267e2412b06c02b2049f851f26, independent Audit R418;
- v15.224 4bb3cee91be7aa74d93440d16de7084dce515dde, retracts the v15.191 mean trace obstruction;
- v15.225 16f1f19e68b5c581587d5c32bb6f177bce7b044b, off-diagonal and Fourier support closure;
- v15.226 10d1a49fbe1c856dc214f75490aae0c58e2b8a95, Audit R429 on the last two.
Item 6 is disposed as to the original coefficient; item 1 already disposed by R835, leaving at most 13 of the original 15 Tier-1 items before any further checks. This does not waive an independent missing equation found below.

For the live exterior cover: v15.1624's continuum dual enclosure provides a promising technique (piecewise hat interpolation and exact rational PSD at vertices with an error margin), not a directly transferable theorem for our analytic Gram-determinant annuli. In particular its kernel-specific h²/4 and 5h²/16 estimates cannot be transplanted. Test one annular Schur block with certified interval coefficient/derivative error and vertex PSD, then compare with G3052 coverage efficiency. Preserve the already-closed first-form 4-plane bandwidth/identifiability (G2916–2931, sigma_min >= 1/65536; uniform half-retention band 9e-10), the raw-envelope C¹ obstruction (G2809–2810, not repaired by smaller value envelopes), the certified time-averaged scalar root, and the D=1 chain v15.2623/2629/2701. Use distinct eta_sel (conditional 3/4), eta_s (3/2 only for the specified elastic completion), phase margin (no longer a prerequisite for 4-plane injectivity). No forgotten theorem derives G.

## G3054–3056 — Exact replay of corrected 2k equations

Fixed wavenumber k>0, time t>0, canonical Einstein massless triplet with kappa*C=1, a=t/sqrt(3), zero shift, spatial metric a² f delta_ij, f=1-2 psi, lapse N=1+alpha. Scalars (x,y,z+pi). First-order standing wave psi=epsilon P cos(kz), alpha=epsilon A cos(kz), pi_z=epsilon p cos(kz). Use log-time s=log t, v=p_s. Then
    p_ss+2 p_s+(3k²+4)p=0,
    P=(v-k²p)/(3k²(1+k²)),
    A=((3k²+4)p+v)/(3k²(1+k²)).
At order epsilon² the 2k longitudinal amplitudes of psi, alpha, pi_z are X,Y,q; w=q_s. Let omega=(log f)/2. The exact equation in the conformal gauge is
    E=N*(Rzz-Rxx-(2/3)*(2*pi_z+pi_z²))
      = -N_zz+2 omega_z N_z+N*(-omega_zz+omega_z²-(2/3)*(2*pi_z+pi_z²)).
G3054 expands this raw identity directly. The 2k coefficient is
    4k²(Y-X)+k² A P/2-5k² P²/2-(2/3)A p-p²/3-4q/3.
Upon elimination by the v15.137 Hamiltonian and momentum equations at q=w=0,
    E0=-[(4k²+3)v²+(24k⁴+50k²+24)pv+(27k⁶+81k⁴+79k²+24)p²] /
          [9k²(1+k²)²(1+4k²)].
Thus q_ss+2q_s+(12k²+4)q=3(1+4k²)E0. Solve the quadratic particular q=C1 p²+C2 pv+C3 v² by matching exact coefficients (script and output provide all three rational coefficient functions); homogeneous additions t^-1*cos/sin(sqrt(12k²+3)*log t). With arbitrary q,w on the forced solution, H/M/E2/matter-wave/Rnn residuals all identically zero. The old coefficient negative control yields nonzero normalized wave residual 8(k²p-v)(3k²p+4p+v)/(3(1+k²)²). R406's prose p=0 example does NOT give vanishing residual: the corrected E0 at p=0 is -(4k²+3)v²/[9k²(1+k²)²(1+4k²)], and the corrected discriminant 12(1+k²)²(3k²+8)(4k²+3)>0 still gives two special ratios. The formula in v15.189 is correct.

G3055 derives the exact curvature/constraint identities from Christoffel symbols for arbitrary functions N,f,a, and verifies the scalar wave divergence and trace reversal. The matter normalization follows the canonical action used in v14.996 scalar_adm2.py, R_mn=(2/3) sum_I partial_m phi^I partial_n phi^I. G3056 then reconstructs H,M,Rnn from those nonlinear identities before taking the order-two harmonic; direct residuals at k and 2k vanish. With H and Rnn satisfied the spatial trace follows. These are new separate symbolic replays of an already-audited repair, not a new derivation of the original build-3 action or a new external audit.

## G3057 — Missing homogeneous longitudinal-transverse equation (negative control and repair)

v15.225 explicitly claimed formal closure of the full restricted zero+2k system after v15.224 (mean trace) and v15.190 (2k trace), and correctly noted that the independent diagonal conditions are trace PLUS zz-xx. However it had not supplied the mean zz-xx coefficient. Neither v15.224 nor R429's mean-trace/off-diagonal verification eliminates it. Searches for homogeneous traceless, mean traceless, zero-mode shear did not reveal a repair to this particular chain; this is not a claim of exhaustive absence elsewhere in the ledger.

Exact averaging of the same E over the standing-wave period gives the second-order constant coefficient
    Emean= -(3/2)k² A P+(1/2)k² P²-(2/3)A p-p²/3
         = -[(3k⁶+7k⁴+11k²+8)p²+(6k²+8)pv+v²]/[9k²(1+k²)²].
A spatially constant lapse or conformal perturbation does not enter that equation at order two (its z derivatives vanish, and background source difference is zero). In particular at p=0, v nonzero,
    Emean=-v²/[9k²(1+k²)²] != 0.
Every nonzero real linear standing-wave solution is oscillatory in log-time and has such zero crossings. Therefore generic nontrivial standing waves cannot satisfy every order-two Einstein equation within the strictly isotropic spatial ansatz and the stated canonical scalar fields. This is a scoped correction of the full-closure wording in v15.225, NOT a retraction of the independently audited 2k coefficient repair, homogeneous trace cancellation, or vanishing off-diagonal equations.

Minimal extension in the same coordinates: allow a homogeneous tracefree degree of freedom b(t), with
    g_xx=g_yy=a² f exp(-epsilon² b),
    g_zz=a² f exp(2 epsilon² b).
This is exactly volume-preserving relative to the conformal metric. Direct Bianchi-I Christoffel/Ricci calculation at background f=N=1 (with infinitesimal parameter d=epsilon²) gives
    delta(Rzz-Rxx)=(t² b_tt+3t b_t+4b)/2
                 =(b_ss+2b_s+4b)/2.
The coordinate matter source difference is unchanged at this order. Normal-normal Ricci, normal-normal Einstein, spatial mixed trace and total background scalar-gradient norm have zero linear variation under b; all off-diagonal Ricci components vanish, and there is no z-dependent contribution to momentum. Because b appears at order two, products with first-order fields do not enter this calculation. The scalar spatial-current adjustment is constant in space, its divergence zero. Hence the necessary and sufficient additional mean diagonal equation is
    b_ss+2 b_s+4b=-2 Emean.
Exact particular b=B1 p²+B2 pv+B3 v²:
    B1=(27k^8+108k^6+207k^4+190k²+62)/(36(1+k²)²(9k^4+15k²+7)),
    B2=(k²+2)(3k²+1)(3k²+4)/(18(1+k²)²(9k^4+15k²+7)),
    B3=(9k^8+30k^6+45k^4+36k²+14)/(36k²(1+k²)²(9k^4+15k²+7)).
Free homogeneous b additions t^-1*cos/sin(sqrt(3)*log t). Particular decays as t^-2 at fixed k. Both longitudinal and transverse directions are affected, while determinant stays unchanged. This is a homogeneous quadratic anisotropic metric response, not a measurement of G, not proof of an independent propagating spin-2 field, and not a gauge-invariant cosmological claim.

## G3058 — Mean constraint replay with the extension

Independently re-expand full H and Rnn in the isotropic mean m(t) of psi, lapse mean zero as a time convention. Hmean=F0/2-6(m+m_s), where
    F0=-[(3k^8+7k^6+15k^4+16k²)p²+(4k^4+6k²-8)pv+(k^6+k^4+2k²-3)v²]/[3k^4(1+k²)²].
Solve m_s+m=F0/12 by exact quadratic ansatz (coefficients in output); extra m~1/t allowed. Substitution gives Hmean=Rnn_mean=0 identically, mean momentum vanishes by parity, and both time flux mean and spatial-divergence mean in the longitudinal scalar wave vanish. The mean shear's linear variations proven above are zero in all these equations. Consequently, with the forced b equation and corrected 2k solutions, every independent Einstein equation and scalar wave coefficient through order epsilon² closes in the *extended* formal fixed-k one-standing-wave ansatz. This follows from the Fourier support 0, ±k, ±2k, reflection/transverse symmetry, trace reversal and linear superposition at second order. No higher-order, boundary/topological, gauge propagation, IR-uniform, or multi-mode result is asserted.

## Next / audit request

Audit independently: (i) mean E computed from raw Ricci difference, including the constant contribution of pi_z² and of lapse times the first-order difference; (ii) show the conformal mean cannot absorb it; (iii) verify direct shear variation and all other mean equations including the scalar current and momentum; (iv) compare against any later ledger treatment of this specific zero-mode condition if found. Reproduce five scripts before upgrading formal closure. Resume live G3052 annular/exterior certification after this historical correction; the G3041-SB broad-exterior handoff remains separate.

Status: R406_2k_repair=PREVIOUSLY_AUDITED_REPLAYED; isotropic_mean_diagonal_full_closure=DISPROVED_IN_STATED_ANSATZ; mean_shear_completion=EXACT_FORMAL_FIXED_K_ORDER2_AUDIT_REQUESTED; global_crossing=OPEN; global_accepted=9.199377433570621_PERCENT_UNCHANGED; exterior_open=90.80062256642938_PERCENT; canonical_local_collars_aligned=0.003906243804359832,separated=0.0047597453985329 (G3052/3053); G_derived=FALSE; selector_doors_unchanged; protected_lanes_untouched.

Reproducers, exact SymPy arithmetic, all five exited successfully:
49fdfb18075b22736d2611452bf30eb97e92a0215e33e4f807c48ab54ced563c  cone3054_recover_2k_closure.py
cfe6d39ff5f104424afdaa24455ac023bb65b204eb7a25ac2010c1ed534b0143  cone3054_recover_2k_closure_results.txt
b86f6152affa17f046142554671ee2ba8816a33f956e1b3f15d98e1e3d512bf6  cone3055_metric_identity_replay.py
3e6539d827e76dbeb721c063e14182f7be43193dd9cb5796332aad95ec7d8292  cone3055_metric_identity_replay_results.txt
927ce7efb81ed3f09adb43443e156370bc4a5df8c41225df549cd74a2f202b1e  cone3056_direct_constraints.py
0de7fbb0b366dc2d4cfe9ea5dd7e569d847a8561c20d55294a7aeaa69907c4a4  cone3056_direct_constraints_results.txt
3c1bfeccfc37335e47f72c5734126c03045079e659acd92093692ad47019985e  cone3057_mean_shear.py
b7be5e76f380eaaf95bc4c1850eccb81633162509614b46d8f18c83d52625aad  cone3057_mean_shear_results.txt
29bd46236e1fb134f5bc77e5deea99dd7fa66e476d7c2252faf0cbedf706893e  cone3058_mean_constraints.py
2210abbfc3fce64bfa082ad6a1e72a9fbf6f2c5cc9096840e3365ebab03ca77a  cone3058_mean_constraints_results.txt
