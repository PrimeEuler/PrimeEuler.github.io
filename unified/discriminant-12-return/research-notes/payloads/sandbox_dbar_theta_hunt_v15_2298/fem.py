"""Stage S2: P1 FEM assembly of Suzuki's A_a on H^1_0(-a,a), Kim-style.

Q_ij = int int g(x-y) phi_i'(x) phi_j'(y) dx dy   (Weil form, Suzuki (1.3) kernel)
M_ij = int phi_i phi_j dx                          (standard P1 mass)

With G2 the second antiderivative of g (screw.py), the element-pair integral
R_mn = int_{E_m x E_n} g(x-y) = G2((d+1)h) - 2 G2(d h) + G2((d-1)h), d = m-n
(Toeplitz), and Q = (1/h^2) D^T R D with D the element/node incidence of phi'.
"""
import numpy as np
from scipy.linalg import eigh
import screw

GAMMA = 0.5772156649015328606


def assemble(a, N):
    """Return (Q, M, h) on interior nodes 1..N-1."""
    h = 2.0 * a / N
    d = np.arange(-(N - 1), N)
    # rho via longdouble G2 differences (float64 cancels catastrophically
    # for h <~ 1.25e-4; see screw.G2_ld), then cast to float64.
    rho = np.asarray(screw.G2_ld((d + 1) * h) - 2.0 * screw.G2_ld(d * h)
                     + screw.G2_ld((d - 1) * h), dtype=float)
    # R_mn = rho[m-n]; build Toeplitz
    from scipy.linalg import toeplitz
    R = toeplitz(rho[N - 1:], rho[N - 1::-1])
    # D: (N elements) x (N-1 interior nodes); phi'_{i}(E_m)*h = +1 if m == i-1, -1 if m == i
    D = np.zeros((N, N - 1))
    idx = np.arange(N - 1)
    D[idx, idx] = 1.0        # element i (0-based) is E_{node-1} for node i+1
    D[idx + 1, idx] = -1.0   # element i+1 is E_{node}
    Q = (D.T @ R @ D) / h ** 2
    M = np.zeros((N - 1, N - 1))
    M[idx, idx] = 2.0 * h / 3.0
    M[idx[:-1], idx[:-1] + 1] = h / 6.0
    M[idx[:-1] + 1, idx[:-1]] = h / 6.0
    return Q, M, h


def lambda1(a, N):
    Q, M, _ = assemble(a, N)
    w = eigh(Q, M, eigvals_only=True, subset_by_index=[0, 0])
    return w[0]


def spectrum(a, N, k):
    Q, M, _ = assemble(a, N)
    return eigh(Q, M, eigvals_only=True, subset_by_index=[0, k - 1])


if __name__ == "__main__":
    print("== mu_1 (Suzuki Thm 1.4 constant; Kim R1 numerical value 0.2347) ==")
    print("   mu_1 = lambda_1(a) - log(1/a) + log(2pi) + gamma   [psi(2) = 1 - gamma]")
    for a in [0.2, 0.1, 0.05]:
        vals = []
        for N in [1000, 2000, 4000]:
            l1 = lambda1(a, N)
            mu = l1 - np.log(1 / a) + np.log(2 * np.pi) + GAMMA
            vals.append(mu)
        rich = vals[2] + (vals[2] - vals[1]) / 3.0
        print(f"  a={a}: mu_1(N=1000,2000,4000) = {vals[0]:.5f}, {vals[1]:.5f}, {vals[2]:.5f}; Richardson {rich:.5f}")

    print("\n== R1 archimedean law at a=0.1 (prime-free), k=6..12: lambda_k vs log(1/a)+log(k-1/2)-2log2 ==")
    a = 0.1
    lam = spectrum(a, 4000, 12)
    for k in range(6, 13):
        pred = np.log(1 / a) + np.log(k - 0.5) - 2 * np.log(2)
        print(f"  k={k}: FEM {lam[k-1]:.6f}  R1 {pred:.6f}  diff {lam[k-1]-pred:+.2e}")

    print("\n== lambda_1(a=0.35) (Kim R7 / VIDRAFT gauge ~1.198e-3) ==")
    for N in [1000, 2000, 4000]:
        print(f"  N={N}: lambda_1 = {lambda1(0.35, N):.6e}")

    print("\n== refinement ratio at a=2 (Kim R7: h^2-artifact regime, ratio -> 4) ==")
    l1, l2 = lambda1(2.0, 400), lambda1(2.0, 800)
    print(f"  lambda_1(N=400)={l1:.4e}  lambda_1(N=800)={l2:.4e}  ratio={l1/l2:.3f}")
