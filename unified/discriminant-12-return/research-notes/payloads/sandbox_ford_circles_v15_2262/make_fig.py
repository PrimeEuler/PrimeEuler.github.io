#!/usr/bin/env python3
"""Figure for the Ford-circle / AM-GM duck test (j = 2 panels)."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

def ford(ax, p, q, **kw):
    r = 1.0 / (2 * q * q)
    ax.add_patch(Circle((p / q, r), r, fill=False, **kw))
    return r

fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))

# Panel 1: integer pair j=2 -> circles at 2 and 3, mediant at AM = 2.5
ax = axes[0]
ford(ax, 2, 1, color="#33526e", lw=1.6)
ford(ax, 3, 1, color="#33526e", lw=1.6)
ford(ax, 5, 2, color="#8a4f9e", lw=1.6)          # mediant circle at 5/2
ax.plot([2.5], [0.5], "o", color="#b03030", ms=6)  # tangency point (AM, 1/2)
GM = np.sqrt(6.0); AM = 2.5; d = AM - GM
# the two unequal axis-tangent circles at GM (dashed): radii j*d and (j+1)*d
for r, c in ((2 * d, "#cc7722"), (3 * d, "#339966")):
    ax.add_patch(Circle((GM, r), r, fill=False, ls="--", lw=1.2, color=c))
ax.plot([GM], [0], "v", color="#cc7722", ms=8)
ax.plot([AM], [0], "^", color="#8a4f9e", ms=8)
ax.axhline(0, color="k", lw=1.0)
ax.set_xlim(1.7, 3.6); ax.set_ylim(-0.06, 1.1)
ax.set_aspect("equal"); ax.set_title("integer pair j=2: AM is the Ford point, GM is not")
ax.text(2.02, 1.03, "C[2/1]", fontsize=9); ax.text(3.02, 1.03, "C[3/1]", fontsize=9)
ax.text(2.53, 0.52, "tangency (AM, 1/2)", fontsize=8, color="#b03030")
ax.text(2.30, 0.30, "mediant\nC[5/2]", fontsize=8, color="#8a4f9e")
ax.text(2.36, -0.055, "GM", fontsize=9, color="#cc7722")
ax.text(2.52, -0.055, "AM", fontsize=9, color="#8a4f9e")

# Panel 2: reciprocal pair j=2 -> circles at 1/2 and 1/3
ax = axes[1]
ford(ax, 1, 2, color="#33526e", lw=1.6)
ford(ax, 1, 3, color="#33526e", lw=1.6)
ford(ax, 2, 5, color="#8a4f9e", lw=1.4)          # mediant 2/5 = 1/AM
xt, yt = 5 / 13, 1 / 13
ax.plot([xt], [yt], "o", color="#b03030", ms=6)
ax.axhline(0, color="k", lw=1.0)
ax.set_xlim(0.24, 0.62); ax.set_ylim(-0.01, 0.27)
ax.set_aspect("equal"); ax.set_title("reciprocal pair j=2: C[1/2], C[1/3], tangency (5/13, 1/13)")
ax.text(0.475, 0.235, "C[1/2]", fontsize=9); ax.text(0.30, 0.125, "C[1/3]", fontsize=9)
ax.text(0.40, 0.03, "mediant C[2/5] = 1/AM", fontsize=8, color="#8a4f9e")

fig.tight_layout()
fig.savefig("ford_amgm.png", dpi=160)
print("saved ford_amgm.png")
