#!/usr/bin/env python3
"""G3033-SB diagnostic cross-checks (not enclosure proofs):
1. Evaluate the exported numerator polynomials (midpoints) -> A_poly = P/D^10
   at sample points in both charts; compare against cone3028_taylor_cover
   'matrix' mode centers, requiring |diff| <= G3028 Taylor remainder
   + polynomial coefficient radii contribution + prune remainder/D^10 + 1e-9.
2. Seam check: same physical quaternion represented in chart 0 and chart 2
   must give the same A (M is homogeneous of degree 0 in q).
3. Singular values at the two crossing candidates vs G3028 centers.
Points: t = -1, 0, +1; aligned/separated candidates; random interior (seeded).
"""
import subprocess, math, random
import numpy as np

def load(path):
    monos = []; entries = {}; rems = {}; rads = {}
    cur = None
    for ln in open(path):
        if ln.startswith('#M'):
            p = ln.split(); monos.append(tuple(map(int, p[1:5])))
        elif ln.startswith('E '):
            p = ln.split(); cur = (int(p[1]), int(p[2]), int(p[3]), int(p[4])); entries[cur] = []; rads[cur] = []
            rems[cur] = float.fromhex(p[6]) if len(p) > 6 else 0.0
        elif ln[0].isdigit() or ln[0] == '-':
            p = ln.split(); entries[cur].append((int(p[0]), float.fromhex(p[1]))); rads[cur].append((int(p[0]), float.fromhex(p[2])))
    return monos, entries, rems, rads

monos, entries, rems, rads = load('cone3033_poly_coeffs_pruned.txt')
monos = np.array(monos, dtype=float)

def evalA(chart, v, t):
    x = np.array([v[0], v[1], v[2], t])
    mv = np.prod(np.power(x, monos), axis=1)
    A = np.zeros((32, 4), dtype=complex); RAD = np.zeros((32, 4))
    for (c, r, col, im), lst in entries.items():
        if c != chart or not lst: continue
        idx = [i for i, _ in lst]; coef = np.array([m for _, m in lst])
        val = float(mv[idx] @ coef)
        if im == 0: A[r, col] += val
        else: A[r, col] += 1j * val
    for (c, r, col, im), lst in rads.items():
        if c != chart or not lst: continue
        idx = [i for i, _ in lst]; rr = np.array([x2 for _, x2 in lst])
        RAD[r, col] += float(np.abs(mv[idx]) @ rr)
    D = 1 + sum(vi * vi for vi in v)
    return A / D**10, RAD / D**10

pts = []
for chart in (0, 2):
    pts.append((chart, (0.27, -0.18, 0.61), 0.7))
    pts.append((chart, (0.0, 0.0, 0.0), 1.0))
    pts.append((chart, (0.0, 0.0, 0.0), -1.0))
    pts.append((chart, (-0.9, 0.85, -0.4), -1.0))
    pts.append((chart, (0.99, -0.99, 0.99), 1.0))
pts.append((2, (0.07957169249, -0.07716614991, -0.89663429039), 1.0))
pts.append((2, (-0.03992269, -0.11944161, 0.92229074), 0.91171582))
rng = random.Random(3033)
for _ in range(10):
    pts.append((rng.choice((0, 2)), tuple(rng.uniform(-1, 1) for _ in range(3)), rng.uniform(-1, 1)))

inp = ''.join('%d %r %r %r %r\n' % (c, v[0], v[1], v[2], t) for c, v, t in pts)
out = subprocess.run(['./cone3028_taylor_cover', 'matrix'], input=inp, capture_output=True, text=True).stdout.split()
vals = list(map(float, out))
assert len(vals) == len(pts) * 32 * 4 * 4, (len(vals), len(pts))
worst = 0.0; worst_r = 0.0
for pi, (c, v, t) in enumerate(pts):
    ref = np.zeros((32, 4), dtype=complex); rem = np.zeros((32, 4))
    base = pi * 32 * 4 * 4
    for i in range(32):
        for j in range(4):
            o = base + (i * 4 + j) * 4
            ref[i, j] = vals[o] + 1j * vals[o + 1]; rem[i, j] = vals[o + 2] + vals[o + 3]
    mine, RAD = evalA(c, v, t)
    D = 1 + sum(vi * vi for vi in v)
    pr = np.zeros((32, 4))
    for (cc, r, col, im), rv in rems.items():
        if cc == c: pr[r, col] += rv / D**10
    d = np.abs(mine - ref)
    viol = d - rem - RAD - pr - 1e-9
    worst = max(worst, float(d.max())); worst_r = max(worst_r, float(viol.max()))
    if pi < 7 or pi in (10, 11):
        sv_m = np.linalg.svd(mine, compute_uv=False); sv_r = np.linalg.svd(ref, compute_uv=False)
        print('pt chart%d v=%s t=%s  maxdiff %.3g  max(diff-tol) %.3g  smin mine %.17g ref %.17g' %
              (c, tuple(round(x, 3) for x in v), t, d.max(), viol.max(), sv_m[-1], sv_r[-1]), flush=True)
print('ALL POINTS: max |A_poly - A_G3028center| = %.3g ; max excess over tolerance = %.3g' % (worst, worst_r))

for (q, t) in [((2.0, 1.0, 2.0, -1.0), 0.3), ((1.0, -2.0, 1.0, 0.5), -0.6), ((0.3, 0.9, -1.7, 2.2), 1.0)]:
    w, x, y, z = q
    A0, _ = evalA(0, (x / w, y / w, z / w), t)
    A2, _ = evalA(2, (w / y, x / y, z / y), t)
    print('seam q=%s t=%s max |A_chart0 - A_chart2| = %.3g' % (q, t, float(np.abs(A0 - A2).max())), flush=True)
print('check done')
