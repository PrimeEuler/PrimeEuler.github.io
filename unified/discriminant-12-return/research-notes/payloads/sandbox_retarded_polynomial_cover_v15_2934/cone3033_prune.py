#!/usr/bin/env python3
"""G3033-SB: rigorous coefficient pruning + midpoint/radius repack of
cone3033_poly_coeffs.txt.

Drops every coefficient whose interval satisfies max(|lo|,|hi|) <= TAU.
On the whole chart domain (|v_j| <= 1, |t| <= 1) every monomial has
|value| <= 1, so the dropped contribution to an entry is bounded by the
sum of the dropped max-magnitudes; that sum is accumulated per entry with
math.fsum (exactly rounded), rounded up, and stored as an extra field on
the entry's E line.  The C++ cover widens the entry range by this
remainder, so pruning changes no accepted bound.

Surviving coefficients are repacked as (mid, rad): mid is the exact
interval midpoint rounded to the nearest double; rad is
max(|hi-mid|, |lo-mid|) computed exactly (Fraction) and rounded up to a
double.  The represented interval [mid-rad, mid+rad] therefore contains
the exact coefficient interval.  Coefficient lines: mono_idx mid rad
(hexfloat doubles).
Deterministic: same input file -> same output file.
"""
import math
from fractions import Fraction as F

TAU = 1e-6
SRC = 'cone3033_poly_coeffs.txt'
DST = 'cone3033_poly_coeffs_pruned.txt'

entries = []
cur = None
n_in = 0
for ln in open(SRC):
    if ln.startswith('#'):
        continue
    if ln.startswith('E '):
        cur = (ln.split(), [])
        entries.append(cur)
    else:
        p = ln.split()
        cur[1].append((int(p[0]), float.fromhex(p[1]), float.fromhex(p[2]))); n_in += 1

def mid_rad(lo, hi):
    m = (F(lo) + F(hi)) / 2
    md = float(m)
    r = max(abs(F(hi) - F(md)), abs(F(lo) - F(md)))
    rd = float(r)
    while F(rd) < r: rd = math.nextafter(rd, math.inf)
    return md, rd

out = []
n_out = 0; worst = 0.0
for hdr, cs in entries:
    kept = []; dropped = []
    for m, lo, hi in cs:
        if max(abs(lo), abs(hi)) <= TAU: dropped.append(max(abs(lo), abs(hi)))
        else: kept.append((m, lo, hi))
    rem = math.fsum(dropped) if dropped else 0.0
    rem = math.nextafter(rem * (1 + 1e-9) + 1e-300, math.inf) if rem else 0.0
    worst = max(worst, rem); n_out += len(kept)
    out.append('E %s %s %s %s %d %s' % (hdr[1], hdr[2], hdr[3], hdr[4], len(kept), float.hex(rem)))
    for m, lo, hi in kept:
        md, rd = mid_rad(lo, hi)
        out.append('%d %s %s' % (m, float.hex(md), float.hex(rd)))
head = [ln.rstrip('\n') for ln in open(SRC) if ln.startswith('#')]
head[0] = '# cone3033 numerator polynomials for A_6 * D^10, charts 0 and 2 (pruned tau=1e-6, midpoint/radius)'
head[1] = '# entry order: chart, row(0..31), col(0..3), im(0/1), n, prune remainder; then n lines: mono_idx mid rad (hexfloat doubles)'
with open(DST, 'w') as f:
    f.write('\n'.join(head + out) + '\n')
print('coefficients in %d out %d dropped %d ; max entry remainder %.17g (tau %g)' %
      (n_in, n_out, n_in - n_out, worst, TAU))
