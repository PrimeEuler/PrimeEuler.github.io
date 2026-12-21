"""Sandbox independent reconstruction of the FULL frozen normal-tetrad
Riemann tensor for the linear prescribed-source K4 model
(kappa=C=1, eta_s=3/4, a=t/sqrt3, s=log t, q=j/2 on the 4pi torus).

INDEPENDENCE: this code does NOT use Gravity's screened-Weyl identity
(G2684: Wbar = C_loc + R1 + R2 + R3).  It rebuilds the metric
potentials (phi, psi, shift Bv, TT h, homogeneous shear sh) from the
original scalar/vector/TT oscillator system and constraint
reconstruction (the v15.2541/2542/2667 system), then contracts the
linearized Riemann tensor from the potentials with the generic
second-derivative formula, converts to the physical normal frame
(a^-2, G2667 convention), and extracts ALL channels: electric
E_ij = R_0i0j, magnetic M_ik = -eps_iab R_ab0k/2, spatial double dual
H_ij = eps_ikl eps_jmn R_klmn / 4, full Ricci, scalar curvature, and
the Weyl split A = W + P/2, B = W - P/2 of G2753.

Conventions: signature (-+++); conformal metric
  ds_conf^2 = -(1+2 phi) dxi^2 - 2 Bv_i dxi dx^i
              + [(1-2 psi) delta_ij + h_ij + 2 sh_i delta_ij] dx^i dx^j,
xi = sqrt(3) s (conformal time), sh_i the homogeneous (q=0) diagonal
shear.  Physical metric g = a^2 g_conf, a = t/sqrt(3).
Fourier: field(x) = sum_j chat_j exp(i q.x), q = j/2, torus side 4pi,
chat = (4pi)^-3 int field exp(-i q.x) dx.
Initial data (frozen): E0 = .1 (d_y chi, -d_x chi, 0), B0 = 0,
chi = f(x) f(y/2) f(z), f(u) = (1-u^2)^3 on |u|<1.
Analytic transform: int_{-1}^1 (1-u^2)^3 exp(-iku) du = 96 j_3(k)/k^3.
"""
import numpy as np
from numpy.polynomial.legendre import leggauss
from scipy.special import spherical_jn
import json, sys, time

SQ3 = np.sqrt(3.0)

# ---------------------------------------------------------------- modes
class Modes:
    def __init__(self, N):
        self.N = N
        # integer modes; rint guards against fftfreq float error
        # (e.g. 7 stored as 6.999999999999999, which astype(int) would
        # truncate to 6 and collide in the padded-grid placement).
        j = np.rint(np.fft.fftfreq(N) * N).astype(int)
        self.j = j
        q = [j / 2.0] * 3
        self.q = np.array(np.meshgrid(q[0], q[1], q[2], indexing='ij'))
        self.k2 = np.sum(self.q * self.q, axis=0)
        self.k = np.sqrt(self.k2)
        self.safe = np.where(self.k2 > 0, self.k2, 1.0)
        self.n = self.q / np.sqrt(self.safe)
        self.n[:, self.k2 == 0] = 0.0
        self.active = self.k2 > 0

    def F1(self, k):
        """int_{-1}^1 (1-u^2)^3 e^{-iku} du = 96 j_3(k)/k^3 (limit 96/105).
        The ratio j_3(k)/k^3 is even in k; scipy 1.11.4 spherical_jn
        returns NaN for negative arguments, so evaluate at |k|."""
        ak = np.abs(k)
        out = np.full_like(ak, 96.0 / 105.0)
        nz = ak > 1e-12
        out[nz] = 96.0 * spherical_jn(3, ak[nz]) / ak[nz] ** 3
        return out

    def initial_E(self):
        """Analytic Fourier coefficients of E0 (complex arrays, 3 x grid)."""
        qx, qy, qz = self.q[0], self.q[1], self.q[2]
        chi = (self.F1(qx) * 2.0 * self.F1(2.0 * qy) * self.F1(qz)
               / (4.0 * np.pi) ** 3)
        E0 = 0.1j * np.array([qy * chi, -qx * chi, np.zeros_like(chi)])
        E0[:, ~self.active] = 0.0
        return E0


def stf(A):
    """Trace-free part over the last axis pair of a (...,3,3) array."""
    tr = np.trace(A, axis1=-2, axis2=-1)
    return A - (tr / 3.0)[..., None, None] * np.eye(3)


def stf_grid(A):
    """Trace-free part over the first axis pair of a (3,3,...) array."""
    tr = np.trace(A, axis1=0, axis2=1)
    eye = np.eye(3).reshape((3, 3) + (1,) * (A.ndim - 2))
    trb = (tr / 3.0).reshape((1, 1) + tr.shape)
    return A - trb * eye


# ------------------------------------------------------- Maxwell source
class Source:
    """Exact mode-propagator Maxwell fields; stress/momentum coefficients
    by dealiased (2N) real-space products.  All arrays are Fourier
    coefficients on the Modes grid."""

    def __init__(self, modes):
        self.m = modes
        self.E0 = modes.initial_E()
        self.curl0 = 1j * np.cross(modes.q, self.E0, axis=0)  # coeff of curl E0

    def EB_coeffs(self, s):
        m = self.m
        xi = SQ3 * s
        cos = np.cos(m.k * xi)
        sn = np.divide(np.sin(m.k * xi), m.k, out=np.zeros_like(m.k),
                       where=m.k > 0)
        E = self.E0 * cos
        B = -self.curl0 * sn
        return E, B

    def _to_real(self, C):
        """Coefficients (grid N) -> values on the 2N padded grid."""
        N = self.m.N
        M = 2 * N
        big = np.zeros((M, M, M), dtype=complex)
        idx = (self.m.j.astype(int)) % M
        big[np.ix_(idx, idx, idx)] = C
        return (M ** 3) * np.fft.ifftn(big)

    def _to_coeff(self, X):
        """Values on 2N grid -> coefficients truncated to the N grid."""
        N = self.m.N
        M = 2 * N
        C = np.fft.fftn(X) / (M ** 3)
        idx = (self.m.j.astype(int)) % M
        return C[np.ix_(idx, idx, idx)]

    def stress(self, s, endpoint=False):
        """Return dict of coefficient arrays: r, T (3,3), F (3) or None.
        Cache is size-bounded (24 entries): each entry holds ~55 MB of
        grids at N=64, and an unbounded cache OOM-killed the first
        production attempt (2026-12-21).  Eviction is oldest-first;
        results are deterministic, so eviction changes no values."""
        key = (round(float(s), 12), endpoint)
        if not hasattr(self, '_cache'):
            self._cache = {}
        if key in self._cache:
            return self._cache[key]
        out = self._stress_impl(s, endpoint)
        self._cache[key] = out
        while len(self._cache) > 24:
            self._cache.pop(next(iter(self._cache)))
        return out

    def _stress_impl(self, s, endpoint=False):
        E, B = self.EB_coeffs(s)
        Er = [self._to_real(E[i]) for i in range(3)]
        Br = [self._to_real(B[i]) for i in range(3)]
        T = np.empty((3, 3) + E.shape[1:], dtype=complex)
        dens = np.zeros_like(E[0])
        for i in range(3):
            for j in range(3):
                T[i, j] = -self._to_coeff(Er[i] * Er[j] + Br[i] * Br[j])
            dens = dens + self._to_coeff(Er[i] * Er[i] + Br[i] * Br[i])
        r = dens / 2.0
        for i in range(3):
            T[i, i] = T[i, i] + r
        F = None
        if endpoint:
            F = np.array([
                self._to_coeff(Er[(i + 1) % 3] * Br[(i + 2) % 3]
                               - Er[(i + 2) % 3] * Br[(i + 1) % 3])
                for i in range(3)])
        return dict(r=r, T=T, F=F)


# ------------------------------------------------------------- SVT state
def svt_decomp(m, S):
    """Decompose a symmetric-tensor coefficient array S (3,3,grid) into
    scalar amplitude beta (S_L = beta * (nn - I/3)), vector tensor
    (sym n x tp form), TT tensor, and the q=0 mean tensor."""
    n = m.n
    Snn = np.einsum('i...,j...,ij...->...', n, n, S)
    beta = 1.5 * Snn - 0.5 * np.trace(S, axis1=0, axis2=1)
    # beta here: S_L amplitude with S_L = beta*(nn-I/3); check:
    # n.S_L.n = beta*(2/3) -> beta = (3/2) n.S.n for the STF part; using
    # Snn above is n.S.n of the FULL S; STF part n.S_stf.n = Snn - tr/3,
    # so amplitude = (3/2)(Snn - tr/3) = 1.5*Snn - 0.5*tr.  (as coded)
    Tn = np.einsum('ij...,j...->i...', S, n)
    tp = Tn - n * Snn                       # transverse vector (coeff)
    # vector tensor part of S: sym(n x w) with w chosen so its Tn = tp:
    # sym(n x w) has (sym n w).n = (w + n (n.w))/2 = w/2 for w.n=0.
    w = 2.0 * tp
    V = 0.5 * (np.einsum('i...,j...->ij...', n, w)
               + np.einsum('i...,j...->ij...', w, n))
    sn = np.einsum('i...,j...->ij...', n, n) - np.eye(3)[:, :, None, None, None] / 3.0
    L = beta * sn
    TT = S - L - V
    TT = 0.5 * (TT + np.swapaxes(TT, 0, 1))
    mean = np.zeros((3, 3), dtype=complex)
    z = tuple([0] * 3)  # placeholder, q=0 handled by caller via grid index
    return dict(beta=beta, tp=tp, TT=TT, L=L, V=V, Snn=Snn)


def q0_index(m):
    """Grid index tuple of the q=0 mode (j=0 sits at position 0 in
    fftfreq ordering)."""
    return (0, 0, 0)


class State:
    """Accumulated SVT oscillator state at log-time s (zero initial data),
    following the v15.2541/2667/2669 system:
      P_ss + 2 P_s + (2+k^2) P   = e^{-2s} 9 (3 Tnn - r)/(2 k^2)
      v_ss + 2 v_s + (2+3k^2/2) v = e^{-2s} (-18 i) tp / |k|
      h_ss + 2 h_s + (2+3k^2) h   = e^{-2s} 18 tt
      sh_ss + 2 sh_s + 2 sh       = e^{-2s} 9 Pi_mean
    and the U (strain) system of G2671/G2684:
      U_ss + 2 U_s + (2+A) U = -18 e^{-2s} S,  A eigenvalues k^2 (scalar,
      x1), 3k^2/2 (vector), 3k^2 (TT), 0 (mean).
    Retarded kernels g(d) = e^{-d} sin(w d)/w, w = sqrt(lam-1)."""

    def __init__(self, modes, src, m_gl=16):
        self.m = modes
        self.src = src
        self.m_gl = m_gl

    def _accumulate(self, s, force_fn, omegas):
        """Generic Duhamel accumulation.  force_fn(u, srcdict) returns a
        list of force arrays matching omegas.  Returns (y, ys) lists."""
        m = self.m
        nodes, weights = leggauss(self.m_gl)
        ys = None
        yds = None
        for u, w in zip((nodes + 1) * s / 2, weights * s / 2):
            sd = self.src.stress(u)
            forces = force_fn(u, sd)
            d = s - u
            fac = w * np.exp(-d - 2 * u)
            if ys is None:
                ys = [np.zeros_like(f, dtype=complex) for f in forces]
                yds = [np.zeros_like(f, dtype=complex) for f in forces]
            for i, (om, F) in enumerate(zip(omegas, forces)):
                g = np.divide(np.sin(om * d), om, out=np.zeros_like(om),
                              where=om > 0)
                ys[i] = ys[i] + fac * g * F
                yds[i] = yds[i] + fac * (np.cos(om * d) - g) * F
        return ys, yds

    def run(self, s):
        m = self.m
        k2, k = m.k2, m.k
        safe = m.safe
        dec_cache = {}

        def dec(sd):
            key = id(sd)
            if key not in dec_cache:
                # keep a reference to sd itself in the cache value:
                # an evicted/GC'd stress dict's id() can otherwise be
                # reused by a different time's dict (defect found
                # 2026-12-21 while chasing a spurious M(center)).
                dec_cache[key] = (sd, svt_decomp(m, stf_grid(sd["T"])))
            return dec_cache[key][1]

        # ---- potentials state (P, v, h) + mean shear
        def force_pot(u, sd):
            dc = dec(sd)
            tn = np.einsum('i...,j...,ij...->...', m.n, m.n, sd['T'])
            FP = 9.0 * (3.0 * tn - sd['r']) / (2.0 * safe)
            FP[~m.active] = 0.0
            Fv = -18j * dc['tp'] / np.sqrt(safe)
            Fv[:, ~m.active] = 0.0
            Fh = 18.0 * dc['TT']
            return [FP, Fv, Fh]

        omegas = [np.sqrt(1 + k2), np.sqrt(1 + 1.5 * k2), np.sqrt(1 + 3 * k2)]
        (P, v, h), (Ps, vs, hs) = self._accumulate(s, force_pot, omegas)
        P[~m.active] = 0.0; Ps[~m.active] = 0.0
        v[:, ~m.active] = 0.0; vs[:, ~m.active] = 0.0

        # ---- mean (q=0) shear: scalar ODE per diagonal component of the
        # mean STF stress (off-diagonals vanish by the bump symmetries;
        # asserted in the driver).
        z = q0_index(m)
        nodes, weights = leggauss(self.m_gl)
        sh = np.zeros(3, dtype=complex)
        shs = np.zeros(3, dtype=complex)
        for u, w in zip((nodes + 1) * s / 2, weights * s / 2):
            sd = self.src.stress(u)
            Pi = stf(sd['T'][:, :, z[0], z[1], z[2]].reshape(3, 3) if False
                     else np.array([[sd['T'][i, j][z] for j in range(3)]
                                    for i in range(3)]))
            d = s - u
            fac = w * np.exp(-d - 2 * u)
            g = np.sin(d)  # omega = 1: sin(w d)/w with w=1
            sh = sh + fac * g * 9.0 * np.array([Pi[i, i] for i in range(3)])
            shs = shs + fac * (np.cos(d) - g) * 9.0 * np.array(
                [Pi[i, i] for i in range(3)])

        # ---- U strain state (sector amplitudes)
        def force_U(u, sd):
            dc = dec(sd)
            return [dc['beta'], dc['V'], dc['TT']]

        (Ub, Uv, Utt), (Ubs, Uvs, Utts) = self._accumulate(
            s, force_U, omegas)
        # U forces carry the -18 factor:
        Ub, Ubs = -18.0 * Ub, -18.0 * Ubs
        Uv, Uvs = -18.0 * Uv, -18.0 * Uvs
        Utt, Utts = -18.0 * Utt, -18.0 * Utts
        # mean U: omega=1 kernel on mean STF stress
        Um = np.zeros((3, 3), dtype=complex)
        Ums = np.zeros((3, 3), dtype=complex)
        for u, w in zip((nodes + 1) * s / 2, weights * s / 2):
            sd = self.src.stress(u)
            Pi = np.array([[sd['T'][i, j][z] for j in range(3)]
                           for i in range(3)])
            Pi = stf(Pi)
            d = s - u
            fac = w * np.exp(-d - 2 * u)
            g = np.sin(d)
            Um = Um + fac * g * (-18.0) * Pi
            Ums = Ums + fac * (np.cos(d) - g) * (-18.0) * Pi
        sn = (np.einsum('i...,j...->ij...', m.n, m.n)
              - np.eye(3)[:, :, None, None, None] / 3.0)
        U = Ub * sn + Uv + Utt
        Us = Ubs * sn + Uvs + Utts
        U[:, :, z[0], z[1], z[2]] += Um
        Us[:, :, z[0], z[1], z[2]] += Ums

        out = dict(P=P, Ps=Ps, v=v, vs=vs, h=h, hs=hs, sh=sh, shs=shs,
                   U=U, Us=Us)
        return out

    # ------------------------------------------------ potentials at time s
    def potentials(self, s, st=None):
        """Metric potentials and xi-derivative combinations at time s,
        following the cone2667 reconstruction formulas (the original
        SVT constraint system), NOT the G2684 combined identity."""
        m = self.m
        t = np.exp(s)
        if st is None:
            st = self.run(s)
        sd = self.src.stress(s, endpoint=True)
        r, T, F = sd['r'], sd['T'], sd['F']
        k2, k, n, safe = m.k2, m.k, m.n, m.safe
        tn = np.einsum('i...,j...,ij...->...', n, n, T)
        dc = svt_decomp(m, stf_grid(T))
        tp = dc['tp']
        Fn = np.einsum('i...,i...->...', n, F)
        Fp = F - n * Fn
        P, Ps, v, vs, h, hs = st['P'], st['Ps'], st['v'], st['vs'], st['h'], st['hs']
        Pdd = (-3 * Ps - (2 + k2) * P
               + 9.0 * (3 * tn - r) / (2 * safe * t * t)) / t ** 2
        Vdd = (-3 * vs - (2 + 1.5 * k2) * v
               - 18j * tp / (np.sqrt(safe) * t * t)) / t ** 2
        Hdd = (-3 * hs - (2 + 3 * k2) * h + 18.0 * dc['TT'] / t ** 2) / t ** 2
        z = q0_index(m)
        Pi = stf(np.array([[T[i, j][z] for j in range(3)] for i in range(3)]))
        sh, shs = st['sh'], st['shs']
        shdd = (-3 * shs - 2 * sh + 9.0 * np.array([Pi[i, i] for i in range(3)]) / t ** 2) / t ** 2
        jb = -1j * SQ3 * k * Fn / t
        jbd = (-3 * k2 * tn + 1j * SQ3 * k * Fn) / t ** 2
        phi = ((t * t * Pdd + 2 * Ps) / 3 - 3 * r / t ** 2
               - 3 * jbd / (2 * safe)) / (1 + k2)
        psi = ((k2 * P - Ps) / 3 - 3 * r / (2 * t ** 2)
               + 3 * jb / (2 * safe * t)) / (1 + k2)
        phi[~m.active] = 0.0
        psi[~m.active] = 0.0
        Fpd = -1j * SQ3 * k * tp / t
        Bvd = (4 * (vs / t + t * Vdd) / SQ3
               + 18 * (Fpd / t ** 2 - 2 * Fp / t ** 3)) / (4 + 3 * k2)
        bp = t / SQ3 * Bvd
        bp[:, ~m.active] = 0.0
        hp = (t * t * Hdd + hs) / 3.0        # h_xixi
        shp = (t * t * shdd + shs) / 3.0     # sh_xixi (diagonal)
        return dict(phi=phi, psi=psi, bp=bp, hp=hp, shp=shp,
                    h=h, hs=hs, sh=sh, shs=shs, st=st, sd=sd)


# ------------------------------------------------------- point evaluation
def _phase(m, x):
    return np.exp(1j * (m.q[0] * x[0] + m.q[1] * x[1] + m.q[2] * x[2]))


def sum_at(m, arr, x, fac=None):
    """Sum coefficient array over modes at point x (optional extra
    per-mode factor array)."""
    ph = _phase(m, x)
    if fac is not None:
        ph = ph * fac
    return np.sum(arr * ph)


def sum_mat_at(m, arr, x, fac=None):
    """arr shape (3,3,grid...) -> (3,3) value at x."""
    ph = _phase(m, x)
    if fac is not None:
        ph = ph * fac
    return np.einsum('ij..., ...->ij', arr, ph)


def sum_vec_at(m, arr, x, fac=None):
    ph = _phase(m, x)
    if fac is not None:
        ph = ph * fac
    return np.einsum('i..., ...->i', arr, ph)


FD5_1 = np.array([1.0, -8.0, 0.0, 8.0, -1.0]) / 12.0     # first deriv
FD5_2 = np.array([-1.0, 16.0, -30.0, 16.0, -1.0]) / 12.0  # second deriv


class PointEval:
    """Full Riemann at one (s, x) from the reconstructed potentials.
    Uses a 5-point stencil in s for the algebraic potentials'
    derivatives (phi, psi, bp); state derivatives (hs, shs, ODE
    second derivatives) are exact."""

    def __init__(self, modes, src, m_gl=16, ds=2e-3):
        self.m = modes
        self.src = src
        self.calc = State(modes, src, m_gl=m_gl)
        self.ds = ds

    def potentials_stencil(self, s):
        pots = []
        for off in (-2, -1, 0, 1, 2):
            ss = s + off * self.ds
            st = self.calc.run(ss)
            pots.append(self.calc.potentials(ss, st))
        return pots

    def _fd(self, vals, order):
        """vals: list of 5 arrays/values at stencil points."""
        if order == 1:
            c = FD5_1 / self.ds
        else:
            c = FD5_2 / self.ds ** 2
        out = 0.0
        for ci, v in zip(c, vals):
            out = out + ci * v
        return out

    def evaluate(self, s, x, bv=None):
        m = self.m
        t = np.exp(s)
        a = t / SQ3
        pots = self.potentials_stencil(s)
        ctr = pots[2]
        st, sd = ctr['st'], ctr['sd']

        def S(arr, fac=None):
            return sum_at(m, arr, x, fac)

        def Sv(arr, fac=None):
            return sum_vec_at(m, arr, x, fac)

        def Sm(arr, fac=None):
            return sum_mat_at(m, arr, x, fac)

        # --- summed potential values and s-derivatives at x
        phi = S(ctr['phi'])
        phi_s = self._fd([S(p['phi']) for p in pots], 1)
        phi_ss = self._fd([S(p['phi']) for p in pots], 2)
        psi = S(ctr['psi'])
        psi_s = self._fd([S(p['psi']) for p in pots], 1)
        psi_ss = self._fd([S(p['psi']) for p in pots], 2)
        bp = Sv(ctr['bp'])
        bp_s = self._fd([Sv(p['bp']) for p in pots], 1)
        h = Sm(ctr['h'])
        hs = Sm(st['hs'])
        hp = Sm(ctr['hp'])                    # h_xixi summed
        sh = np.array(ctr['sh'], dtype=complex)
        shs = np.array(st['shs'], dtype=complex)
        shp = np.array(ctr['shp'], dtype=complex)
        if bv is None:
            Bv = np.zeros(3, dtype=complex)
        else:
            Bv = Sv(bv)
        # spatial derivative factors
        qi = [1j * m.q[i] for i in range(3)]
        qq = [[-m.q[i] * m.q[j] for j in range(3)] for i in range(3)]

        # --- build h_munu derivative tensors (indices 0=xi,1..3)
        def hij(phi_v, psi_v, h_v, sh_v):
            M = -2 * psi_v * np.eye(3, dtype=complex) + h_v
            for i in range(3):
                M[i, i] += 2 * sh_v[i]
            return M

        H = np.zeros((4, 4), dtype=complex)          # h values
        H[0, 0] = -2 * phi
        H[0, 1:] = H[1:, 0] = -Bv
        H[1:, 1:] = hij(phi, psi, h, sh)
        Hxi = np.zeros((4, 4), dtype=complex)        # d_xi h
        Hxi[0, 0] = -2 * phi_s / SQ3
        Hxi[0, 1:] = Hxi[1:, 0] = -bp / SQ3 * SQ3 / SQ3  # Bv_xi = bp
        Hxi[0, 1:] = Hxi[1:, 0] = -bp
        Hxi[1:, 1:] = hij(phi_s / SQ3, psi_s / SQ3, hs / SQ3, shs / SQ3)
        Hxixi = np.zeros((4, 4), dtype=complex)      # d_xi^2 h
        Hxixi[0, 0] = -2 * phi_ss / 3.0
        Hxixi[0, 1:] = Hxixi[1:, 0] = -bp_s / SQ3
        Mloc = -2 * (psi_ss / 3.0) * np.eye(3, dtype=complex) + hp
        for i in range(3):
            Mloc[i, i] += 2 * shp[i]
        Hxixi[1:, 1:] = Mloc
        Hi = [np.zeros((4, 4), dtype=complex) for _ in range(3)]   # d_i h
        Hxi_i = [np.zeros((4, 4), dtype=complex) for _ in range(3)]
        Hij = [[np.zeros((4, 4), dtype=complex) for _ in range(3)]
               for _ in range(3)]
        for i in range(3):
            Hi[i][0, 0] = -2 * S(ctr['phi'], qi[i])
            Hi[i][0, 1:] = Hi[i][1:, 0] = -Sv(bv, qi[i]) if bv is not None \
                else 0.0
            Hi[i][1:, 1:] = hij(S(ctr['phi'], qi[i]), S(ctr['psi'], qi[i]),
                                Sm(ctr['h'], qi[i]), np.zeros(3))
            Hxi_i[i][0, 0] = -2 * S(ctr['phi'], qi[i]) * 0 \
                - 2 * (self._fd([S(p['phi'], qi[i]) for p in pots], 1)) / SQ3
            Hxi_i[i][0, 1:] = Hxi_i[i][1:, 0] = -Sv(ctr['bp'], qi[i])
            Hxi_i[i][1:, 1:] = hij(
                self._fd([S(p['phi'], qi[i]) for p in pots], 1) / SQ3,
                self._fd([S(p['psi'], qi[i]) for p in pots], 1) / SQ3,
                Sm(st['hs'], qi[i]) / SQ3, np.zeros(3))
            for j in range(3):
                Hij[i][j][0, 0] = -2 * S(ctr['phi'], qq[i][j])
                Hij[i][j][0, 1:] = Hij[i][j][1:, 0] = \
                    -Sv(bv, qq[i][j]) if bv is not None else 0.0
                Hij[i][j][1:, 1:] = hij(S(ctr['phi'], qq[i][j]),
                                        S(ctr['psi'], qq[i][j]),
                                        Sm(ctr['h'], qq[i][j]),
                                        np.zeros(3))
        # D2[mu][nu][alpha][beta] = d_alpha d_beta h_{mu nu}
        D2 = np.zeros((4, 4, 4, 4), dtype=complex)
        for mu in range(4):
            for nu in range(4):
                D2[mu, nu, 0, 0] = Hxixi[mu, nu]
                for i in range(3):
                    D2[mu, nu, 0, i + 1] = Hxi_i[i][mu, nu]
                    D2[mu, nu, i + 1, 0] = Hxi_i[i][mu, nu]
                    for j in range(3):
                        D2[mu, nu, i + 1, j + 1] = Hij[i][j][mu, nu]
        R = np.zeros((4, 4, 4, 4), dtype=complex)
        for aa in range(4):
            for bb in range(4):
                for cc in range(4):
                    for dd in range(4):
                        R[aa, bb, cc, dd] = 0.5 * (
                            D2[aa, dd, bb, cc] + D2[bb, cc, aa, dd]
                            - D2[aa, cc, bb, dd] - D2[bb, dd, aa, cc])
        R = R / a ** 2     # physical normal frame (G2667 convention)
        return dict(R=R, t=t, st=st, sd=sd, pots=pots)


def channels(R):
    """Extract all channels from a physical-frame Riemann (4,4,4,4),
    index 0 = time.  Returns dict of (complex) arrays."""
    eta = np.diag([-1.0, 1.0, 1.0, 1.0])
    E = R[0, 1:, 0, 1:]
    eps = np.zeros((3, 3, 3))
    for i in range(3):
        for j in range(3):
            for k in range(3):
                eps[i, j, k] = ((i - j) * (j - k) * (k - i)) / 2.0
    H = 0.25 * np.einsum('ikl,jmn,klmn->ij', eps, eps, R[1:, 1:, 1:, 1:])
    M = -0.5 * np.einsum('iab,abk->ik', eps, R[1:, 1:, 0, 1:])
    Ric = np.einsum('a,abad->bd', np.diag(eta), R)
    Rsc = np.einsum('bd,bd->', eta, Ric)
    Ric_sp = Ric[1:, 1:]
    W = stf(E + Ric_sp / 2.0)
    P = stf(Ric_sp)
    A = W + P / 2.0
    B = W - P / 2.0
    return dict(E=E, H=H, M=M, Ric=Ric, Rsc=Rsc, W=W, P=P, A=A, B=B)


def bv_integral(modes, src, s, m_outer=8, m_gl=8):
    """Shift Bv(s) = sqrt(3) int_0^s bp(u) du (bp = dBv/dxi,
    dxi = sqrt(3) ds), by Gauss-Legendre with sub-accumulated states."""
    calc = State(modes, src, m_gl=m_gl)
    nodes, weights = leggauss(m_outer)
    Bv = None
    for u, w in zip((nodes + 1) * s / 2, weights * s / 2):
        st = calc.run(u)
        pot = calc.potentials(u, st)
        contrib = SQ3 * w * pot['bp']
        Bv = contrib if Bv is None else Bv + contrib
    return Bv
