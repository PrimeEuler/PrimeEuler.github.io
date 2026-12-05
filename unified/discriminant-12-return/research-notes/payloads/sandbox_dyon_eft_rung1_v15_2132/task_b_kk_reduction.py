"""
Task B -- Rung 4b cross-check: Taub-NUT as a Kaluza-Klein monopole.

5D = (flat time) x (Gibbons-Hawking core).  The core is the KK monopole:
    ds_4^2 = V d x^2 + V^{-1} (dtau + omega . dx)^2 ,
    V = 1 + a/r ,   omega = 2 l cos(th) dph   (symmetric gauge),
with tau the KK circle coordinate.  The parameter a is KEPT GENERAL:
the checks below ask what the field equation / smoothness force it to
be.  (Identification of this geometry as the KK monopole and as the
Taub-NUT instanton: CITATION -- Gross-Perry 1983, Sorkin 1983,
Gibbons-Hawking 1978.  Everything computed below is DERIVATION.)

Checks:
 B1) Field equation (self-duality) nabla x omega = nabla V forces a = 2l.
 B2) Near-nut limit: the geometry closes as flat R^4 (Hopf S^3 shells)
     iff a = 2l; then psi = tau/(2l) is the S^3 Euler angle with period
     4 pi, so the fiber period is T_tau = 8 pi l (the Misner period,
     derived here from 5D smoothness, not assumed).
 B3) Circle-momentum quantisation: eps_k = 2 pi hbar k / T_tau
     = hbar k / (4 l); a resting mass on the ladder gives
     mu c l / hbar in (1/4) Z -- the QUARTER, from the 5D side.
     Counterfactual: weight-1 fiber (T = 4 pi l) gives the half.
     => the factor of 2 is T_tau = 8 pi l, forced by B1/B2.
 B4) Geodesic HJ of the core separates with angular function
     p_th^2 + (p_ph - 2 l p_tau cos th)^2/sin^2 th : the pair strength
     s = (fiber momentum) x (connection coefficient) is PRODUCED by the
     reduction, not posited.  Note the separated angular function is
     A_s - s^2 (no +s^2 term): exactly as in TN's own HJ (package
     tn_sector.py, where the s^2 sits on the radial/energy side).
 B4b) The core's own SU(2) Killing triad (rotations + fiber shifts)
     has Casimir Q^2 = A_s WITH the +s^2 term, and Q.n = 2 l p_tau.
     So the KK geometry produces both sides of the offset law:
     separation constant (eigenvalue Lambda(Lambda+1)) and Casimir
     (eigenvalue j(j+1)) differ by exactly s^2 -- Input 3's classical
     core -- and the Casimir budget (Input 4) is the same identity.
 B5) KK photon: the reduced gauge field is A = omega; its flux is
     8 pi l = T_tau (Chern number 1), twice the EM Dirac flux at the
     same formal strength -- the doubled period again.
"""
import sympy as sp

r, th, ph = sp.symbols('r th ph', positive=True)
tau = sp.symbols('tau')
l, a, hbar = sp.symbols('l a hbar', positive=True)
rho = sp.symbols('rho', positive=True)

print("=" * 72)
print("B1) Gibbons-Hawking condition: nabla x omega = nabla V  forces a = 2l")
print("=" * 72)
V = 1 + a / r
# omega as a one-form: omega_ph = 2 l cos(th) (coefficient of dph).
# Physical vector component: A_phys = omega_ph / (r sin th).
A_phys = 2 * l * sp.cos(th) / (r * sp.sin(th))
curl_r = sp.simplify((1 / (r * sp.sin(th))) * sp.diff(sp.sin(th) * A_phys, th))
grad_r = sp.diff(V, r)
print("   (curl omega)_r =", curl_r, "   (grad V)_r =", grad_r)
print("   equal for all r  <=>  a =", sp.solve(sp.Eq(curl_r, grad_r), a),
      " (theta/phi components: both sides 0 -- V is th-independent and")
print("   A_phys is axisymmetric with only a ph component)")
print("   => the monopole ansatz is a solution only at a = 2l: the SAME 2")
print("      as in chi = dt + 2l cos th dph. [DERIVATION]")

print()
print("=" * 72)
print("B2) Near-nut limit: Hopf condition and the fiber period")
print("=" * 72)
Vfun = 1 + a / r
g = {
    'tautau': 1 / Vfun,
    'tauphi': 2 * l * sp.cos(th) / Vfun,
    'phiphi': Vfun * r**2 * sp.sin(th)**2 + (2 * l * sp.cos(th))**2 / Vfun,
    'thth': Vfun * r**2,
}
# radial substitution closing the nut: r = rho^2/(4a), dr = rho/(2a) drho
sub = {r: rho**2 / (4 * a)}
comp = {}
comp['rhorho'] = sp.simplify(Vfun.subs(sub) * (rho / (2 * a))**2)
comp['thth'] = sp.simplify(g['thth'].subs(sub))
comp['tautau'] = sp.simplify(g['tautau'].subs(sub))
comp['tauphi'] = sp.simplify(g['tauphi'].subs(sub))
comp['phiphi'] = sp.simplify(g['phiphi'].subs(sub))
lim = {}
lim['g_rhorho       '] = sp.limit(comp['rhorho'], rho, 0)
lim['g_thth / rho^2 '] = sp.limit(comp['thth'] / rho**2, rho, 0)
lim['g_tautau/ rho^2'] = sp.limit(comp['tautau'] / rho**2, rho, 0)
lim['g_tauphi/ rho^2'] = sp.simplify(sp.limit(comp['tauphi'] / rho**2, rho, 0))
lim['g_phiphi/ rho^2'] = sp.simplify(sp.limit(comp['phiphi'] / rho**2, rho, 0))
for k_, v_ in lim.items():
    print(f"   {k_} -> {v_}")
print()
print("   Hopf target: ds^2 -> drho^2 + (rho^2/4)[ dth^2 + sin^2 th dph^2")
print("                + (dpsi + cos th dph)^2 ],  psi = tau / a, i.e.")
print("     g_tautau/rho^2 = 1/(4 a^2)                      [OK, any a]")
print("     g_tauphi/rho^2 = cos th / (4 a)   requires l/(2a^2) = 1/(4a)")
print("     g_phiphi/rho^2 = (sin^2 + cos^2)/4 requires l^2/a^2 = 1/4")
print("     both  <=>  a = 2l.  At a = 2l: psi = tau/(2l), and psi is an")
print("     S^3 Euler angle (period 4 pi, the SU(2) period), so")
print("         T_tau = 4 pi * (2l) = 8 pi l .")
print("   At a != 2l the nut closes squashed/orbifold, not as flat R^4:")
print("   the '2' is the Hopf normalisation of the fiber. [DERIVATION]")

print()
print("=" * 72)
print("B3) Circle-momentum quantisation: quarter vs naive KK half")
print("=" * 72)
k = sp.symbols('k', integer=True)
T_quarter = 8 * sp.pi * l
T_naive = 4 * sp.pi * l
eps_q = sp.simplify(2 * sp.pi * hbar * k / T_quarter)
eps_n = sp.simplify(2 * sp.pi * hbar * k / T_naive)
print("   T = 8 pi l (B2):  eps_k =", eps_q, " -> resting mass mu c^2 = eps_k")
print("        => mu c l / hbar = k/4 :  (1/4) Z   [QUARTER reproduced]")
print("   T = 4 pi l (naive weight-1 KK): eps_k =", eps_n)
print("        => mu c l / hbar = k/2 :  (1/2) Z   [the half -- counterfactual]")
print("   The factor of 2 between them is exactly T: 8 pi l vs 4 pi l,")
print("   forced by the Hopf condition of B2 / the field equation of B1.")

print()
print("=" * 72)
print("B4) Reduced HJ separation: pair strength produced by the reduction")
print("=" * 72)
Vr = sp.Function('V')(r)
ptau, pr, pth, pph = sp.symbols('ptau pr pth pph')
gmat = sp.zeros(4, 4)
gmat[0, 0] = 1 / Vr
gmat[0, 3] = gmat[3, 0] = 2 * l * sp.cos(th) / Vr
gmat[3, 3] = Vr * r**2 * sp.sin(th)**2 + (2 * l * sp.cos(th))**2 / Vr
gmat[1, 1] = Vr
gmat[2, 2] = Vr * r**2
ginv = gmat.inv()
p = [ptau, pr, pth, pph]
H2 = sum(ginv[i, j] * p[i] * p[j] for i in range(4) for j in range(4))  # 2H
s_kk = -2 * l * ptau                       # raw reduction sign (fiber orientation)
Aorb = pth**2 + (pph + s_kk * sp.cos(th))**2 / sp.sin(th)**2   # A_s - s^2
resid = sp.simplify(Vr * r**2 * H2 - r**2 * pr**2 - Vr**2 * r**2 * ptau**2 - Aorb)
print("   V r^2 (2H) - [r^2 pr^2 + V^2 r^2 ptau^2] - A_orb =", resid)
print("   => HJ separates with angular function A_orb = A_s - s^2,")
print("      s = -2 l p_tau: pair strength = fiber momentum x connection")
print("      coefficient, PRODUCED by the reduction.  The missing +s^2")
print("      is not an error: TN's own HJ has the same placement")
print("      (package tn_sector.py: TN - MIC = -(2mr + l^2) pr^2 - s^2).")
print("      With the note's convention eps = -p_tau, s = 2 eps l.")

print()
print("=" * 72)
print("B4b) The core's SU(2) triad: Casimir = A_s (with +s^2), Q.n = pair term")
print("=" * 72)
coords = [tau, r, th, ph]
gK = sp.zeros(4, 4)
gK[0, 0] = 1 / Vr
gK[0, 3] = gK[3, 0] = 2 * l * sp.cos(th) / Vr
gK[3, 3] = Vr * r**2 * sp.sin(th)**2 + (2 * l * sp.cos(th))**2 / Vr
gK[1, 1] = Vr
gK[2, 2] = Vr * r**2
xi = {
    'x': [2 * l * sp.cos(ph) / sp.sin(th), 0, -sp.sin(ph),
          -sp.cos(ph) * sp.cos(th) / sp.sin(th)],
    'y': [2 * l * sp.sin(ph) / sp.sin(th), 0, sp.cos(ph),
          -sp.sin(ph) * sp.cos(th) / sp.sin(th)],
    'z': [0, 0, 0, 1],
}
def lie(xi_):
    out = sp.zeros(4, 4)
    for mu in range(4):
        for nu in range(4):
            e = sum(xi_[lm] * sp.diff(gK[mu, nu], coords[lm]) for lm in range(4))
            e += sum(gK[lm, nu] * sp.diff(xi_[lm], coords[mu]) for lm in range(4))
            e += sum(gK[mu, lm] * sp.diff(xi_[lm], coords[nu]) for lm in range(4))
            out[mu, nu] = sp.simplify(e)
    return out
for name in ['x', 'y', 'z']:
    L = lie(xi[name])
    print(f"   L_xi_{name} g = 0 : {all(L[i, j] == 0 for i in range(4) for j in range(4))}"
          "   (V(r) arbitrary: the triad is metric-form independent)")

taud, rd, thd, phd = sp.symbols('taud rd thd phd')
u = [taud, rd, thd, phd]
pmom = [sum(gK[mu, nu] * u[nu] for nu in range(4)) for mu in range(4)]
p_tau, p_th, p_ph = pmom[0], pmom[2], pmom[3]
Q = {kk: sp.simplify(sum(xi[kk][mu] * pmom[mu] for mu in range(4))) for kk in xi}
nvec = [sp.sin(th) * sp.cos(ph), sp.sin(th) * sp.sin(ph), sp.cos(th)]
S = sp.simplify(nvec[0] * Q['x'] + nvec[1] * Q['y'] + nvec[2] * Q['z'])
print("   n . Q =", S, "  ( = 2 l p_tau = -s_kk : the pair term, from the")
print("      KK geometry's own charges; cf. TN charges.py n.Q = -2 eps l")
print("      with eps = -p_tau.  Same object.)")
Q2 = sp.simplify(Q['x']**2 + Q['y']**2 + Q['z']**2)
cand = p_th**2 + (p_ph - 2 * l * p_tau * sp.cos(th))**2 / sp.sin(th)**2 \
    + (2 * l * p_tau)**2
print("   Q^2 - [p_th^2 + (p_ph - 2 l p_tau cos th)^2/sin^2 th + (2 l p_tau)^2] =",
      sp.simplify(sp.together(Q2 - cand)))
print("   => Casimir of the reduced charges is A_s WITH +s^2, while the")
print("      HJ separation constant of B4 is A_s - s^2.  Their difference")
print("      is exactly s^2 = (2 eps l)^2: quantised, eigenvalue j(j+1)")
print("      vs Lambda(Lambda+1) = j(j+1) - s^2 -- the offset law")
print("      (Input 3) at the classical level, and the budget (Input 4)")
print("      read off the same identity. [DERIVATION]")

print()
print("=" * 72)
print("B5) KK photon flux = fiber period (Chern number 1)")
print("=" * 72)
F_thph = sp.diff(2 * l * sp.cos(th), th)
flux = sp.integrate(sp.integrate(F_thph, (th, 0, sp.pi)), (ph, 0, 2 * sp.pi))
print("   int_S2 d(omega) =", sp.simplify(flux), " (|flux| = 8 pi l = T_tau)")
print("   c1 = |flux| / T_tau = 1: the bundle is the Hopf bundle.  An EM")
print("   Dirac monopole at the same formal strength has flux 4 pi g;")
print("   the KK fiber period at fixed connection strength is twice the")
print("   weight-1 value, which is B3's factor of 2 in bundle language.")
print("   [DERIVATION]")
print()
print("TASK B CORE DONE")
