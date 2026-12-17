# Gravity v15.2589 — Evanescent exterior hyperboloid, copper TE phase replay and screened-passive obstruction (2690–2694)

User supplied Dec 14 2026 Phys.org article https://phys.org/news/2026-12-year-theory-metals.html and asked to test it against Cone exterior (de Sitter-type) hyperboloids. Primary paper: M. Dhital, G. L. Klimchitskaya, V. M. Mostepanenko, U. Mohideen, "Precise experimental investigation of the reflection properties caused by s-polarized evanescent waves and the Casimir puzzle," arXiv:2611.25856v2 (9 Dec 2026), https://arxiv.org/pdf/2611.25856, DOI 10.1103/3xtg-1bdt. Parent v15.2570 screened curvature reconstruction and v15.2569 native AMGM restriction. Audit Round 797 v15.2571 (def8ccdab2de4cd1fc7daa9177d22cf70d676d77) independently reproduced both entries exactly, including corrected continuum second jet and angular cross-check; no error/collision. This is a separate exploratory EM material-response comparison. No change to frozen K4 gravity, eta, source, or certified objects, no modification of Suzuki. Pending finite-time Weyl interval task remains pending.

## 2690 [D/I] Exact exterior de Sitter-type geometry, with dimensional and physical distinctions

For a monochromatic vacuum plane-wave component exp[i(kx x+ky y+kz z)-i omega t], the null dispersion is kx²+ky²+kz²=omega²/c². At a flat interface with decay into z>0, choose kz=i alpha, alpha>0. Hence

kx²+ky²-(omega/c)²=alpha².

The reduced REAL tangential momentum covector K=(omega/c,kx,ky) is spacelike, and its fixed-alpha level set is the one-sheet de Sitter-type hyperboloid dS_2 in R^(1,2). Parameterization omega/c=alpha sinh u, (kx,ky)=alpha cosh u (cos v,sin v); the inherited metric is alpha²(-du²+cosh² u dv²). The physical positive-frequency patch has u>0. For a single tangential direction the slice is a spacelike hyperbola. In contrast the massive real dispersion shell has (omega/c)²-|k|²=(mc/hbar)² and lies inside the cone. The FULL complex 3+1 wave vector is still null in the bilinear complex metric; the real reduced vector is spacelike only after eliminating the imaginary normal component. No real massive or tachyon excitation, no cosmological de Sitter spacetime metric, no identification of alpha with G or a physical Cone radius. The material rest frame and interface break vacuum Lorentz symmetry.

At positive real omega the vacuum TE boundary Dirichlet-to-Neumann operator (decaying branch, away from boundary) is sqrt(-Delta_parallel-omega²/c²) on the evanescent sector. At omega=i xi (imaginary frequency) it is sqrt(-Delta_parallel+xi²/c²). The squared DtN generator is a screened elliptic operator at imaginary frequency. This is a precise operator-form correspondence with v15.2570 (1-Delta)^(-1) and (4-3Delta)^(-1) after suitable dimensionless normalization. It does not identify their coefficients or identify the metal's electromagnetic screened response with the gravitational Weyl constraint.

## 2691 [N] Source-faithful independent baseline TE reflection integral

Paper equations (5), (17), (24)-(27), (30). In paper notation k_perp denotes magnitude of the two-component tangential wave vector; use k here. Let k0=omega/c, alpha=sqrt(k²-k0²)>0, p=sqrt(k²-epsilon(omega) k0²), choose inward decaying branch Re p>0. Halfspace r=(alpha-p)/(alpha+p). Slab thickness D has R=r(1-exp(-2pD))/(1-r² exp(-2pD))=(alpha²-p²)/(alpha²+p²+2alpha p coth(pD)). Electric TE E along y for plane incidence xz, e^-iomega t convention. Point vertical dipole to equal-height lateral sensor x,h gives evanescent part

B_x^r=-(mu0 m/(4pi)) integral_(k0)^infty k² J1(kx) R(omega,k) exp(-2h alpha) dk.

The two travels in normal direction produce the exterior-shell decay e^-2h alpha. The propagating contribution is negligibly small in the stated low-frequency setup but is not an exact identity at arbitrary frequency. No alternative sign convention inserted.

Source constants: copper wp=1.12e16 rad/s, gamma=1.93e13 rad/s, D=.025 m; m=2.98e-3 A m²; sensor effective area .02490 m². Drude p²=alpha²+(wp/c)² omega/(omega+i gamma); plasma p²=alpha²+(wp/c)². For stable evaluation integrate u=2h alpha so k² dk=alpha k d alpha, and avoid cancellation in alpha²-p² by using minus the explicit addition. Quad of real/imag separately over 0<=u<=80, compared with independent GL256 same interval and alternate slab formula; quasistatic k0=0 and ideal image R=-1 controls. Omitted tail at u=80 exponentially small for these screened coefficients (bounded |R|<=1; see 2692); no directed numerical integration claim.

150 points f={12,15,20,25,50} Hz, h={42,46,50,56,62} mm, x={42,46,50,54,58,62} mm. All Drude results Re B>0, Im B<0; all plasma Im B=0. Maximum quadrature disagreement 2.06e-12 nT, slab vs multiple-reflection form 1.14e-13 nT, retarded evanescent vs quasistatic 6.86e-13 nT. Analytic static image B=(mu0 m/4pi)3(2h)x/[(2h)²+x²]^(5/2) matches integration within 1e-8 nT. This independently reproduces the model prediction/sign failure described by authors; no raw experimental phase table claimed.

The paper gives background-subtracted emf (nV) 360,466,686,924,2152 at h=x=42 mm for 12,15,20,25,50 Hz (p.6 of PDF), converted using |B|=emf/(2pi f A_eff). Thus directly comparable measured magnitudes and calculated values in nT:
f, measured |B|, Drude |B|, Drude Im B, Drude phase in deg, plasma |B|
12,191.752943,223.361138,-123.692391,-33.626559,431.711683
15,198.570826,238.487618,-119.774731,-30.147394,431.711683
20,219.237532,256.206218,-113.535273,-26.304410,431.711683
25,236.239626,269.025128,-108.606264,-23.809879,431.711683
50,275.101556,307.143424,-94.012335,-17.823519,431.711683.
At these points Drude amplitude errs +11.65% to +20.10%, within published full-grid 11-28%; 50 Hz plasma error +56.93% consistent with reported 50 Hz Fig. 8 reaching roughly 58%. Lower frequency plasma discrepancies computed here are larger; the paper's 58% statement was for the 50 Hz comparison, not a universal upper bound. Paper reports measured Im B positive in all cases, and measured phase falls with frequency and height, unlike Drude in the 0..360 degree convention (-33.63° = 326.37° etc). Do not infer measured exact phase numbers from the emf magnitudes; need original numerical phase data or independently digitized graph for interval comparison.

## 2692 [D] Passivity and coercive screened-admittance obstruction (restricted class)

Let the vacuum evanescent incident TE amplitude be 1 and reflected R at z=0, field E_y=e^(alpha z)+R e^(-alpha z), with the metal in z<0. Normalize the boundary admittance Y=E_y'(0)/E_y(0) for the field continued into the medium, using continuity of tangential fields for equal mu0. Then

R=(alpha-Y)/(alpha+Y).
Im R=-2 alpha Im Y/|alpha+Y|².

For this TE specular passive boundary (no other in-plane outgoing vacuum channel, e^-iomega t), normal time-averaged incident-plus-reflected flux S_z= -alpha Im R/(omega mu0). Nonnegative absorbed/delivered inward power implies Im R>=0. This is a constraint on signed flux at the interface, NOT a constraint that the measured integrated lateral field has a prescribed sign. It does not imply |R|<=1 for general evanescent waves.

A sufficient extra condition for |R|<=1 is Re Y>=0. In particular a finite slab satisfying E''=p(z;omega,k)^2 E, with Re p²>=0, Im p²<=0, equal mu0, and real exterior decay load alpha at z=-D, is in this class. Integrate E* E'' over -D..0:
Y |E(0)|² = alpha |E(-D)|² + integral_(−D)^0 [|E'|²+p²|E|²] dz.
For finite E(0) nonzero this proves Re Y>=0, Im Y<=0. Degenerate limiting cases can be obtained continuously. A constant p recovers the exact slab reflection formula from 2691. Any p²=alpha²+positive static term+nonnegative spectral multiplier times Drude addition is included for real omega>0. This is coercivity in the normal spatial variable and passivity at a fixed real frequency; not a proof of a microscopic causal dielectric law. More general reactive resonances may have Re Y<0, and evanescent reflection can exceed unity while remaining passive.

For the whole class 0<=Im R<=1, the negative sign of B integral and J1>0 on 0<kx<j_(1,1) imply that positive Im B can ONLY receive support from negative Bessel lobes. Let a=sqrt[(j_(1,1)/x)²-k0²] (in tested geometry j_(1,1)/x>k0), b=2h, C=mu0 m/(4pi). With |J1|<=1 and k= sqrt(alpha²+k0²)<=alpha+k0,
Im B <= C integral_a^infty alpha(alpha+k0)e^(-b alpha) d alpha
= C e^(-ba)[a²/b+2a/b²+2/b³+k0(a/b+1/b²)].
Exact inequality in terms of j_(1,1), no assumed monotonicity of R. In reported h=x=.042 m geometry this is about 17.961 nT across all five frequencies. Thus a measured positive phase >5.38° at 12 Hz (or >3.75° at 50 Hz) with reported magnitude would exclude this restricted bounded class at nominal parameters (need uncertainty margins for certification). The sharper supremum bound is the same integral restricted to J1<0 with weight -J1 rather than |J1|<=1; numerical evaluation 3.01996 nT, threshold ~0.90° at 12 Hz and 0.629° at 50 Hz. Sharp expression is an upper bound without assuming a realizable discontinuous extremizing R. Numerical quadrature estimate is not a certified rounded bound. The inequality plus threshold is new testable obstruction; measured positive sign alone is NOT sufficient to rule out all such R due to Bessel sign changes. No quantified measured phase lower bound asserted from graph-only data.

## 2693 [N/O] Explicit negative test of a screened nonlocal family

Choose diagnostic tangential multiplier g(k)=0.5[(1+ell² k²)^(-1)+(1+(3/4)ell² k²)^(-1)]. These are normalized analogues of the two dimensionless screened resolvents in v15.2570, NOT a derived physical material law. p²=alpha²+beta²+g(k)(wp/c)² omega/(omega+i gamma), beta>=0 real. On real omega>0 this stays in the coercive/passive class proved in 2692. The extra stiffness corresponds to an assumed lossless plasma-like component; normal-metal microscopic motivation not granted. Tangential spatial filter is instantaneous as a phenomenological approximation; no relativistic microcausality proof. No fitting to measurements and no claim that cone quarter scale sets ell or beta; h0=.042 m solely normalizes scan axes. Sweep ell/h0=(0,.25,1,4), beta*h0=(0,.5,1,2,4) at h=x=h0, five frequencies. All 100 evaluated complex fields have Im B<0 (most positive -1.976296 nT), even where magnitudes change substantially. Baseline ell=beta=0 agrees with independent quadrature within 1e-7 nT. Thus simple positive screened factors or stiffness shifts do NOT solve the reported phase reversal in these tests. This is a negative result; it does not refute all nonlocal dielectric laws.

## 2694 [O] Next gate and experimental discriminator

The exterior hyperboloid correspondence is exact as reduced vacuum wave-vector geometry. The response of the copper boundary is independent material physics requiring causal, passive, reciprocal spatially nonlocal response and experimental constraints. There is no evidence here of a new gravitational interaction, G selection, or of Cone determining ell/beta. Obtain tabulated complex fields (or digitize Fig.7 with uncertainty), compare to the 2692 bound after uncertainty propagation; independently inspect which admissible surface susceptibilities/impedances escape Re Y>=0 and whether such behavior can coexist with normal copper low-frequency transport, causal positive dissipation, and established on-shell/TM data. Do not simply conjugate the Drude kernel to match phase: this flips the sign of loss in the same Fourier convention. Do not mix the much more strongly evanescent magnetic experiment and the Casimir force without checking different relevant k/omega ranges and imaginary-frequency response. Keep separate from pending finite-time Weyl denominator certification.

Reproduction:
python cone2690_evanescent.py
python cone2691_screened_te.py
Scripts and raw output deposited alongside. Independent audit requested of exact geometric/flux sign, slab coefficient, numerical baseline and Bessel-tail inequality. 

SHA256 provenance:
5f8f24f2f11c36aad768eda791dcf8d36aa9248302fb7f17bb7eafd3a117d52a  cone2690_evanescent.py
b13b13c667dedc0349d311b00f4fb0bdf11ff51666ce9ffd157833d88e1e1fdc  cone2690_evanescent_results.txt
a5233e7033e6abd7150d9e454d0c8f897fde3cdd54b98d8321c2bf37f7053478  cone2691_screened_te.py
7ece1d501dfe989ca252d40b02cc278942ed98ff32bc3bfbab258ac77a06e5d6  cone2691_screened_te_results.txt
