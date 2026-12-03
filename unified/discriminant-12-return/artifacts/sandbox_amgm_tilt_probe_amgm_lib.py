"""AM/GM spectrum-defect probe: library.

Convention: basis = ROWS of B (n x n). Lattice L = {z^T B}. Gram G = B B^T.
Eigenvalues lambda_i of G. det(L) = sqrt(det G) = |det B|.
Dual basis (tied): rows of B^{-T}; its Gram is G^{-1}, spectrum {1/lambda_i}.
"""
import numpy as np
from fractions import Fraction

# ---------------------------------------------------------------- defects

def d_spec_from_eigs(eigs):
    """D_spec = log(mean lam) - mean(log lam) >= 0."""
    eigs = np.asarray(eigs, dtype=float)
    return float(np.log(eigs.mean()) - np.log(eigs).mean())

def gram_eigs(B):
    """Eigenvalues of the Gram via SVD of B itself (NOT eigvalsh of B B^T):
    forming the Gram squares the condition number and destroys the small
    eigenvalues at n=256 for skewed bases (caught by the logdet check in the
    first driver run: eig-logdet 703.2 vs true 1038.1). Singular values of B
    are resolved to ~eps*sigma_max, so log lambda_i = 2 log sigma_i stays
    accurate orders of magnitude deeper."""
    sv = np.linalg.svd(B.astype(float), compute_uv=False)
    return sv ** 2

def gs_lengths_sq(B):
    """Squared Gram-Schmidt lengths of the rows of B, in order (modified GS)."""
    B = B.astype(float)
    n = B.shape[0]
    Q = B.copy()
    g = np.empty(n)
    for i in range(n):
        for j in range(i):
            mu = (Q[i] @ Q[j]) / g[j]
            Q[i] = Q[i] - mu * Q[j]
        g[i] = Q[i] @ Q[i]
    return g

def d_gs(B):
    g = gs_lengths_sq(B)
    return float(np.log(g.mean()) - np.log(g).mean()), g

def lll_log_potential(g):
    """log Phi, Phi = prod_i g_i^(n-i+1), g_i = ||b_i*||^2 (LLL-style potential)."""
    n = len(g)
    w = np.arange(n, 0, -1, dtype=float)  # n, n-1, ..., 1
    return float(np.sum(w * np.log(g)))

def measure(B):
    """All defect measures for one basis (float path)."""
    B = np.asarray(B)
    n = B.shape[0]
    ev = gram_eigs(B)
    ev = np.maximum(ev, 1e-300)
    dspec = d_spec_from_eigs(ev)
    dstar = d_spec_from_eigs(1.0 / ev)
    dgs, g = d_gs(B)
    logdet = 0.5 * float(np.log(ev).sum())          # log det(L)
    det_root = np.exp(logdet / n)                    # det(L)^{1/n} = GM(lam)^{1/2}
    b1 = float(np.sqrt((B[0].astype(float) ** 2).sum()))
    return dict(n=n, D_spec=dspec, D_star=dstar, D_gs=dgs,
                log_potential=lll_log_potential(g),
                logdet=logdet, det_root=float(det_root),
                b1_norm=b1, rhf=float(b1 / det_root),
                lam_min=float(ev.min()), lam_max=float(ev.max()))

# ---------------------------------------------------------------- fpylll

def fpylll_reduce(Bint):
    """LLL-reduce an integer basis (rows) with fpylll; returns object array
    of the SAME shape (m x n). NOTE (probe #2, 2026-12-02): the original
    version assumed a square basis and silently truncated a rectangular
    (n-1) x n projected basis to (n-1) x (n-1), corrupting projected
    shortest vectors; fixed here in the probe-#2 local copy only."""
    import os, sys
    sp = "/home/hatch/.local/lib/python3.12/site-packages"
    if sp not in sys.path:
        sys.path.insert(0, sp)
    from fpylll import IntegerMatrix, LLL
    m, n = Bint.shape
    M = IntegerMatrix.from_matrix([[int(x) for x in row] for row in Bint])
    LLL.reduction(M)
    return np.array([[int(M[i, j]) for j in range(n)] for i in range(m)],
                    dtype=object)

# ---------------------------------------------------------------- own float LLL

def float_lll(B, delta=0.99, eta=0.51):
    """Floating-point LLL on rows of B (float), incremental GSO updates.
    Swap-update formulas verified by derivation (see RESULTS notes)."""
    B = B.astype(float).copy()
    n = B.shape[0]
    Q = B.copy(); mu = np.zeros((n, n)); g = np.empty(n)
    for i in range(n):
        for j in range(i):
            mu[i, j] = (B[i] @ Q[j]) / g[j]
            Q[i] = Q[i] - mu[i, j] * Q[j]
        g[i] = Q[i] @ Q[i]
    k = 1
    while k < n:
        for j in range(k - 1, -1, -1):
            r = np.round(mu[k, j])
            if r != 0.0:
                B[k] = B[k] - r * B[j]
                for m in range(j):
                    mu[k, m] -= r * mu[j, m]
                mu[k, j] -= r
        if g[k] >= (delta - mu[k, k - 1] ** 2) * g[k - 1]:
            k += 1
        else:
            lam = mu[k, k - 1]
            Bnew = g[k] + lam * lam * g[k - 1]
            mu_new = lam * g[k - 1] / Bnew
            for i in range(k + 1, n):
                t = mu[i, k]
                mu[i, k] = mu[i, k - 1] - lam * t
                mu[i, k - 1] = t + mu_new * mu[i, k]
            for j in range(k - 1):
                mu[k - 1, j], mu[k, j] = mu[k, j], mu[k - 1, j]
            mu[k, k - 1] = mu_new
            g[k] = g[k - 1] * g[k] / Bnew
            g[k - 1] = Bnew
            B[[k - 1, k]] = B[[k, k - 1]]
            k = max(k - 1, 1)
    return B

# ---------------------------------------------------------------- exact checks

def exact_gso(Bint):
    """Exact Gram-Schmidt (Fractions) of integer rows. Returns (mu, g) as Fractions."""
    B = [[Fraction(int(x)) for x in row] for row in Bint]
    n = len(B)
    mu = [[Fraction(0)] * n for _ in range(n)]
    Q = [row[:] for row in B]
    g = [Fraction(0)] * n
    for i in range(n):
        for j in range(i):
            mu[i][j] = sum(B[i][t] * Q[j][t] for t in range(n)) / g[j]
            for t in range(n):
                Q[i][t] -= mu[i][j] * Q[j][t]
        g[i] = sum(x * x for x in Q[i])
    return mu, g

def exact_lll_check(Bint, delta=Fraction(99, 100), eta=Fraction(51, 100)):
    """Verify a basis is exactly LLL(delta, eta)-reduced. Returns dict of violations."""
    mu, g = exact_gso(Bint)
    n = len(g)
    size_viol = []
    for i in range(n):
        for j in range(i):
            if abs(mu[i][j]) > eta:
                size_viol.append((i, j, float(mu[i][j])))
    lov_viol = []
    for k in range(1, n):
        if g[k] < (delta - mu[k][k - 1] ** 2) * g[k - 1]:
            lov_viol.append((k, float(g[k] / g[k - 1])))
    return dict(size_violations=size_viol, lovasz_violations=lov_viol,
                g_exact=g)

def exact_lll(Bint, delta=Fraction(3, 4)):
    """Exact rational LLL (recompute GSO after each swap; small n only)."""
    from math import floor
    B = [[int(x) for x in row] for row in Bint]
    n = len(B)
    def swap_rows(i, j):
        B[i], B[j] = B[j], B[i]
    k = 1
    while k < n:
        mu, g = exact_gso(B)
        for j in range(k - 1, -1, -1):
            r = floor(mu[k][j] + Fraction(1, 2))
            if r != 0:
                B[k] = [B[k][t] - r * B[j][t] for t in range(n)]
                mu, g = exact_gso(B)
        if g[k] >= (delta - mu[k][k - 1] ** 2) * g[k - 1]:
            k += 1
        else:
            swap_rows(k - 1, k)
            k = max(k - 1, 1)
    return np.array(B, dtype=object)

# ---------------------------------------------------------------- constructors

def gaussian_int_basis(n, sigma, rng):
    return np.round(rng.normal(0.0, sigma, size=(n, n))).astype(np.int64)

def qary_basis(k, q, rng):
    """Primal q-ary basis, dim 2k, rows:
       [ qI_k   0  ]
       [ -A     I_k ] , A uniform in Z_q^{k x k}.
       Lattice = {(x, v) in Z^{2k} : x = -A^T v (mod q) componentwise via rows};
       det = q^k, det^{1/2k} = sqrt(q)."""
    A = rng.integers(0, q, size=(k, k)).astype(np.int64)
    B = np.zeros((2 * k, 2 * k), dtype=np.int64)
    B[:k, :k] = q * np.eye(k, dtype=np.int64)
    B[k:, :k] = -A
    B[k:, k:] = np.eye(k, dtype=np.int64)
    return B, A

def qary_dual_int_basis(k, q, A):
    """Integer matrix M with L* = (1/q) * row-lattice(M):
       M = [ I_k  A^T ; 0  q I_k ].  lambda_1(L*) = lambda_1(M-lat)/q."""
    M = np.zeros((2 * k, 2 * k), dtype=np.int64)
    M[:k, :k] = np.eye(k, dtype=np.int64)
    M[:k, k:] = A.T
    M[k:, k:] = q * np.eye(k, dtype=np.int64)
    return M

# ---------------------------------------------------------------- smoothing proxy

def smoothing_proxy(lam1_dual_hat, n, eps_exp=40):
    """eta = sqrt(ln(2n/eps)/pi) / lam1_dual_hat, eps = 2^-40."""
    import math
    return math.sqrt((math.log(2 * n) + eps_exp * math.log(2.0)) / math.pi) / lam1_dual_hat

def dual_lam1_qary(k, q, A):
    """lambda_1(L*) estimate for q-ary lattice: LLL-reduce M, min row norm / q."""
    M = qary_dual_int_basis(k, q, A)
    R = fpylll_reduce(M)
    norms = [float(np.sqrt(sum(float(x) ** 2 for x in row))) for row in R]
    return min(norms) / q

def dual_lam1_float(B):
    """lambda_1(L*) estimate for a general float basis: float-LLL the dual basis
    B^{-T} (rows), take min row norm. Proxy quality: float inverse + float LLL."""
    D = np.linalg.inv(B.astype(float)).T
    R = float_lll(D)
    norms = np.sqrt((R ** 2).sum(axis=1))
    return float(norms.min())

# ---------------------------------------------------------------- MP prediction

def mp_log_mean():
    """E[log x] for Marchenko-Pastur ratio 1 (eigenvalues of (1/n) X X^T),
    via the quarter-circle form: E[log x] = int_0^2 2 log t * (1/pi) sqrt(4-t^2) dt.
    Two independent quadratures; returns (value, |quad1-quad2|)."""
    from scipy.integrate import quad
    import math
    f = lambda t: 2.0 * math.log(t) * math.sqrt(max(4.0 - t * t, 0.0)) / math.pi
    v1, _ = quad(f, 0.0, 2.0, epsabs=1e-13, epsrel=1e-13, limit=400)
    # substitution t = 2 sin(theta): integrand (8/pi) log(2 sin th) cos^2 th
    g = lambda th: (8.0 / math.pi) * math.log(2.0 * math.sin(th)) * math.cos(th) ** 2
    v2, _ = quad(g, 0.0, math.pi / 2, epsabs=1e-13, epsrel=1e-13, limit=400)
    return v1, abs(v1 - v2)

def mp_dspec():
    """MP prediction for D_spec of a square Gaussian Gram: AM = E[x] = 1,
    D = log(1) - E[log x] = -E[log x]."""
    v, err = mp_log_mean()
    return -v, err
