"""Stage S3: the Dbar_{a,theta} characteristic function W(a,theta;z).

Kim et al. R8 reduction: T_a v_pm = e^{+-x}, T_a = A_a - lam, i.e. in FEM
coefficients (Q - lam*M) c_pm = b_pm with b_pm the exact P1 load vector of
e^{+-x}.  v_-(x) = v_+(-x) by the evenness of A_a, so with
u(z) = (z-i) V_+(z), V_+(z) = int v_+(x) e^{izx} dx, one has for real z
    W(a,theta;z) = u(z) + e^{i theta} conj(u(z)),
hence W = 0 on R  <=>  F_theta(z) := Re[ e^{-i theta/2} u(z) ] = 0.
Zeros of W are real unconditionally (Suzuki Thm 1.5); the reality gate here
re-verifies that numerically by the argument principle on a rectangle.
"""
import numpy as np
from scipy.linalg import solve
import fem


def load_vector(a, N, s):
    """b_i = int phi_i(x) e^{s x} dx on interior nodes, s = +-1 (exact)."""
    h = 2.0 * a / N
    x = -a + h * np.arange(N + 1)
    # element integrals: for element [x0,x1], left hat (rising) and right hat (falling)
    def integ_rise(x0, x1):
        # int_{x0}^{x1} (x-x0)/h e^{s x} dx
        return (np.exp(s * x1) * (s * (x1 - x0) - 1) + np.exp(s * x0)) / (s * s * h) \
            if s != 0 else h / 2
    def integ_fall(x0, x1):
        # int (x1-x)/h e^{s x} dx
        return (np.exp(s * x1) - np.exp(s * x0) * (s * (x1 - x0) + 1)) / (s * s * h) \
            if s != 0 else h / 2
    rise = integ_rise(x[:-1], x[1:])
    fall = integ_fall(x[:-1], x[1:])
    # node k (0-based, 1..N-1): hat RISES over its left element E_{k-1}
    # ((x-x_{k-1})/h) and FALLS over its right element E_k ((x_{k+1}-x)/h).
    # b[j] for node k=j+1 is rise[j] + fall[j+1].  (An earlier version had
    # rise/fall swapped; caught by the mpmath load check in validate_w.py --
    # the swap is invisible to the v_- reflection symmetry check because it
    # applies to both signs at once.)
    b = rise[0:N - 1] + fall[1:N]
    return b


def solve_vplus(a, N, lam=0.0):
    """Return (c, h, lam1_fem): FEM coefficients of v_+ (nodal values, interior)."""
    Q, M, h = fem.assemble(a, N)
    A = Q - lam * M
    b = load_vector(a, N, +1.0)
    c = solve(A, b, assume_a='sym')
    from scipy.linalg import eigh
    l1 = eigh(Q, M, eigvals_only=True, subset_by_index=[0, 0])[0]
    return c, h, l1


def Vplus(c, a, N, z):
    """V_+(z) = int_{-a}^{a} v_+(x) e^{i z x} dx for array z (complex ok).
    v_+ is P1 with nodal values c (interior), 0 at the endpoints.  Each
    interior hat has Fourier transform h * sinc^2(z h/2) * e^{i z x_j}
    (sinc(u) = sin(u)/u), so V_+(z) = h sinc^2(zh/2) * sum_j c_j e^{i z x_j}.
    Validated against direct elementwise integration in validate_w.py."""
    h = 2.0 * a / N
    x = -a + h * np.arange(1, N)  # interior nodes
    z = np.asarray(z, dtype=complex)
    zz = z.ravel()
    E = np.exp(1j * np.outer(zz, x))
    S = E @ c
    u = zz * h / 2.0
    with np.errstate(divide='ignore', invalid='ignore'):
        sinc2 = (np.sin(u) / u) ** 2
    sinc2 = np.where(np.abs(u) < 1e-6, 1.0 - u ** 2 / 3.0, sinc2)
    return (h * sinc2 * S).reshape(z.shape)


def Vplus_direct(c, a, N, z):
    """Reference: elementwise exact integration of the P1 interpolant."""
    h = 2.0 * a / N
    x = -a + h * np.arange(N + 1)
    cfull = np.concatenate([[0.0], c, [0.0]])
    z = np.asarray(z, dtype=complex)
    zz = z.ravel()
    acc = np.zeros(zz.shape, dtype=complex)
    E0 = np.exp(1j * np.outer(zz, x))
    with np.errstate(divide='ignore', invalid='ignore'):
        F0 = E0 / (1j * zz)[:, None]
        F1 = E0 * (x[None, :] / (1j * zz)[:, None] + (1.0 / zz ** 2)[:, None])
    for m in range(N):
        c0, c1 = cfull[m], cfull[m + 1]
        if c0 == 0.0 and c1 == 0.0:
            continue
        x0, x1 = x[m], x[m + 1]
        I0 = F0[:, m + 1] - F0[:, m]
        I1 = F1[:, m + 1] - F1[:, m]
        acc += (c0 * (x1 * I0 - I1) + c1 * (I1 - x0 * I0)) / h
    return acc.reshape(z.shape)


def W_of_z(c, a, N, theta, z):
    """Full complex W(a,theta;z) (any complex z)."""
    Vp = Vplus(c, a, N, z)
    # V_-(z) = V_+(-z)
    Vm = Vplus(c, a, N, -np.asarray(z, dtype=complex))
    return (z - 1j) * Vp + np.exp(1j * theta) * (z + 1j) * Vm


def F_theta(c, a, N, theta, zr):
    """Real-valued gate function on real z: zeros of F = zeros of W on R."""
    Vp = Vplus(c, a, N, np.asarray(zr, dtype=float))
    u = (zr - 1j) * Vp
    return np.real(np.exp(-1j * theta / 2) * u)


def real_zeros(c, a, N, theta, Z=60.0, ngrid=12001):
    """Locate zeros of W on (0, Z] via sign changes of F_theta + bisection."""
    zr = np.linspace(1e-9, Z, ngrid)
    F = F_theta(c, a, N, theta, zr)
    zeros = []
    for i in range(len(zr) - 1):
        if F[i] == 0.0:
            zeros.append(zr[i])
        elif F[i] * F[i + 1] < 0:
            lo, hi = zr[i], zr[i + 1]
            flo = F[i]
            for _ in range(60):
                mid = 0.5 * (lo + hi)
                fm = F_theta(c, a, N, theta, np.array([mid]))[0]
                if flo * fm <= 0:
                    hi = mid
                else:
                    lo, flo = mid, fm
            zeros.append(0.5 * (lo + hi))
    return np.array(zeros)


def count_zeros_rectangle(c, a, N, theta, Z=40.0, Y=2.0, nper=1600):
    """Argument principle: number of zeros of W inside [-Z,Z] x [-Y,Y]."""
    ts = np.linspace(0, 1, nper)
    edges = []
    edges.append((-Z + 2 * Z * ts) + 1j * (-Y) * np.ones_like(ts))          # bottom
    edges.append(Z + 1j * (-Y + 2 * Y * ts))                                # right
    edges.append((Z - 2 * Z * ts) + 1j * Y * np.ones_like(ts))              # top
    edges.append(-Z + 1j * (Y - 2 * Y * ts))                                # left
    path = np.concatenate(edges)
    W = W_of_z(c, a, N, theta, path)
    dphi = np.angle(W[1:] * np.conj(W[:-1]))
    # close the loop
    dphi = np.append(dphi, np.angle(W[0] * np.conj(W[-1])))
    return int(np.round(np.sum(dphi) / (2 * np.pi)))
