#!/usr/bin/env python3
"""Figure: Ford stack over the diameter-12 axis (p = 11).
Our factor stations at X = 1 and X = 11 (dashed). Prime-denominator
circles in red, composite grey, q = 1 dark."""
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from fractions import Fraction
from math import gcd

def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))

def draw(ax, lo, hi, qmax):
    for q in range(qmax, 0, -1):
        for a in range(0, 12 * q + 1):
            if gcd(a, q) != 1:
                continue
            x = a / q
            if not (lo <= x <= hi):
                continue
            r = 1.0 / (2 * q * q)
            if q == 1:
                c, lw, al = "#33526e", 1.4, 1.0
            elif is_prime(q):
                c, lw, al = "#b03030", 0.9, 0.95
            else:
                c, lw, al = "#9aa3ab", 0.7, 0.8
            ax.add_patch(Circle((x, r), r, fill=False, color=c, lw=lw, alpha=al))
    ax.axhline(0, color="k", lw=1.0)

fig, axes = plt.subplots(2, 1, figsize=(11, 5.6))
ax = axes[0]
draw(ax, 0, 12, 8)
for X in (1, 11):
    ax.axvline(X, color="#8a4f9e", ls="--", lw=1.2)
ax.set_xlim(0, 12); ax.set_ylim(0, 1.08); ax.set_aspect("equal")
ax.set_title("diameter 12 (p = 11): Ford stack, q <= 8 — our factor stations at X = 1, 11 (dashed); prime q in red")
ax.text(1.05, 0.95, "station X=1", fontsize=8, color="#8a4f9e")
ax.text(10.1, 0.95, "station X=11", fontsize=8, color="#8a4f9e")

ax = axes[1]
draw(ax, 1, 2, 30)
ax.set_xlim(1, 2); ax.set_ylim(0, 0.14); ax.set_aspect("equal")
ax.set_title("one unit interval [1, 2], q <= 30: the fine filling — prime-denominator circles (red) arrive in full count")

fig.tight_layout()
fig.savefig("ford_prime_stack.png", dpi=160)
print("saved ford_prime_stack.png")
