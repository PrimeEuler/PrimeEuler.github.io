#!/usr/bin/env python3
"""G3033-SB exact dyadic accounting (mirrors cone3032_upper_and_accounting.py).

Usage:
  cone3033_accounting.py fresh <results> <frontier>
      Verify a fresh two-chart cover (128 root tasks at depth 6):
      tree identity, frontier uniqueness/volume, fractions sum to 1.
  cone3033_accounting.py resume <g3031_results> <resume_results> <resume_frontier>
      Combine the G3031 accepted histogram with a resume run over the
      G3031 frontier (1142 root leaves): exact combined accepted /
      reserved / open fractions, tree identity for the resume forest,
      frontier uniqueness and volume.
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

def resume(g31, res, frontier):
    t1, p1, h1, o1, rows1 = parse_results(Path(g31).read_text())
    assert (t1, p1, h1, o1) == (256000, 127493, 0, 1142)
    t2, p2, h2, o2, rows2 = parse_results(Path(res).read_text())
    assert p2 + h2 + o2 == 1142 + t2 - p2, (p2 + h2 + o2, 1142 + t2 - p2)
    check_frontier(frontier, rows2, o2)
    P = hist_frac(rows1, 1) + hist_frac(rows2, 1)
    H = hist_frac(rows1, 2) + hist_frac(rows2, 2)
    O = hist_frac(rows2, 3)
    assert P + H + O == 1, (P + H + O)
    print('combined exact passed fraction', P, '=', float(P))
    print('combined exact reserved fraction', H, '=', float(H))
    print('combined exact open fraction', O, '=', float(O))
    print('combined percent excluded', 100 * float(P), 'resume tests', t2,
          'resume pass/reserve/open', p2, h2, o2, 'exact tree and volume pass', flush=True)

if __name__ == '__main__':
    if sys.argv[1] == 'fresh': fresh(sys.argv[2], sys.argv[3])
    elif sys.argv[1] == 'resume': resume(sys.argv[2], sys.argv[3], sys.argv[4])
    else: sys.exit('unknown mode')
