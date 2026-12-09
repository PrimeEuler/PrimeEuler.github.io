"""Screw functions for the character lane: L(s, chi_12), and the Dedekind
channel zeta_K = zeta * L(s, chi_12), following the project's exact
v13.258 formulas (Suzuki's Selberg-class screw function specialized).

chi_12: primitive even quadratic character mod 12 (chi = chi_{-3} chi_{-4}):
  chi(n) = +1 for n = 1, 11 (mod 12); -1 for n = 5, 7 (mod 12); 0 else.
  conductor q = 12, gamma parameter nu = 1/4 (same as zeta), NO pole term.

g_chi(t) = sum_n chi(n) Lambda(n) n^{-1/2} (t - log n)_+
           - (t/2)(psi(1/4) - log(pi/12))
           - (1/4)[ zeta(2,1/4) - e^{-t/2} Phi(e^{-2t}, 2, 1/4) ]   (t >= 0)

Cross-check identity (v13.258 sec.3-4): -g_chi(t) = Phi_12(t) =
A_12(t) - R_12(t) with
  A_12(t) = (t/2)[psi(1/4) + log(12/pi)]
            + (1/4)[ zeta(2,1/4) - e^{-t/2} Phi(e^{-2t},2,1/4) ].

g_K (Dedekind, v13.258 sec.7): pole term as zeta, ramp weights
b(n) = Lambda(n)(1 + chi(n)), linear coefficient and Lerch weight doubled:
  Phi_K(t) = 4(e^{t/2}+e^{-t/2}-2) - R_K(t)
             + t[psi(1/4) + log(sqrt(12)/pi)]
             + (1/2)[ zeta(2,1/4) - e^{-t/2} Phi(e^{-2t},2,1/4) ],
  g_K = -Phi_K.  Additivity (v13.258 sec.8): g_K = g_zeta + g_chi exactly.

Modes for the ramp: 'chi' (twisted), 'arch' (no ramp), 'abs' (|chi|:
signs removed, support kept), 'full' (zeta ramp, for reference).
"""
import numpy as np
from mpmath import mp, mpf, lerchphi, zeta as hz, digamma, log as mlog, pi as mpi, exp as mexp

mp.dps = 40

PSI14 = digamma(mpf(1) / 4)
ZETA2_14 = hz(2, mpf(1) / 4)


def chi12(n):
    r = n % 12
    if r in (1, 11):
        return 1
    if r in (5, 7):
        return -1
    return 0


def _prime_powers(tmax):
    import sympy as sp
    out = []
    N = int(np.exp(tmax)) + 2
    for p in sp.primerange(2, N):
        pk = p
        while pk <= np.exp(tmax):
            out.append((pk, np.log(pk), np.log(p)))
            if pk > np.exp(tmax) / p:
                break
            pk *= p
    return sorted(out, key=lambda z: z[1])


_PP = _prime_powers(13.0)
PP_N = np.array([x[0] for x in _PP])
PP_LOGS = np.array([x[1] for x in _PP])
PP_LAM = np.array([x[2] for x in _PP])
PP_W = PP_LAM / np.exp(0.5 * PP_LOGS)          # Lambda(n)/sqrt(n)
PP_CHI = np.array([chi12(int(n)) for n in PP_N], dtype=float)


def ramp_weights(mode):
    if mode == 'chi':
        return PP_W * PP_CHI
    if mode == 'abs':
        return PP_W * np.abs(PP_CHI)
    if mode == 'arch':
        return np.zeros_like(PP_W)
    if mode == 'full':
        return PP_W
    raise ValueError(mode)


def g_chi_mp(t, mode='chi'):
    """mpmath reference for g_chi (Lerch form). t >= 0."""
    t = mpf(t)
    lin = -(t / 2) * (PSI14 - mlog(mpi / 12))
    lerch = -(mpf(1) / 4) * (ZETA2_14 - mexp(-t / 2) * lerchphi(mexp(-2 * t), 2, mpf(1) / 4))
    w = ramp_weights(mode)
    s = mpf(0)
    for ln, wi in zip(PP_LOGS, w):
        if ln < t and wi != 0.0:
            s += mpf(float(wi)) * (t - mpf(float(ln)))
    return lin + lerch + s


def Phi12_v13258(t):
    """v13.258's Phi_12(t) = A_12(t) - R_12(t), evaluated independently
    (R_12 summed directly from the definition with chi values)."""
    t = mpf(t)
    A = (t / 2) * (PSI14 + mlog(mpf(12) / mpi)) \
        + (mpf(1) / 4) * (ZETA2_14 - mexp(-t / 2) * lerchphi(mexp(-2 * t), 2, mpf(1) / 4))
    R = mpf(0)
    for n, ln, lam in _PP:
        if ln < t:
            c = chi12(n)
            if c:
                R += c * mpf(float(lam)) / mexp(mpf(float(ln)) / 2) * (t - mpf(float(ln)))
    return A - R


def G2_chi_ld(t, mode='chi'):
    """Second antiderivative of g_chi in longdouble (G2(0)=G2'(0)=0).
    Pieces: linear -(psi(1/4)-log(pi/12)) t^3/12; const -zeta(2,1/4) t^2/8;
    Lerch series as in the zeta build; ramp atoms w (t-log n)_+^3 / 6.
    No pole piece."""
    t = np.abs(np.asarray(t, dtype=np.longdouble))
    out = -(np.longdouble(float(PSI14)) - np.log(np.longdouble(np.pi) / 12.0)) * t ** 3 / 12.0
    out = out - np.longdouble(float(ZETA2_14)) * t ** 2 / 8.0
    n = np.arange(0, 400, dtype=np.longdouble)
    c = 2.0 * n + 0.5
    coef = (n + 0.25) ** -2 / c ** 2
    E = np.exp(-np.outer(t, c))
    out = out + 0.25 * ((E - 1.0 + np.outer(t, c)) @ coef)
    w = ramp_weights(mode)
    for ln, wi in zip(PP_LOGS, w):
        if wi != 0.0:
            d = np.maximum(t - np.longdouble(ln), 0.0)
            out = out + np.longdouble(float(wi)) * d ** 3 / 6.0
    return out


def G2_K_ld(t):
    """Second antiderivative of g_K from v13.258 sec.7's OWN formula
    (not as a sum): g_K = -Phi_K:
      pole  -4(e^{t/2}+e^{-t/2}-2)            (as zeta)
      ramp  weights Lambda(n)(1+chi(n))/sqrt(n)
      Phi_K linear  +t[psi(1/4)+log(sqrt(12)/pi)]  ->  g_K linear -t[...]
      Phi_K Lerch weight 1/2                  ->  g_K Lerch weight -1/2
    """
    t = np.abs(np.asarray(t, dtype=np.longdouble))
    out = -16.0 * (np.exp(t / 2) + np.exp(-t / 2)) + 4.0 * t ** 2 + 32.0
    # g_K linear term: -L t with L = psi(1/4) + log(sqrt(12)/pi) (from
    # -Phi_K); G2 piece of c*t is c t^3/6.
    L = np.longdouble(float(PSI14)) + np.log(np.sqrt(np.longdouble(12.0)) / np.longdouble(np.pi))
    out = out - L * t ** 3 / 6.0
    out = out - np.longdouble(float(ZETA2_14)) * t ** 2 / 4.0   # Lerch weight 1/2: const piece -(1/2)zeta * t^2/2
    n = np.arange(0, 400, dtype=np.longdouble)
    c = 2.0 * n + 0.5
    coef = (n + 0.25) ** -2 / c ** 2
    E = np.exp(-np.outer(t, c))
    out = out + 0.5 * ((E - 1.0 + np.outer(t, c)) @ coef)
    w = PP_W * (1.0 + PP_CHI)
    for ln, wi in zip(PP_LOGS, w):
        if wi != 0.0:
            d = np.maximum(t - np.longdouble(ln), 0.0)
            out = out + np.longdouble(float(wi)) * d ** 3 / 6.0
    return out
