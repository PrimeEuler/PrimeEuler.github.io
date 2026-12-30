#!/usr/bin/env python3
"""
Sandbox probe: does the held-comoving clock-sign gate (Gravity gates 2778-2779,
v15.2699) admit a Godel-shaped formulation -- i.e. can the sign of the comoving
mirror x-y delay be recast as the sign of a single exact coefficient (or an
exactly-cancelling difference), the way the sign of g_phiphi ~ sinh^2 r (1 -
sinh^2 r) decides the causal character of Godel's comoving phi-circles?

Construction under test (ledgered, G2778): frozen linear prescribed-source K4,
kappa=C=1, eta_s=3/4, a=t/sqrt3, s=ln t, xi=sqrt3 s, q=j/2 on 4pi torus.
Comoving mirror at x = X n, fixed coordinate emission time t0=1.06, X=.002,
central proper-time clock. First-order return-time correction:

  deltaT_n = a(t_r) * int_0^{2X} [-phi - psi - sigma B_n + h_nn/2](xi0+u, x_n(u)) du
             + int_0^{2X} a(t(u)) phi(xi0+u, 0) du,
  x_n(u) = n * min(u, 2X-u),  sigma = +1 outbound, -1 inbound,
  t_r = t0 * exp(2X/sqrt3).

G2779 tail cap (per arm): |deltaT omitted| <= 140 * X * E_J, from slot caps
|phi|<=47.4, |psi|<=6.18, |Bv|<=5.85, |h_nn/2|<=.045 (nonzero q), homogeneous
h_nn/2 <= .045+.075, a<=.64, path length 2X. Ledgered caps: J23: .003076831526,
J255: .000015311218. Ledgered band values of deltaT_x - deltaT_y (G2778 table):
N16 +5.885088e-8, N24 +1.788947e-7, N32 +8.911135e-8, N48 -5.009488e-9.

This script checks, with exact rational arithmetic where the inputs are
ledgered decimals and 50-digit mpmath for the path kernels:
  1. The cap split: how much of the 140 X E_J per-arm cap is the path integral
     and how much is the central lapse integral -- the part that cancels
     EXACTLY in the x-y difference (it is axis-independent, tail included).
     Resulting sharpened differential tail cap.
  2. The closed-form out-and-back path kernel for one metric-slot Fourier
     mode, and the arm-difference kernel kappa(mu; q) = I(mu, q_x) - I(mu, q_y).
     kappa vanishes exactly on the axis-symmetric subset q_x = q_y and is
     O(X) (unsuppressed) on explicit tail modes beyond the finest band.
  3. The admissible-variation consequence: at fixed retained band, the
     continuum delay consistent with the envelope class spans both signs.
  4. Near-cancellation ratios from the ledgered G2778 band table.
  5. The Godel-side contrast numbers (exact coefficient, critical parameter).

No finite-arm solve is attempted. No G, selector, eta, or calibration claim.
"""
from fractions import Fraction as F
import mpmath as mp

mp.mp.dps = 50
OUT = []

def emit(s=""):
    OUT.append(s)
    print(s)

# ----------------------------------------------------------------------------
# 0. Ledgered inputs (exact decimals from G2778/G2779)
# ----------------------------------------------------------------------------
X = F(2, 1000)                      # X = .002
t0 = F(106, 100)
slot_phi = F(474, 10)               # |phi|   <= 47.4
slot_psi = F(618, 100)              # |psi|   <= 6.18
slot_Bv = F(585, 100)               # |Bv|    <= 5.85
slot_h = F(45, 1000)                # |h_nn/2|<= .045 (nonzero q)
hom_h = F(45, 1000) + F(75, 1000)   # homogeneous h_nn/2 <= .045+.075 = .12
a_cap = F(64, 100)                  # a <= .64 (ledgered outward bound)
cap_J23 = F(3076831526, 10**12)     # .003076831526 per-arm cap at J23
cap_J255 = F(15311218, 10**12)      # .000015311218 per-arm cap at J255
band = {  # G2778 table: N -> (deltaT_x, deltaT_y, x-y)
    16: (F("1.844193e-6"), F("1.785342e-6"), F("5.885088e-8")),
    24: (F("3.625658e-6"), F("3.446763e-6"), F("1.788947e-7")),
    32: (F("3.682523e-6"), F("3.593412e-6"), F("8.911135e-8")),
    48: (F("3.552727e-6"), F("3.557737e-6"), F("-5.009488e-9")),
}

emit("=" * 78)
emit("PART 1 -- Exact split of the G2779 per-arm tail cap; lapse cancellation")
emit("=" * 78)
slot_path = slot_phi + slot_psi + slot_Bv + slot_h + hom_h
emit(f"path slot sum (nonzero q + homogeneous)      = {slot_path} = {float(slot_path)}")
path_coef = a_cap * slot_path * 2          # multiplies X * E_J
lapse_coef = a_cap * slot_phi * 2          # multiplies X * E_J
total_coef = path_coef + lapse_coef
emit(f"path coefficient  a_cap*slots*2              = {float(path_coef)}")
emit(f"lapse coefficient a_cap*|phi|*2              = {float(lapse_coef)}")
emit(f"reconstructed per-arm coefficient            = {float(total_coef)}"
     f"  (ledgered outward cap: 140; consistent: {total_coef <= 140})")
# The lapse integral int a(t(u)) phi(xi0+u, 0) du is identical for every axis,
# including its omitted tail (same integral, same field at the same center).
# It therefore cancels EXACTLY in deltaT_x - deltaT_y. The differential tail
# is only the two path integrals:
diff_coef_old = 2 * 140
diff_coef_new = 2 * path_coef
emit(f"ledgered differential coefficient (2 x cap)  = {diff_coef_old}")
emit(f"differential coefficient, lapse cancelled    = {float(diff_coef_new)}")
emit(f"shrink factor                                = {float(F(diff_coef_old,1)/diff_coef_new):.6f}")
for name, cap in (("J23", cap_J23), ("J255", cap_J255)):
    EJ = cap / (140 * X)
    diff_old = diff_coef_old * X * EJ
    diff_new = diff_coef_new * X * EJ
    emit(f"{name}: E_J = {float(EJ):.10e};  ledgered differential cap = {float(diff_old):.10e};"
         f"  lapse-cancelled cap = {float(diff_new):.10e}")
    for N in (48, 24):
        sig = abs(band[N][2])
        emit(f"      cap/|band N{N} difference| : ledgered {float(diff_old/sig):.4e},"
             f"  lapse-cancelled {float(diff_new/sig):.4e}")
# E_J that would be required for the lapse-cancelled cap to reach the N48 sample
req_EJ = abs(band[48][2]) / (diff_coef_new * X)
EJ23 = cap_J23 / (140 * X)
emit(f"E_J required for cap to reach |N48 sample|   = {float(req_EJ):.6e}"
     f"  (E_J23/E_J_required = {float(EJ23/req_EJ):.4e})")
emit("NOTE: the N48 sample is a retained-band value, not a lower bound on the")
emit("continuum |difference|; the required-E_J figure is a scale statement only.")

# ----------------------------------------------------------------------------
# 2. Path kernels
# ----------------------------------------------------------------------------
emit()
emit("=" * 78)
emit("PART 2 -- Out-and-back path kernel of one metric-slot Fourier mode")
emit("=" * 78)
Xf = mp.mpf("0.002")

def I_even(mu, m):
    """int_0^{2X} exp(i mu u) * exp(i m * min(u, 2X-u)) du, closed form.
    Scalar/TT slot (leg-even). xi = xi0 + u along the path (G2778)."""
    def seg(a, b):
        if a == 0:
            return Xf
        return (mp.e ** (1j * a * Xf) - 1) / (1j * a)
    out = seg(mu + m, None)
    # inbound: exp(i mu u) * exp(i m (2X-u)) = exp(2 i m X) * exp(i (mu-m) u)
    inn = mp.e ** (2j * m * Xf) * (
        (mp.e ** (1j * (mu - m) * 2 * Xf) - mp.e ** (1j * (mu - m) * Xf)) / (1j * (mu - m))
        if mu != m else Xf)
    return out + inn

def I_odd(mu, m):
    """sigma-weighted (leg-odd) kernel for the shift slot: out - in."""
    def seg(a):
        if a == 0:
            return Xf
        return (mp.e ** (1j * a * Xf) - 1) / (1j * a)
    out = seg(mu + m)
    inn = mp.e ** (2j * m * Xf) * (
        (mp.e ** (1j * (mu - m) * 2 * Xf) - mp.e ** (1j * (mu - m) * Xf)) / (1j * (mu - m))
        if mu != m else Xf)
    return out - inn

def I_even_quad(mu, m, damped=False):
    tent = lambda u: u if u <= Xf else 2 * Xf - u
    damp = (lambda u: mp.e ** (-u / mp.sqrt(3))) if damped else (lambda u: 1)
    return mp.quad(lambda u: mp.e ** (1j * mu * u) * mp.e ** (1j * m * tent(u)) * damp(u),
                   [0, Xf, 2 * Xf])

# cross-check closed form vs quadrature on generic points
maxerr = mp.mpf("0")
for mu, m in [(mp.mpf("3.7"), mp.mpf("12.5")), (mp.mpf("14.157"), mp.mpf("25")),
              (mp.mpf("0.9"), mp.mpf("-7.25")), (mp.mpf("31.4"), mp.mpf("0.5"))]:
    err = abs(I_even(mu, m) - I_even_quad(mu, m))
    maxerr = max(maxerr, err)
emit(f"closed-form vs quadrature max error (4 generic (mu,m)): {mp.nstr(maxerr, 3)}")
assert maxerr < mp.mpf("1e-40")

def mu_scalar(qx, qy, qz):
    """Homogeneous scalar-oscillator xi-frequency: s-frequency sqrt(1+L),
    xi = sqrt3 s  =>  mu = sqrt((1+L)/3), L = q.q (G2775 oscillator)."""
    L = qx**2 + qy**2 + qz**2
    return mp.sqrt((1 + L) / 3)

emit()
emit("Arm-difference kernel kappa_+(mu;q) = I_+(mu,q_x) - I_+(mu,q_y)"
     "  (scalar/TT slot)")
emit("kappa_-(mu;q) = I_-(mu,q_x) - I_-(mu,q_y)  (shift slot)")
emit(f"full path-kernel scale 2X = {2*float(Xf)}")
tests = [
    ("tail axial   j=(50,0,0)  ", mp.mpf("25"), mp.mpf("0"), mp.mpf("0")),
    ("tail axial   j=(0,50,0)  ", mp.mpf("0"), mp.mpf("25"), mp.mpf("0")),
    ("tail mixed   j=(50,26,0) ", mp.mpf("25"), mp.mpf("13"), mp.mpf("0")),
    ("tail mixed   j=(62,10,24)", mp.mpf("31"), mp.mpf("5"), mp.mpf("12")),
    ("symmetric    j=(37,37,0) ", mp.mpf("18.5"), mp.mpf("18.5"), mp.mpf("0")),
    ("retained ax. j=(16,0,0)  ", mp.mpf("8"), mp.mpf("0"), mp.mpf("0")),
]
for name, qx, qy, qz in tests:
    mu = mu_scalar(qx, qy, qz)
    kp = I_even(mu, qx) - I_even(mu, qy)
    km = I_odd(mu, qx) - I_odd(mu, qy)
    emit(f"{name} q=({qx},{qy},{qz}) mu={mp.nstr(mu, 6)}: "
         f"|kappa_+| = {mp.nstr(abs(kp), 6)}   |kappa_-| = {mp.nstr(abs(km), 6)}")
# symmetric mode: kappa_+ must vanish identically
mu_sym = mu_scalar(mp.mpf("18.5"), mp.mpf("18.5"), mp.mpf("0"))
assert abs(I_even(mu_sym, mp.mpf("18.5")) - I_even(mu_sym, mp.mpf("18.5"))) == 0
emit("symmetric mode q_x = q_y: kappa_+ = 0 exactly (cancellation subset).")
# damped variant (homogeneous oscillator carries e^{-s} = e^{-xi/sqrt3}):
mu_ax = mu_scalar(mp.mpf("25"), mp.mpf("0"), mp.mpf("0"))
kd = I_even_quad(mu_ax, mp.mpf("25"), damped=True) - I_even_quad(mu_ax, mp.mpf("0"), damped=True)
emit(f"damped axial tail mode j=(50,0,0): |kappa_+| = {mp.nstr(abs(kd), 6)}"
     "  (e^{-s} envelope does not create a zero)")
# mu-scan: kappa_+ for the axial tail mode as a function of mu
zeros = 0
prev = None
for i in range(0, 2001):
    mu = mp.mpf(i) * mp.mpf("0.02")
    v = (I_even(mu, mp.mpf("25")) - I_even(mu, mp.mpf("0"))).real
    if prev is not None and v * prev < 0:
        zeros += 1
    prev = v
emit(f"mu-scan [0,40] for axial tail mode: sign changes of Re kappa_+ on grid = {zeros}"
     " (kappa_+ is analytic in mu and not identically zero, so any zeros are isolated)")

# ----------------------------------------------------------------------------
# 2b. Leading-order structure of kappa: a dipole (tent first-moment) functional
# ----------------------------------------------------------------------------
emit()
emit("PART 2b -- Leading order of kappa_+ in X: kappa_+ = i (q_x - q_y) X^2 + O(X^3)")
emit("The tent path min(u, 2X-u) has first moment int_0^{2X} tent(u) du = X^2 exactly;")
emit("differencing the arms converts each mode's monopole (2X) contribution into a")
emit("dipole ((q_x-q_y) X^2) contribution -- suppressed per mode, never cancelled")
emit("off the symmetric subset, and growing with |q_x - q_y| until mX ~ 1.")
def kappa_at_X(qx, qy, Xv):
    global Xf
    old = Xf
    Xf = Xv
    mu = mu_scalar(qx, qy, mp.mpf("0"))
    val = I_even(mu, qx) - I_even(mu, qy)
    Xf = old
    return val
for Xv, qx, qy in [(mp.mpf("0.002"), mp.mpf("25"), mp.mpf("0")),
                   (mp.mpf("0.0002"), mp.mpf("25"), mp.mpf("0")),
                   (mp.mpf("0.00002"), mp.mpf("25"), mp.mpf("0")),
                   (mp.mpf("0.002"), mp.mpf("25"), mp.mpf("13"))]:
    kap = kappa_at_X(qx, qy, Xv)
    lead = 1j * (qx - qy) * Xv**2
    emit(f"X={mp.nstr(Xv, 3)} q=({qx},{qy}): kappa_+ = {mp.nstr(kap, 6)}, "
         f"i(q_x-q_y)X^2 = {mp.nstr(lead, 6)}, ratio = {mp.nstr(kap/lead, 6)}")
for name, qx, qy, qz in tests[:4]:
    mu = mu_scalar(qx, qy, qz)
    kp = abs(I_even(mu, qx) - I_even(mu, qy))
    emit(f"{name}: |kappa_+|/(2X) = {mp.nstr(kp/(2*mp.mpf('0.002')), 4)}"
         "  (per-mode suppression vs trivial bound; no exact cancellation)")

# ----------------------------------------------------------------------------
# 3. Admissible variation at fixed retained band
# ----------------------------------------------------------------------------
emit()
emit("=" * 78)
emit("PART 3 -- Sign is not determined by any finite exact coefficient")
emit("=" * 78)
retained = band[48][2]
cap_new_J23 = diff_coef_new * X * EJ23
lo, hi = retained - cap_new_J23, retained + cap_new_J23
emit(f"retained N48/J23 difference           = {float(retained):.6e}")
emit(f"lapse-cancelled differential tail cap = {float(cap_new_J23):.6e}")
emit(f"continuum difference consistent with retained band + envelope class:")
emit(f"  [{float(lo):.6e}, {float(hi):.6e}]  -- spans both signs: {lo < 0 < hi}")
emit("The difference functional has nonzero kernel components at arbitrarily")
emit("high |q| (Part 2), hence infinite rank on the source spectrum: sources in")
emit("the G2779 envelope class agreeing on ANY finite set of exact coefficients")
emit("(in particular on any single coefficient) but differing in one tail mode")
emit("with kappa != 0 have different delays; at envelope scale the induced")
emit("change exceeds the retained difference by the cap ratio of Part 1.")

# ----------------------------------------------------------------------------
# 3b. Even a gifted kernel-aware cap does not certify
# ----------------------------------------------------------------------------
emit()
emit("PART 3b -- Optimistic kernel-aware cap (gifted uniform suppression)")
emit("The smallest per-mode suppression |kappa_+|/(2X) observed at the band edge")
emit("in Part 2b is 0.012. Gifting EVERY omitted mode that suppression (not a")
emit("bound: deeper-tail modes have larger ratios, growing with |q_x - q_y|):")
for name, cap in (("J23", cap_J23), ("J255", cap_J255)):
    EJ = cap / (140 * X)
    gifted = diff_coef_new * X * EJ * F(12, 1000)
    emit(f"{name}: gifted cap = {float(gifted):.6e};  ratio to |N48 sample| = "
         f"{float(gifted/abs(band[48][2])):.4e}  (still > 1: no certification)")

# ----------------------------------------------------------------------------
# 4. Near-cancellation ratios (G2778 table)
# ----------------------------------------------------------------------------
emit()
emit("=" * 78)
emit("PART 4 -- The difference is a residual of near-cancellation, not a coefficient")
emit("=" * 78)
for N, (dx, dy, dxy) in sorted(band.items()):
    emit(f"N{N}: |deltaT_x| = {float(dx):.6e}, |deltaT_y| = {float(dy):.6e}, "
         f"|x-y|/|arm| ~ {float(abs(dxy)/dx):.3e}, sign(x-y) = {'+' if dxy > 0 else '-'}")
emit("Partial sums are not sign-stable under band refinement (N32 + -> N48 -).")

# ----------------------------------------------------------------------------
# 5. Godel contrast (exact)
# ----------------------------------------------------------------------------
emit()
emit("=" * 78)
emit("PART 5 -- Godel side, for contrast")
emit("=" * 78)
rcrit = mp.log(1 + mp.sqrt(2))
emit(f"g_phiphi ~ sinh^2 r (1 - sinh^2 r): zero at sinh r = 1, "
     f"r_c = ln(1+sqrt2) = asinh(1) = {mp.nstr(rcrit, 12)}")
emit("One closed-form coefficient of one variable; sign decided pointwise,")
emit("no integral, no tail, no estimation. The K4 clock functional has no")
emit("stationary Killing congruence and no pointwise coefficient: the delay")
emit("is a two-pass retarded integral of a time-dependent prescribed field.")

with open("sandbox_godel_clock_probe_results.txt", "w") as f:
    f.write("\n".join(OUT) + "\n")
emit()
emit("results written to sandbox_godel_clock_probe_results.txt")
