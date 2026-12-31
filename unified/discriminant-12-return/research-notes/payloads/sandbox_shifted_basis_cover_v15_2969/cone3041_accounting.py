#!/usr/bin/env python3
"""G3041-SB chained exact dyadic accounting (extends cone3033_accounting.py).

Usage:
  cone3041_accounting.py fresh <results> <frontier>
      Same as stage 1: verify a fresh two-chart cover (128 root tasks).
  cone3041_accounting.py resume2 <g3031_results> <stage1_results>
                                 <stage1_frontier> <stage2_results>
                                 <stage2_frontier>
      Chain G3031 (1142 frontier leaves) -> stage-1 resume (19524
      frontier leaves) -> stage-2 resume: tree identities at both
      levels, frontier uniqueness/volume at both levels, combined
      exact accepted / reserved / open fractions summing to 1, and the
      stage-2 classified volume equal to the stage-1 open fraction.
"""
from fractions import Fraction as F
from collections import Counter
import re, sys
from pathlib import Path

def parse_results(s):
    m = re.search(r'tests (\d+) pass (\d+) reserved (\d+) unresolved (\d+)', s)
    tests, p, h, o = map(int, m.groups())
    rows = [tuple(map(int, x)) for x in re.findall(r'depth (\d+) pass (\d+) reserve (\d+) open (\d+)', s)]
    return tests, p, h, o, rows

def hist_frac(rows, col):
    return sum(F(x[col], 2 ** (x[0] + 1)) for x in rows)

def check_frontier(frontier, rows, open_count):
    C = Counter(); V = F(0); unique = set()
    for line in Path(frontier).read_text().splitlines():
        if not line.strip(): continue
        a = line.split(); ch, d = map(int, a[:2]); q = [F(float.fromhex(v)) for v in a[2:]]
        c, w = q[:4], q[4:]
        assert ch in (0, 2) and all(v > 0 and abs(x) + v <= 1 for x, v in zip(c, w)), line
        prod = F(1)
        for v in w: prod *= v
        assert prod == F(1, 2 ** d), line
        assert tuple([ch] + q) not in unique; unique.add(tuple([ch] + q))
        V += prod / 2; C[d] += 1
    O = hist_frac(rows, 3)
    assert len(unique) == open_count and V == O, (len(unique), open_count, V, O)
    assert all(C[d] == n for d, _, __, n in rows)
    return V

def fresh(res, frontier):
    tests, p, h, o, rows = parse_results(Path(res).read_text())
    P, H, O = hist_frac(rows, 1), hist_frac(rows, 2), hist_frac(rows, 3)
    assert P + H + O == 1 and p + h + o == 128 + tests - p, (P + H + O, p + h + o, 128 + tests - p)
    check_frontier(frontier, rows, o)
    print(res, 'exact passed/reserved/open fractions', P, H, O,
          'percent excluded', 100 * float(P), 'frontier leaves', o, 'exact tree and volume pass', flush=True)

def resume2(g31, res1, frontier1, res2, frontier2):
    t1, p1, h1, o1, rows1 = parse_results(Path(g31).read_text())
    assert (t1, p1, h1, o1) == (256000, 127493, 0, 1142), (t1, p1, h1, o1)
    t2, p2, h2, o2, rows2 = parse_results(Path(res1).read_text())
    assert p2 + h2 + o2 == 1142 + t2 - p2, (p2 + h2 + o2, 1142 + t2 - p2)
    check_frontier(frontier1, rows2, o2)
    t3, p3, h3, o3, rows3 = parse_results(Path(res2).read_text())
    assert p3 + h3 + o3 == o2 + t3 - p3, (p3 + h3 + o3, o2 + t3 - p3)
    check_frontier(frontier2, rows3, o3)
    P1, H1 = hist_frac(rows1, 1), hist_frac(rows1, 2)
    P2, H2, O2 = hist_frac(rows2, 1), hist_frac(rows2, 2), hist_frac(rows2, 3)
    P3, H3, O3 = hist_frac(rows3, 1), hist_frac(rows3, 2), hist_frac(rows3, 3)
    # stage-2 forest must exactly reclassify the stage-1 open volume
    assert P3 + H3 + O3 == O2, (P3 + H3 + O3, O2)
    P, H, O = P1 + P2 + P3, H1 + H2 + H3, O3
    assert P + H + O == 1, (P + H + O)
    print('stage1 (G3031) exact passed fraction', P1, '=', float(P1))
    print('stage2 (G3033-SB resume) exact passed fraction', P2, '=', float(P2))
    print('stage3 (G3041-SB resume) exact passed fraction', P3, '=', float(P3))
    print('combined exact passed fraction', P, '=', float(P))
    print('combined exact reserved fraction', H, '=', float(H))
    print('combined exact open fraction', O, '=', float(O))
    print('combined percent excluded', 100 * float(P),
          'stage3 tests', t3, 'stage3 pass/reserve/open', p3, h3, o3,
          'exact tree and volume pass', flush=True)

if __name__ == '__main__':
    if sys.argv[1] == 'fresh': fresh(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'resume2': resume2(sys.argv[2], sys.argv[3], sys.argv[4], sys.argv[5], sys.argv[6])
    else: sys.exit('unknown mode')
