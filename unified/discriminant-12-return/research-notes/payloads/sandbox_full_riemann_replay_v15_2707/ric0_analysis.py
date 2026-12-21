"""Ric0perp analysis at t=1.06 (N=48): is the transverse momentum
channel difference a Bv discrepancy or a frame term?
Checks:
 (1) my Bv (time integral of bp) vs G2775's algebraic constraint
     Bv = [4 v_s/sqrt3 + 18 F_perp/t^2] / (4 + 3 k^2), mode-wise;
 (2) least-squares fit of my Ric0perp against candidate structures.
"""
import sys
import numpy as np

sys.path.insert(0, '.')
from full_riemann import Modes, Source, State, SQ3, bv_integral
from run_reconstruction import build_t

t = 1.06
modes = Modes(48)
src = Source(modes)
R = build_t(modes, src, t, 8)
pot, st, ch = R['pot'], R['st'], R['ch']
act = modes.active
k = modes.k
n = modes.n

# (1) Bv algebraic constraint check
Fg = pot['sd']['F']
Fn = np.einsum('i...,i...->...', n, Fg)
Fp = Fg - n * Fn
vs = st['vs']
Bv_alg = (4 * vs / SQ3 + 18 * Fp / t ** 2) / (4 + 3 * modes.k2)
Bv_mine = R['Bv_grid']
num = np.max(np.abs(Bv_mine[:, act] - Bv_alg[:, act]))
den = np.max(np.abs(Bv_alg[:, act]))
print(f"Bv: integral vs G2775 algebraic constraint: "
      f"max abs dev = {num:.3e} (scale {den:.3e}, rel {num/den:.3e})")

# (2) Ric0perp structure fit on flattened active modes
Q = R['Q']
kk = k[act]
nn = Q / kk[:, None]
Ric0i = ch['Ric0i']
Ric0n = np.sum(Ric0i * nn, axis=1)
Ric0p = Ric0i - Ric0n[:, None] * nn
Bv_f = np.stack([Bv_mine[i][act] for i in range(3)], axis=-1)
Fp_f = np.stack([Fp[i][act] for i in range(3)], axis=-1)
vs_f = np.stack([vs[i][act] for i in range(3)], axis=-1)
vsn = np.sum(vs_f * nn, axis=1)
vsp = vs_f - vsn[:, None] * nn
bp_f = np.stack([pot['bp'][i][act] for i in range(3)], axis=-1)
cands = {
    'Bv/t^2': Bv_f / t ** 2,
    'k^2 Bv/t^2': (kk ** 2)[:, None] * Bv_f / t ** 2,
    'Fperp/t^4': Fp_f / t ** 4,
    'v_s_perp/t^2': vsp / t ** 2,
    'bp/t': bp_f / t,
    'k^2 bp/t': (kk ** 2)[:, None] * bp_f / t,
}
names = list(cands)
A = np.stack([cands[nm].ravel() for nm in names], axis=1)
y = Ric0p.ravel()
coef, *_ = np.linalg.lstsq(A, y, rcond=None)
resid = y - A @ coef
print("Ric0perp least squares over candidate structures:")
for nm, c in zip(names, coef):
    print(f"   {nm:16s} {c.real:+.6f} {c.imag:+.6f}j")
print(f"   residual max = {np.max(np.abs(resid)):.3e}   "
      f"|Ric0perp| max = {np.max(np.abs(y)):.3e}")
# single-term check of the G2775 first form
ref = -1.5 * (kk ** 2)[:, None] * Bv_f / t ** 2
print(f"G2775 form -(3/2)k^2 Bv/t^2 alone: max dev = "
      f"{np.max(np.abs(Ric0p - ref)):.3e} (rel "
      f"{np.max(np.abs(Ric0p - ref))/np.max(np.abs(ref)):.3e})")
# what if their Bv is the algebraic one with opposite sign convention?
ref2 = -1.5 * (kk ** 2)[:, None] * (-Bv_f) / t ** 2
print(f"with -Bv: max dev = {np.max(np.abs(Ric0p - ref2)):.3e}")
