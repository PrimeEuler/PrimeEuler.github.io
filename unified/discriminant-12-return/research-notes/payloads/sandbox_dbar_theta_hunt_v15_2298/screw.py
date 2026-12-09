"""Suzuki screw function g(t) for zeta (arXiv:2606.09096, eq. (1.3), v2=v3)
and its second antiderivative G2 (G2'' = g, G2(0)=G2'(0)=0), for the FEM
assembly of A_a and the Dbar_{a,theta} characteristic function W.

g(t) = -4(e^{t/2}+e^{-t/2}-2)
       + sum_{n<=e^{|t|}} Lambda(n)/sqrt(n) * (|t| - log n)
       - (|t|/2)(psi(1/4) - log pi)
       - (1/4)[ Phi(1,2,1/4) - e^{-|t|/2} Phi(e^{-2|t|},2,1/4) ]     (t real, g even)

Two implementations:
  g_mp(t)   -- mpmath reference (arbitrary precision), direct from (1.3).
  G2_fast(t)-- numpy double precision, semi-analytic double antiderivative
               assembled piece by piece (see G2 docstring); validated against
               g_mp by numerical second differencing in validate_screw.py.
"""
import numpy as np
from mpmath import mp, mpf, lerchphi, zeta as hz, digamma, log as mlog, pi as mpi, exp as mexp

mp.dps = 40

PSI14 = digamma(mpf(1) / 4)            # psi(1/4) = -pi/2 - 3 log 2 - gamma
ZETA2_14 = hz(2, mpf(1) / 4)           # Phi(1,2,1/4) = zeta(2,1/4)

# von Mangoldt prime powers up to e^13 (enough for |t| <= 13)
def _prime_powers(tmax):
    import sympy as sp
    out = []
    N = int(np.exp(tmax)) + 2
    for p in sp.primerange(2, N):
        pk = p
        while pk <= np.exp(tmax):
            out.append((np.log(pk), sp.factorint(pk) and np.log(p)))  # (log n, log p)
            if pk > np.exp(tmax) / p:
                break
            pk *= p
    # Lambda(n) = log p for n = p^k
    return sorted(out)

_PP = _prime_powers(13.0)
PP_LOGS = np.array([x[0] for x in _PP])          # log n
PP_LAM = np.array([x[1] for x in _PP])           # Lambda(n) = log p
PP_W = PP_LAM / np.exp(0.5 * PP_LOGS)            # Lambda(n)/sqrt(n)


def g_mp(t):
    """Direct mpmath evaluation of (1.3). t real (uses |t|)."""
    t = mpf(t)
    at = abs(t)
    pole = -4 * (mexp(at / 2) + mexp(-at / 2) - 2)
    lin = -(at / 2) * (PSI14 - mlog(mpi))
    lerch = -(mpf(1) / 4) * (ZETA2_14 - mexp(-at / 2) * lerchphi(mexp(-2 * at), 2, mpf(1) / 4))
    s = mpf(0)
    for ln, lam in zip(PP_LOGS, PP_LAM):
        if ln < at:
            s += (lam / mexp(ln / 2)) * (at - ln)
    return pole + lin + lerch + s


def g_fast(t):
    """Vectorised double-precision g(t) (numpy array in/out), via the same
    decomposition; Lerch piece as its defining series (converges for t>0;
    at t=0 use the limit zeta(2,1/4) term only)."""
    t = np.abs(np.asarray(t, dtype=float))
    out = -4.0 * (np.exp(t / 2) + np.exp(-t / 2) - 2.0)
    out = out - (t / 2.0) * (float(PSI14) - np.log(np.pi))
    # Lerch: -(1/4)[ zeta(2,1/4) - e^{-t/2} sum_n (n+1/4)^{-2} e^{-2tn} ]
    n = np.arange(0, 400)
    a_n = (n + 0.25) ** -2
    # sum over n for each t: matrix (len(t), 400) may be big; chunk it
    ler = np.empty_like(t)
    tf = t.ravel()
    lf = np.empty(tf.shape)
    for i in range(0, tf.size, 512):
        tt = tf[i:i + 512]
        E = np.exp(-2.0 * np.outer(tt, n)) * np.exp(-tt / 2.0)[:, None]
        lf[i:i + 512] = E @ a_n
    ler = lf.reshape(t.shape)
    out = out - 0.25 * (float(ZETA2_14) - ler)
    # prime sum
    for ln, w in zip(PP_LOGS, PP_W):
        out = out + w * np.maximum(t - ln, 0.0)
    return out


def G2_ld(t):
    """G2 evaluated in 80-bit longdouble. Needed because the FEM element-pair
    integral rho_d = G2((d+1)h) - 2 G2(d h) + G2((d-1)h) suffers catastrophic
    cancellation in float64 for h <~ 1.25e-4 (empirically: float64 lambda_1
    at a=0.1 breaks between N=800 and N=1600; longdouble agrees with float64
    wherever float64 is healthy and stays stable under refinement)."""
    t = np.abs(np.asarray(t, dtype=np.longdouble))
    out = -16.0 * (np.exp(t / 2) + np.exp(-t / 2)) + 4.0 * t ** 2 + 32.0
    out = out - (np.longdouble(float(PSI14)) - np.log(np.longdouble(np.pi))) * t ** 3 / 12.0
    out = out - np.longdouble(float(ZETA2_14)) * t ** 2 / 8.0
    n = np.arange(0, 400, dtype=np.longdouble)
    c = 2.0 * n + 0.5
    coef = (n + 0.25) ** -2 / c ** 2
    E = np.exp(-np.outer(t, c))
    out = out + 0.25 * ((E - 1.0 + np.outer(t, c)) @ coef)
    for ln, w in zip(PP_LOGS, PP_W):
        d = np.maximum(t - np.longdouble(ln), 0.0)
        out = out + np.longdouble(w) * d ** 3 / 6.0
    return out


def G2_fast(t):
    """Second antiderivative of g with G2(0)=G2'(0)=0, t >= 0 (g even, so
    G2 is even). Piecewise, all with zero initial conditions:
      pole  -4(e^{t/2}+e^{-t/2}-2)      -> -16(e^{t/2}+e^{-t/2}) + 4 t^2 + 32
      lin   -(t/2)(psi(1/4)-log pi)    -> -(psi(1/4)-log pi) t^3 / 12
      const -(1/4) zeta(2,1/4)         -> -zeta(2,1/4) t^2 / 8
      lerch (1/4) sum_n (n+1/4)^{-2} e^{-(2n+1/2) t}
            -> (1/4) sum_n (n+1/4)^{-2} (e^{-ct} - 1 + c t)/c^2, c = 2n+1/2
      prime sum  w (t - log n)_+       -> w (t - log n)_+^3 / 6
    """
    t = np.abs(np.asarray(t, dtype=float))
    out = -16.0 * (np.exp(t / 2) + np.exp(-t / 2)) + 4.0 * t ** 2 + 32.0
    out = out - (float(PSI14) - np.log(np.pi)) * t ** 3 / 12.0
    out = out - float(ZETA2_14) * t ** 2 / 8.0
    n = np.arange(0, 400)
    c = 2.0 * n + 0.5
    coef = (n + 0.25) ** -2 / c ** 2
    tf = t.ravel()
    lf = np.empty(tf.shape)
    for i in range(0, tf.size, 512):
        tt = tf[i:i + 512]
        E = np.exp(-np.outer(tt, c))
        lf[i:i + 512] = (E - 1.0 + np.outer(tt, c)) @ coef
    out = out + 0.25 * lf.reshape(t.shape)
    for ln, w in zip(PP_LOGS, PP_W):
        d = np.maximum(t - ln, 0.0)
        out = out + w * d ** 3 / 6.0
    return out
