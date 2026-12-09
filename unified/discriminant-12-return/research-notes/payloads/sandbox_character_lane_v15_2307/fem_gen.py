"""P1 FEM assembly of A_a for a general screw function via its second
antiderivative G2 -- Run 1's validated assembly (20261209-dbar-theta-hunt/
fem.py: Q = D^T R D / h^2 with R the Toeplitz matrix of element-pair
integrals rho_d = G2((d+1)h) - 2 G2(d h) + G2((d-1)h) in longdouble, and
the consistent P1 mass matrix), generalized to take G2 as a parameter.

NOTE: fem_chi.py (Toeplitz(rho)/h^2 on nodes with lumped mass) is NOT
this assembly and does not discretize A_a: it returns lambda_1^zeta(0.1)
= -5.2e5 against the validated +0.456361. It is retained for the record
only; all operator numbers in this run come from this module.
"""
import numpy as np
from scipy.linalg import eigh, toeplitz


def assemble_G2(a, N, G2fn):
    """Return (Q, M, h) on interior nodes 1..N-1."""
    h = 2.0 * a / N
    d = np.arange(-(N - 1), N)
    rho = np.asarray(G2fn((d + 1) * h) - 2.0 * G2fn(d * h)
                     + G2fn((d - 1) * h), dtype=float)
    R = toeplitz(rho[N - 1:], rho[N - 1::-1])
    D = np.zeros((N, N - 1))
    idx = np.arange(N - 1)
    D[idx, idx] = 1.0
    D[idx + 1, idx] = -1.0
    Q = (D.T @ R @ D) / h ** 2
    M = np.zeros((N - 1, N - 1))
    M[idx, idx] = 2.0 * h / 3.0
    M[idx[:-1], idx[:-1] + 1] = h / 6.0
    M[idx[:-1] + 1, idx[:-1]] = h / 6.0
    return Q, M, h


def lambda1_G2(a, N, G2fn):
    Q, M, _ = assemble_G2(a, N, G2fn)
    w = eigh(Q, M, eigvals_only=True, subset_by_index=[0, 0])
    return float(w[0])


def spectrum_G2(a, N, G2fn, k):
    Q, M, _ = assemble_G2(a, N, G2fn)
    return eigh(Q, M, eigvals_only=True, subset_by_index=[0, k - 1])
