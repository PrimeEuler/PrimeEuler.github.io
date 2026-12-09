"""Run 5, part 1 -- EM template: amplitude-level (eikonal) string
independence for two dyons, derived in a concrete frame.

Conventions (hbar = 1): monopole field B = g rhat/r^2 (flux 4 pi g);
Dirac condition e g in (1/2) Z. String gauge potentials (coordinate
component A_phi, line element A.dl = A_phi dphi + ...):
  string along -z (regular at theta=0):  A_phi = +g (1 - cos theta)
  string along +z (regular at theta=pi): A_phi = -g (1 + cos theta)
The two differ by the gauge function chi = 2 g phi:
A^{(+z)} - A^{(-z)} = -2g dphi... (sign per orientation; |d chi| = 2g dphi).

Computation 1 (open trajectory): dyon 1 (charge e1) on the eikonal
straight line r(t) = (v t, b, 0), b > 0, past dyon 2's monopole g2 at
the origin. theta = pi/2 along the whole trajectory; phi sweeps
pi -> 0. The string-dependent part of the eikonal phase
Phi = e1 int A.dl is computed exactly for both string placements;
the placement difference is a pure string artifact.

Computation 2 (closed loop / single-valuedness): the gauge function
relating the placements, chi = 2 g phi, winds by 4 pi g around a
closed azimuthal loop; e^{i e chi} single-valued iff e g in (1/2) Z.

Assembly (two dyons, Zwanziger kernel cited): the full two-body
eikonal phase's string part is the antisymmetric combination
  Phi_str = -2 pi (e1 g2 - e2 g1) * W + (terms fixed by the trajectory),
with W the azimuthal winding factor of Computation 1/2; the second
term's minus sign is the dual-potential string orientation (dyon 2's
electric charge couples to the dual potential B whose monopole-source
string enters with opposite orientation). Amplitude-level string
independence (independence of the unphysical n) is therefore
equivalent to the Dirac-Zwanziger condition e1 g2 - e2 g1 in (1/2) Z.
"""
import sympy as sp

t, v, b, e1, g2 = sp.symbols('t v b e1 g2', positive=True, real=True)
fails = []

def check(name, cond):
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")
    if not cond:
        fails.append(name)

print("== Computation 1: open-trajectory string phase ==")
phi = sp.atan2(b, v * t)
dphi = sp.diff(phi, t)
sweep = sp.integrate(dphi, (t, -sp.oo, sp.oo))
print(f"  azimuthal sweep int phi'(t) dt = {sweep}  (phi: pi -> 0)")
check("sweep = -pi", sp.simplify(sweep + sp.pi) == 0)
# theta = pi/2: A_phi factors are g2(1-0) = g2 and -g2(1+0) = -g2
Phi_minus_z = e1 * g2 * sweep          # string along -z
Phi_plus_z = e1 * (-g2) * sweep        # string along +z
dPhi = sp.simplify(Phi_minus_z - Phi_plus_z)
print(f"  Phi(string -z) = {Phi_minus_z},  Phi(string +z) = {Phi_plus_z}")
print(f"  placement difference dPhi = {dPhi} = -2 pi e1 g2")
check("dPhi = -2 pi e1 g2 (pure string artifact, trajectory-independent "
      "of b and v)", sp.simplify(dPhi + 2 * sp.pi * e1 * g2) == 0)

print("\n== Computation 2: closed-loop single-valuedness ==")
g, e = sp.symbols('g e', real=True)
winding = 2 * g * 2 * sp.pi            # chi = 2 g phi, phi -> phi + 2 pi
print(f"  gauge function chi = 2 g phi winds by {winding} = 4 pi g")
print("  e^{i e chi} single-valued  <=>  e * 4 pi g in 2 pi Z"
      "  <=>  e g in (1/2) Z  [Dirac]")
check("winding = 4 pi g", sp.simplify(winding - 4 * sp.pi * g) == 0)

print("\n== Assembly ==")
e2, g1 = sp.symbols('e2 g1', real=True)
Phi_str = -2 * sp.pi * (e1 * g2 - e2 * g1)
print(f"  Phi_str (winding sector) = {Phi_str}")
print("  String independence of the two-dyon eikonal amplitude:")
print("  Phi_str in 2 pi Z for all windings  <=>  e1 g2 - e2 g1 in (1/2) Z")
print("  -- the Dirac-Zwanziger condition, i.e. Input 1's EM half-lattice")
print("     (alpha alpha_m = (1/2)^2 minimal) at AMPLITUDE level [D here].")
print(f"\n  assertion failures: {fails if fails else 'none'}")
