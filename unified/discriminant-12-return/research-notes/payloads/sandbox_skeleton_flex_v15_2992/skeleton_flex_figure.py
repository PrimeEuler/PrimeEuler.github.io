#!/usr/bin/env python3
"""
Figure for the skeleton flex test (N = 144), Python/matplotlib only.

Left: the frame in the (T, X) section — joints and members coloured by class.
Background: the canonical parabola mesh, projected to the (T, X) plane. In the
cone's 3D lift a row x = u is the parabola X = u - T, Y = +-sqrt(u(2T - u)) and
a column y = u is X = T - u with the same Y; projecting out Y, each parabola
lands on its line X = u - T (rows, #7fa7cf) resp. X = T - u (columns,
#b08fcf). Both families are drawn here at low alpha, clipped to the segments
the lattice actually occupies — i.e. exactly the frame's own row/column lines.

Right: the antisymmetric-flex envelope (basis-independent: per-joint sum of
squared displacements over an orthonormal basis of the antisymmetric flex
space). Prime joints (ab prime) in red, all other joints in grey; the fold
X = 0 is dashed. The envelope lives overwhelmingly on the prime edge joints
(1, p) and (p, 1).
"""

import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.collections import LineCollection

sys.path.insert(0, os.path.expanduser("~/workspace/d12"))
from skeleton_flex_test import (OUT_DIR, apply_mirror, build_frame,
                                primes_upto, rigidity_matrix)

N = 144
is_prime = primes_upto(N)
joints, index, pos, members = build_frame(N, is_prime)
J = len(joints)

# Antisymmetric flex envelope at N.
R = rigidity_matrix(pos, members)
_, s, Vh = np.linalg.svd(R, full_matrices=False)
rank = int(np.sum(s > 1e-8 * s[0]))
V = Vh[rank:].T
tT = np.zeros(2 * J); tT[0::2] = 1.0
tX = np.zeros(2 * J); tX[1::2] = 1.0
rot = np.zeros(2 * J); rot[0::2] = -pos[:, 1]; rot[1::2] = pos[:, 0]
Qr, _ = np.linalg.qr(np.column_stack([tT, tX, rot]))
Wres = V - Qr @ (V.T @ Qr).T
Uw, sw, _ = np.linalg.svd(Wres, full_matrices=False)
W = Uw[:, sw > 0.5]
A = W.T @ apply_mirror(W, joints, index)
A = 0.5 * (A + A.T)
evals, evecs = np.linalg.eigh(A)
Wa = W @ evecs[:, evals < -1.0 + 1e-6]
env = np.sqrt(np.sum(Wa.reshape(J, 2, -1) ** 2, axis=(1, 2)))
prime_joint = np.array([bool(is_prime[a * b]) for (a, b) in joints])

fig, axes = plt.subplots(1, 2, figsize=(13.5, 6.2))

# ---- left panel: frame over the projected canonical mesh
ax = axes[0]
mesh_segs_row, mesh_segs_col = [], []
for u in range(1, N + 1):
    m = N // u
    mesh_segs_row.append([((u + 1) / 2, (u - 1) / 2), ((u + m) / 2, (u - m) / 2)])
    mesh_segs_col.append([((u + 1) / 2, (1 - u) / 2), ((u + m) / 2, (m - u) / 2)])
ax.add_collection(LineCollection(mesh_segs_row, colors="#7fa7cf",
                                 linewidths=0.5, alpha=0.20))
ax.add_collection(LineCollection(mesh_segs_col, colors="#b08fcf",
                                 linewidths=0.5, alpha=0.20))
style = {"mesh": ("#9a9a9a", 0.35, 0.5),
         "composite-hyperbola": ("#e08214", 0.9, 0.8),
         "prime-hyperbola": ("#d62728", 1.6, 0.95)}
for cls_name, (color, lw, al) in style.items():
    segs = [[pos[i], pos[j]] for (i, j, c, _) in members if c == cls_name]
    ax.add_collection(LineCollection(segs, colors=color, linewidths=lw,
                                     alpha=al, label=cls_name))
ax.plot(pos[:, 0], pos[:, 1], ".", ms=1.6, color="#333333")
ax.axvline(0, color="k", lw=0.5, ls="--", alpha=0.4)
ax.set_xlabel("T = (a+b)/2")
ax.set_ylabel("X = (b-a)/2")
ax.set_title(f"Skeleton frame, N = {N} "
             f"({J} joints, {len(members)} members)")
ax.legend(loc="upper left", fontsize=8, framealpha=0.9)
ax.set_aspect("equal")

# ---- right panel: antisymmetric flex envelope
ax = axes[1]
ax.scatter(pos[~prime_joint, 0], pos[~prime_joint, 1],
           s=6 + 900 * env[~prime_joint] ** 2, c="#bbbbbb",
           edgecolors="none", label="composite / square joints")
ax.scatter(pos[prime_joint, 0], pos[prime_joint, 1],
           s=6 + 900 * env[prime_joint] ** 2, c="#d62728",
           edgecolors="none", label="prime joints (ab prime)")
ax.axvline(0, color="k", lw=0.5, ls="--", alpha=0.4)
ax.set_xlabel("T = (a+b)/2")
ax.set_ylabel("X = (b-a)/2")
ax.set_title(f"Antisymmetric-flex envelope, N = {N} "
             f"({Wa.shape[1]} modes, all antisymmetric)")
ax.legend(loc="upper left", fontsize=8, framealpha=0.9)
ax.set_aspect("equal")

fig.tight_layout()
out = os.path.join(OUT_DIR, "frame_and_flex_envelope.png")
fig.savefig(out, dpi=150)
print("wrote", out)
