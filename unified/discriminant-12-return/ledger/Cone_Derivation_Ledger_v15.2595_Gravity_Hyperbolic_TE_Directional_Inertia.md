# Gravity v15.2595 — Directional effective inertia, hyperbolic magnetic TE slab and passive evanescent resonance (2695–2699)

User linked hyperbolic metamaterials and directional apparent mass to v15.2589 exterior-shell magnetic reflection; requested continuation. Parent v15.2589 Gates 2690–2694 (5e3030c5cf50d097fc2b19dde7edca488fd0e549), Audit Round 798 v15.2590 f215ae06a8631b88bc6bb0b6e06d04a7c1313de1: algebra and numerical scripts reproduced exactly; audit could not independently access arXiv, and conservative rounding noted, no computational error/collision. External comparators: Poddubny et al., "Hyperbolic metamaterials", Nature Photonics 7 (2013), https://www.nature.com/articles/nphoton.2013.243; Shen et al., "Broadband Acoustic Hyperbolic Metamaterial", PRL 115 254301 (2015), https://doi.org/10.1103/PhysRevLett.115.254301; Zigoneanu et al. acoustic anisotropic density measurements, https://scholars.duke.edu/publication/767118. Same primary Cu experiment as v15.2589 arXiv:2611.25856v2. This is a mathematical mechanism/existence comparison, not an explanation of ordinary copper, not nonreciprocal transport, not altered gravitating rest mass. Keep frozen K4 gravity, eta, G and Suzuki untouched.

## 2695 [D/I] Directional dynamic inertia and the complementary angular probes

Acoustic linearized Euler and compressibility with effective (symmetric reciprocal) density tensor rho(omega) and scalar bulk modulus K:
-i omega rho v=-i k p, -i omega p=-i K k·v.
Hence k^T rho^(-1) k=omega²/K. Apparent density in propagation direction n:
rho_wave(n)=[n^T rho^(-1)n]^(-1).
For a directional mechanical acceleration constrained to n, force component per acceleration instead gives rho_acc(n)=n^T rho n. In general these are different because force and acceleration need not be collinear. Both are even under n->-n, so anisotropy is not a violation of reciprocity. With bare positive masses connected by internal resonant springs, an undamped mass-in-mass effective response m_eff(omega)=m0+mr Omega²/(Omega²-omega²) follows from eliminating the interior oscillator. Direction-dependent spring spectra give a tensor. Negative dynamic eigenvalues arise in frequency intervals, not negative underlying masses; damping regularizes poles. Actual gravitating mass/energy of the full system is not this frequency-dependent response coefficient.

For illustrative indefinite rho normalized to diag(1,-2) in a positive/negative-axis plane:
rho_acc=cos² theta-2 sin² theta, zero at tan² theta=1/2 (theta=35.2643896828 deg).
rho_wave^(-1)=cos² theta-(1/2)sin² theta, zero (wave-density pole and dispersion asymptote in lossless model) at tan² theta=2 (theta=54.7356103172 deg).
Angles measured from positive axis toward negative axis; in 3D an optic-axis convention measured from negative axis interchanges these angle labels. The 1/3 and 2/3 direction-cosine squares at complementary angles are exact for THIS assumed eigenvalue ratio. The choice (1,-2) is illustrative, NOT derived acoustic copper data. It makes contact with the existing magic-angle/STF discussion, not an independently established physical weld.

Previous AMGM K4 normalized stiffness eigenvalues (1,1/2,1/3) are positive; they are not hyperbolic density eigenvalues. Only if the same stiffness K is held fixed and all characteristic speed differences are assigned to inertia would c² proportional to reciprocal density imply (1,2,3) relative inertias (conditional reparameterization, not current derivation). To obtain an indefinite dynamic density requires real dispersive/internal DOFs and an eigenvalue sign change. Literature experimentally realizes this acoustic setting via internal structures; electromagnetic hyperbolic metamaterials use opposite signs of principal effective epsilon or mu. For the prior TE experiment magnetic permeability anisotropy is the direct scalar-polarization analogue, not merely epsilon_z negativity relevant to TM.

## 2696 [D] Exact uniaxial magnetic TE slab and time-domain passivity

Consider vacuum on both sides of a slab -D<z<0, normal optic axis, relative mu=diag(mu_t,mu_t,mu_z), epsilon_t=epsilon (scalar). Choose E_y exp[i kx-i omega t]. Maxwell gives H_x=i E_y'/(omega mu0 mu_t), H_z=k E_y/(omega mu0 mu_z) and

d_z(mu_t^(-1) E_y')=(k²/mu_z-epsilon k0²) E_y,
p²=mu_t(k²/mu_z-epsilon k0²).

For uniform material, normal exponent p, lossless dispersion k_z²/mu_t+k²/mu_z=epsilon k0². Opposite real principal signs make the low-loss fixed-frequency dispersion hyperbolic. This is EM response in the material; the exterior vacuum evanescent shell remains the complex-null/tangential dS_2 geometry from 2690. They are distinct quadratic forms, matched through interface conditions.

Inward-decaying branch p with Re p>=0 (finite slab formula invariant p->-p). Characteristic boundary derivative admittance y=p/mu_t. Continuity of E, E'/mu_t, vacuum load alpha=sqrt(k²-k0²) at -D, gives
Y=y[alpha+y tanh(pD)]/[y+alpha tanh(pD)],
R=(alpha-Y)/(alpha+Y)=(alpha²-y²)/[alpha²+y²+2alpha y coth(pD)].
Also R=r(1-exp(-2pD))/(1-r² exp(-2pD)), r=(alpha-y)/(alpha+y). At mu_t=mu_z=1 this reduces to Gate 2691.

If Im mu_t, Im mu_z, Im epsilon >=0 for real omega>0, energy identity obtained by integration by parts:
Y |E(0)|²=alpha |E(-D)|²+integral_{-D}^0 [(1/mu_t)|E'|²+(k²/mu_z-epsilon k0²)|E|²]dz.
Im of RHS <=0 because Im (1/mu)<=0. Thus Im Y<=0 and Im R>=0 (Gate 2692). Real part no longer constrained nonnegative for magnetic indefinite parameters. In particular |R|>1 and negative Re Y are possible without negative absorption. An evanescent reflected field amplitude is neither a propagating power gain nor an indication of active material.

Use time-causal reciprocal local oscillators, mu_j=1+F_j Omega_j²/(Omega_j²-omega²-i gamma_j omega), F_j>0, Omega_j,gamma_j>0. Poles in lower half-plane; Im mu_j>=0 for real omega>0. In time domain B_j=mu0(H_j+M_j), M_j''+gamma_j M_j'+Omega_j² M_j=F_j Omega_j² H_j. For epsilon=1, the exact Maxwell+oscillator energy density has vacuum electric/magnetic terms plus sum_j mu0(|M_j'|²+Omega_j²|M_j|²)/(2F_j Omega_j²), and dissipates sum_j mu0 gamma_j |M_j'|²/(F_j Omega_j²). Multiply oscillator by mu0 M_j'/(F_j Omega_j²) and use Poynting identity to verify. Thus positive storage and dissipation of underlying time-domain system, despite negative real effective permeability at some frequencies. For a separate Drude electric loading control, add J'+gamma J=epsilon0 wp² E, storage |J|²/(2epsilon0 wp²) and loss gamma times twice storage. The effective homogeneous Lorentz medium is a mathematical idealization; no proof these parameter values can be realized by copper or a specified fabricated structure.

## 2697 [N] Passive hyperbolic existence example with both reflected quadratures positive

Retain paper point dipole source and h=x=.042 m, f=50 Hz. For each target lossless permeability v at 50 Hz, choose Omega/(2pi)=25Hz if v<1, 100Hz if v>1, F=(v-1)(Omega²-w0²)/Omega²>0, gamma=.005 Omega, v=1 vacuum. Sweep opposite-sign v_t,v_z from {-10,-4,-2,-1,-.5,1,2,4,10,20}, D={.005,.01,.0175,.025,.0375,.05} m, epsilon=1. 300 cases. No objective fit to experimental amplitude or phase; postscan select highest Im B among both-positive cases for a constructive example. 19 cases numerically both positive, all 19 signs independently reproduced under finer quadrature/alternative slab formula, max numerical discrepancy 7.79e-13 nT. Selected v_t=-1, v_z=10, D=.0175m (different sample thickness from 25mm copper), actual at f50:
mu_t=-0.9999777780246883+0.006666592593415627i,
mu_z=9.999900001111097+0.02999966667037032i.
Oscillator strengths F_t=6, F_z=6.75; resonances and damping as above. Complex field from paper Eq.5 with anisotropic R:
B_x^r=(247.8452462030481+25.19051033154882i) nT,
|B|=249.1221143861nT, phase=+5.8035027403 deg.
Compared to original normal nonmagnetic copper Drude case at f50: (292.4017165928-94.0123353946i)nT. This is a qualitative phase/sign existence example, not a quantitative copper explanation. Measured actual phase not tabulated in our source extraction; no fit error claimed.

Composite GL48 per width .2 in u=2h alpha up to80, GL72 per width .1 up to100 with alternate reflection form recheck all positive cases; selected case independently adaptive quadrature through100, difference 2.64e-13 nT. Sampled Im R nonnegative as proven. This is numerical accuracy evidence, not a rigorous interval or exhaustive parameter classification; very narrow resonances may require finer grids elsewhere.

## 2698 [D/N] Mechanism: spatial standing-mode pole shifts response into the negative Bessel lobe

For lossless quasistatic mt=-m<0, mz=a>0, m,a>0, epsilon bounded, define beta=sqrt(m/a) and zeta=1/sqrt(ma). p=i beta k, y=-i zeta k. R=(1+zeta²)/(1-zeta²-2 zeta cot(beta k D)). First positive pole at
k_p=2 atan(zeta)/(beta D).
For m=1,a=10,D=.0175, k_p=110.6896094103 m^-1. The dipole measurement has its first Bessel sign zero j_{1,1}/x=91.23109452875 m^-1. Thus the first pole lies IN the negative J1 lobe (evanescent exterior hyperboloid couples to an internal oscillatory slab standing mode). Damping broadens pole and retarded exact calculations give sampled peak near k=110.6889912188 m^-1,
R=0.25799484599+143.21116901878i,
Y=-110.6754135254-1.5456957951i m^-1.
Both signs required by the mechanism: Re Y<0 (coercive bound escaped), Im Y<0 (passive).
Integrated contributions to Im B:
J1>=0: -2.9912066965 nT,
J1<0: +28.1817170281 nT,
sum +25.1905103315 nT.
Compare Gate 2692 upper bound <=17.96 nT for bounded passive reflection (and sharper ~3.02 nT estimate); this example exceeds the looser analytical bound because spectral |R| is not <=1. The earlier theorem remains intact and does not apply here. Positive lateral Im B arises from Hankel/Bessel spatial weighting, not reversed loss. No exact spatial asymmetry under x->-x beyond sign of vector component; homogeneous uniaxial plane reciprocal and rotationally symmetric about normal.

## 2699 [O/N] Strong negatives and next physically relevant tests

Holding the selected parameters fixed, f=12,15,20,25 Hz gives negative Re and Im B; f50 positive both. Cu-like Drude electric loss inserted into the same anisotropic artificial slab gives f50 (570.3884211-196.7973430i) nT, and negative Im B at all five test frequencies. Increasing thickness from .0175m to paper's .025m in selected lossless-electric model gives (574.0152510-151.7476755i) nT; same-sign isotropic magnetic target(-1,-1) gives ~0-4.03894i nT, positive anisotropic target(1,10) gives -86.5030-.03834i nT. The mechanism is resonance- and geometry-sensitive and is NOT compatible with all measured frequency conditions as constructed. Demonstrates possibility in a passive material, not a physical claim that copper is magnetically hyperbolic. The copper magnetically near-vacuum response, real material symmetries, microscopic transport, sample thickness, causal spectral dispersion, and actual phase data are hard constraints still to be satisfied.

Next: rather than fit anisotropic mu to copper, ask whether a physically justified *nonlocal transverse surface susceptibility* of a nonmagnetic conductor can produce sufficiently narrow negative-Bessel-lobe spectral weight with causal positive dissipation and Cu transport constraints. Seek a material sum-rule/energy bound and compare full f,x,h trends, not isolated frequency. Preserve separate open finite-time Weyl task. No G, quarter-grid, rest-mass modification, or new experimental prediction claimed.

Reproduce: python cone2695_hyperbolic_TE.py (uses unchanged cone2690_evanescent.py); outputs archived. Independent audit requested of tensor/energy derivation, geometry, selected example and negatives.

SHA256 provenance:
c9d51f151b0c1448379e9a65c7d89cff6345e62ef3d295d2b8ea031e47447565  cone2695_hyperbolic_TE.py
afc6b8ddeb30a2e9285e27e2d6b4cba7840745c139b5332b5658c064dfef1884  cone2695_hyperbolic_TE_results.txt
5f8f24f2f11c36aad768eda791dcf8d36aa9248302fb7f17bb7eafd3a117d52a  cone2690_evanescent.py
