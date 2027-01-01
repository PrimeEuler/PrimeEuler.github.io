#!/usr/bin/env python3
"""
Figure for the 3D skeleton flex test (N = 144), Python/matplotlib only.

Left: the 3D frame on the cone — joints and members coloured by class.
Background: the canonical parabola mesh in its 3D form. A row x = u is the
parabola X = T - u, Y = +-sqrt(u(2T - u)) (here drawn in (X, Y, T) with T
vertical) and a column y = u is X = u - T with the same Y; colours #7fa7cf
(rows) / #b08fcf (columns) at low alpha, clipped to the T-range the lattice
actually occupies (b in [1, N//u]), per the standing cone-figure rule.

Right: the flex envelope over all 458 residual flexes (basis-independent:
per-joint sum of squared displacements over an orthonormal flex basis),
marker size ~ envelope^2. Prime joints (ab prime) in red, all other joints
in grey. The envelope is spread over the whole cone in 3D (participation
ratios in the hundreds) but its peaks still sit on prime edge joints.
"""

import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d.art3d import Line3DCollection

sys.path.insert(0, os.path.expanduser("~/workspace/d12"))
from skeleton_flex_3d import (OUT_DIR, build_frame3d, envelope,
                              primes_upto, rigid_modes3d, rigidity_matrix3d)

N = 144
is_prime = primes_upto(N)
joints, index, pos, members, _, _ = build_frame3d(N, is_prime)
J = len(joints)
X, Y, T = pos[:, 0], pos[:, 1], pos[:, 2]

# Flex envelope at N (full SVD: members < 3J, economy Vh would truncate).
R = rigidity_matrix3d(pos, members)
_, s, Vh = np.linalg.svd(R, full_matrices=True)
rank = int(np.sum(s > 1e-8 * s[0]))
V = Vh[rank:].T
Qr, _ = np.linalg.qr(rigid_modes3d(pos))
Wres = V - Qr @ (V.T @ Qr).T
Uw, sw, _ = np.linalg.svd(Wres, full_matrices=False)
W = Uw[:, sw > 0.5]
env = envelope(W, J)
prime_joint = np.array([bool(is_prime[a * b]) for (a, b, _) in joints])
print(f"flex dim = {W.shape[1]}, envelope total = {np.sum(env**2):.1f}")

fig = plt.figure(figsize=(14.5, 6.4))

# ---- canonical mesh background segments (shared by both panels)
mesh_rows, mesh_cols = [], []
for u in range(1, N + 1):
    m = N // u
    if m < 2:
        continue
    tt = np.linspace((u + 1) / 2.0, (u + m) / 2.0, 40)
    yy = np.sqrt(np.maximum(u * (2 * tt - u), 0.0))
    for sgn in (1, -1):
        mesh_rows.append(np.column_stack([tt - u, sgn * yy, tt]))
        mesh_cols.append(np.column_stack([u - tt, sgn * yy, tt]))

# ---- left panel: frame over the mesh
ax = fig.add_subplot(1, 2, 1, projection="3d")
ax.add_collection3d(Line3DCollection(mesh_rows, colors="#7fa7cf",
                                     linewidths=0.4, alpha=0.16))
ax.add_collection3d(Line3DCollection(mesh_cols, colors="#b08fcf",
                                     linewidths=0.4, alpha=0.16))
style = {"parabola-mesh": ("#9a9a9a", 0.30, 0.45),
         "branch-tie": ("#4daf4a", 0.5, 0.35),
         "composite-hyperbola": ("#e08214", 0.8, 0.8),
         "prime-hyperbola": ("#d62728", 1.5, 0.95)}
for cls_name, (color, lw, al) in style.items():
    segs = [[pos[i], pos[j]] for (i, j, c, _) in members if c == cls_name]
    ax.add_collection3d(Line3DCollection(segs, colors=color, linewidths=lw,
                                         alpha=al, label=cls_name))
ax.scatter(X, Y, T, s=1.5, color="#333333")
ax.set_xlabel("X = (b-a)/2")
ax.set_ylabel("Y = ±√(ab)")
ax.set_zlabel("T = (a+b)/2")
ax.set_title(f"3D skeleton frame on the cone, N = {N}\n"
             f"({J} joints, {len(members)} members)")
ax.legend(loc="upper left", fontsize=7.5, framealpha=0.9)
ax.view_init(elev=18, azim=-58)

# ---- right panel: flex envelope
ax = fig.add_subplot(1, 2, 2, projection="3d")
ax.add_collection3d(Line3DCollection(mesh_rows, colors="#7fa7cf",
                                     linewidths=0.4, alpha=0.10))
ax.add_collection3d(Line3DCollection(mesh_cols, colors="#b08fcf",
                                     linewidths=0.4, alpha=0.10))
ax.scatter(X[~prime_joint], Y[~prime_joint], T[~prime_joint],
           s=2 + 110 * (env[~prime_joint] / env.max()) ** 2, c="#bbbbbb",
           edgecolors="none", label="composite / square joints")
ax.scatter(X[prime_joint], Y[prime_joint], T[prime_joint],
           s=2 + 110 * (env[prime_joint] / env.max()) ** 2, c="#d62728",
           edgecolors="none", label="prime joints (ab prime)")
ax.set_xlabel("X = (b-a)/2")
ax.set_ylabel("Y = ±√(ab)")
ax.set_zlabel("T = (a+b)/2")
ax.set_title(f"Flex envelope, N = {N} ({W.shape[1]} flexes; "
             f"fully symmetric sector = 0)")
ax.legend(loc="upper left", fontsize=7.5, framealpha=0.9)
ax.view_init(elev=18, azim=-58)

fig.tight_layout()
out = os.path.join(OUT_DIR, "frame3d_and_flex_envelope.png")
fig.savefig(out, dpi=150)
print("wrote", out)
