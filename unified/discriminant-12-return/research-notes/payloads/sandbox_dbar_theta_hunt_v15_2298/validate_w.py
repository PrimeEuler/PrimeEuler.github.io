"""Stage S3a: validate the sinc^2 form of V_+ against direct integration,
validate the load vector against mpmath quadrature, and check the
v_- = reflection(v_+) symmetry numerically."""
import numpy as np
from mpmath import mp, mpf, exp as mexp, quad
import wfun, fem
from scipy.linalg import solve

mp.dps = 30
a, N = 1.0, 200
c, h, l1 = wfun.solve_vplus(a, N, 0.0)
print(f"a={a} N={N}: lambda1_fem = {l1:.6e}")

rng = np.random.default_rng(7)
z = rng.uniform(0.1, 50, 25) + 1j * rng.uniform(-1.5, 1.5, 25)
v1 = wfun.Vplus(c, a, N, z)
v2 = wfun.Vplus_direct(c, a, N, z)
print(f"Vplus sinc^2 vs direct: max abs diff {np.max(np.abs(v1 - v2)):.3e} "
      f"(scale {np.max(np.abs(v2)):.3e})")

# load vector check (s=+1): node 100 (x=0) and node 50
b = wfun.load_vector(a, N, +1.0)
x = -a + h * np.arange(N + 1)
for j in [50, 100, 150]:
    # hat at node j (1-based interior): support [x_{j-1}, x_{j+1}]
    lo, hi = x[j - 1], x[j + 1]
    mid = x[j]
    f = lambda t: (1 - abs(t - mid) / h) * mexp(t)
    ref = float(quad(f, [lo, mid, hi]))
    print(f"  load b[{j}] = {b[j-1]:.12e}  mpmath {ref:.12e}  diff {abs(b[j-1]-ref):.2e}")

# v_- symmetry: solve (Q) c_- = b_- and compare with reversed c_+
Q, M, _ = fem.assemble(a, N)
bm = wfun.load_vector(a, N, -1.0)
cm = solve(Q, bm, assume_a='sym')
print(f"v_- vs reversed v_+: max abs diff {np.max(np.abs(cm - c[::-1])):.3e} "
      f"(scale {np.max(np.abs(c)):.3e})")
