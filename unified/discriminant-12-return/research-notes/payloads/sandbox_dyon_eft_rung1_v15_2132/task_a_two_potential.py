"""
Task A -- Rung 1 core: two-potential worldline action and the
string-independence (Wilson-line / Wu-Yang patch) consistency condition
for the dual (l) coupling.  Does it return Input 1 of v14.731
(the quarter lattice mu*c*l/hbar in (1/4)Z) from the EFT side, and
where does the extra factor of 2 (vs the EM Dirac half) enter?

THE ACTION (level of this run; see RESULTS.md for the labelling of each
piece as DERIVATION vs CITATION):

  EM pattern (Zwanziger 1968, CITATION): bulk action S_Zw[A, B; n] for
  two potentials A (electric) and B (magnetic) with a fixed string
  direction n; its equations of motion are the Maxwell equations with
  both electric and magnetic sources, and n-independence of observables
  is equivalent to the Dirac-Schwinger-Zwanziger condition.

  Gravity, linearised: bulk = Fierz-Pauli action for h_{mu nu}
  (CITATION, standard).  A local covariant Zwanziger-type action for a
  dual graviton does NOT exist in the same clean form (documented
  obstruction: the dual graviton is a mixed-symmetry field; the
  two-potential form exists as Henneaux-Teitelboim prepotentials in
  Hamiltonian form -- CITATION).  What is explicit here is the sector
  the consistency condition actually uses: the stationary sector, where
  the dual potential of a NUT source is the one-form

      Atilde = 2 l cos(th) dph ,

  i.e. the connection part of the Taub-NUT fibration one-form
  chi = dt + 2 l cos(th) dph of the linearised TN solution (matching to
  the background solution fixes its coefficient -- see Task B for the
  geometric origin of the 2).

  Worldline couplings (DERIVATION level of this run):
    probe mass/energy:  S_m  = -(m/2) int h_{mu nu} u^mu u^nu dtau + ...
    probe dual charge:  S_dual = Q int Atilde   along the worldline,
  with Q = eps (specific energy) on the gravity side -- the Wess-Zumino /
  minimal-coupling term whose angular reduction is exactly the
  ANGULAR_UNIFY action: the canonical azimuthal momentum is shifted,
      Pi_ph = p_ph + Q * (coefficient of cos th dph in Atilde)
            = p_ph + s cos th,   s = Q * w * q
  for a dual potential of fibration weight w and strength q
  (EM: w=1, q=g, Q=e, s=eg;  gravity: w=2, q=l, Q=eps, s=2 eps l).

THE CONSISTENCY CONDITION (DERIVATION, this script): Atilde in the
symmetric gauge w q cos(th) dph has Dirac strings at both poles.  Use
the two regular patches
    A_N = w q (cos th - 1) dph   (regular at th = 0),
    A_S = w q (cos th + 1) dph   (regular at th = pi).
On the overlap they differ by a gauge transformation,
    A_N - A_S = -2 w q dph = d(-2 w q ph),
so the transition function of a probe of dual charge Q is
    g(ph) = exp(i Q (-2 w q) ph / hbar).
Single-valuedness under ph -> ph + 2 pi (the Wilson-line / string-
independence condition: the string is unobservable) requires
    Q * 2 w q * 2 pi / hbar  in  2 pi Z
        =>   Q q / hbar  in  (1 / (2 w)) Z .
Equivalently, by Stokes, the flux of F = d Atilde through S^2 is
4 pi w q, and a full string relocation changes the probe phase by
Q * flux / hbar, giving the same condition.

Consequences checked below:
  EM control (w = 1):  e g / hbar in (1/2) Z          -- Dirac half.
  Gravity    (w = 2):  eps l / hbar in (1/4) Z        -- Input 1's lattice.
The phase arithmetic is IDENTICAL in form; the entire difference is the
fibration weight w of the dual potential.  The factor of 2 enters Task A
through the normalisation of Atilde (source matching to linearised TN),
NOT through the worldline phase.  Task B derives that normalisation
from 5D smoothness.
"""
import sympy as sp

th, ph = sp.symbols('th ph', real=True)
w, q, Q, hbar = sp.symbols('w q Q hbar', positive=True)
n = sp.symbols('n', integer=True)

print("=" * 72)
print("A1) Patch difference and transition function (general weight w)")
print("=" * 72)
A_N = w * q * (sp.cos(th) - 1)          # coefficient of dph, north patch
A_S = w * q * (sp.cos(th) + 1)          # coefficient of dph, south patch
diff = sp.simplify(A_N - A_S)
print("   A_N - A_S  =", diff, " dph   [= d(-2 w q ph), a gauge function]")
# transition function g(ph) = exp(i Q (A_N - A_S integrated) / hbar);
# winding ph -> ph + 2 pi multiplies g by exp(i Q (-2wq) 2pi / hbar).
# Single-valuedness: exponent = 2 pi i * integer.
phase_winding = Q * (2 * w * q) * 2 * sp.pi / hbar     # |phase| picked up per wind
sol = sp.solve(sp.Eq(phase_winding, 2 * sp.pi * n), Q * q / hbar)
print("   single-valuedness:  Q*(2wq)*(2pi)/hbar = 2 pi n")
print("   =>  Q q / hbar  =", sol, "  i.e. Qq/hbar in (1/(2w)) Z")

print()
print("=" * 72)
print("A2) Flux of F = d Atilde through S^2 (Stokes form of the same check)")
print("=" * 72)
A = w * q * sp.cos(th)                  # symmetric gauge, coefficient of dph
F_thph = sp.diff(A, th)                 # F = dA:  F_thph dth^dph
print("   F_thph =", F_thph)
flux = sp.integrate(sp.integrate(F_thph, (th, 0, sp.pi)), (ph, 0, 2 * sp.pi))
print("   flux = int_S2 F =", sp.simplify(flux), "  (= 4 pi w q up to orientation)")
print("   string-relocation phase: Q*|flux|/hbar in 2 pi Z  <=>  Qq/hbar in (1/(2w)) Z  [same]")

print()
print("=" * 72)
print("A3) Specialisations: EM control vs gravity")
print("=" * 72)
for label, wv in [("EM Dirac potential  (w=1)", 1), ("TN dual potential   (w=2)", 2)]:
    lat = sp.Rational(1, 2 * wv)
    print(f"   {label}:  Qq/hbar in ({lat}) Z")
print("   EM:      e g / hbar in (1/2) Z   -- Dirac half [control, CITATION: Dirac/Zwanziger]")
print("   gravity: eps l / hbar in (1/4) Z -- Input 1 lattice [DERIVATION, this run]")

print()
print("=" * 72)
print("A4) Numeric phase check: allowed vs excluded values (gravity, w=2)")
print("=" * 72)
import cmath, math
def trans_phase(eps_l_over_hbar):
    # g(2 pi)/g(0) for the transition function exp(i eps (-4 l) ph / hbar)
    return cmath.exp(-1j * eps_l_over_hbar * 4 * 2 * math.pi)
for val in [0.25, 0.5, 0.75, 1.0, 0.125, 0.3]:
    ph_ = trans_phase(val)
    print(f"   eps*l/hbar = {val:<6}: transition phase after one wind = {ph_:+.3f}"
          f"   single-valued: {abs(ph_ - 1) < 1e-9}")

print()
print("=" * 72)
print("A5) Pair-product form (algebra of Input 1)")
print("=" * 72)
mu, c, l, G = sp.symbols('mu c l G', positive=True)
mutilde = c**2 * l / G                                   # dual mass (note, Sec. 4)
alpha_G_mu = G * mu**2 / (hbar * c)
alpha_G_mt = G * mutilde**2 / (hbar * c)
prod = sp.simplify(alpha_G_mu * alpha_G_mt)
print("   alpha_G(mu) * alpha_G(mutilde) =", prod, " = (mu c l / hbar)^2")
print("   with mu c l / hbar = k/4  =>  product = (k/4)^2, min (k=1) = 1/16  [Input 1]")
eg, hbarc = sp.symbols('eg hbarc', positive=True)
print("   EM: alpha * alpha_m = (eg/hbarc)^2 = (k/2)^2, min 1/4            [Input 1]")

print()
print("=" * 72)
print("A6) Independent cross-check via the pair angular momentum (package)")
print("=" * 72)
print("   ANGULAR_UNIFY.md items 1-2 [package DERIVATION, cited not redone]:")
print("   J . n = -s identically, s = 2 eps l;  J is an SU(2) generator, so")
print("   J.n / hbar in (1/2) Z  =>  2 eps l / hbar in (1/2) Z")
print("                       =>  eps l / hbar in (1/4) Z.   Same lattice,")
print("   reached from the SU(2) side.  The angular momentum itself stays")
print("   on the half lattice in both theories; the quarter is the lattice")
print("   of the fiber momentum eps at fixed l (equivalently of the pair")
print("   product), exactly as in the note Sec. 4 / Sec. 9.")
print()
print("TASK A CORE DONE")
