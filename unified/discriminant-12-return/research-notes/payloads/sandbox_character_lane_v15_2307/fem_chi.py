"""P1 FEM assembly of A_a for a general screw function, given its second
antiderivative G2 in longdouble (same construction as Run 1's fem.py:
element-pair integrals rho_d from G2 second differences in longdouble,
Toeplitz stiffness, lumped mass; generalized eigenproblem T c = lam M c).
"""
import numpy as np
from scipy.linalg import eigh, toeplitz


def assemble_G2(a, N, G2fn):
    h = 2.0 * a / N
    d = np.arange(0, N + 1, dtype=np.longdouble)
    rho = np.asarray(G2fn((d + 1) * h) - 2.0 * G2fn(d * h) + G2fn((d - 1) * h),
                     dtype=float)
    T = toeplitz(rho[:N]) / h ** 2
    M = np.diag(np.full(N, h))
    M[0, 0] = h / 2.0
    M[N - 1, N - 1] = h / 2.0
    return T, M


def lambda1_G2(a, N, G2fn):
    T, M = assemble_G2(a, N, G2fn)
    w = eigh(T, M, eigvals_only=True, subset_by_index=[0, 0])
    return float(w[0])


def spectrum_G2(a, N, G2fn, k):
    T, M = assemble_G2(a, N, G2fn)
    w = eigh(T, M, eigvals_only=True, subset_by_index=[0, k - 1])
    return w
