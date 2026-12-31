#!/usr/bin/env python3
"""Merge the G3041-SB resume runs into cone3041_resume500_results.txt
and cone3041_resume500_frontier.txt.

The resume was executed as chunk0 (277 G3031 ancestors, tracked run)
plus 73 batches of 12 ancestors each (the remaining 865), because
long-running processes on this machine are killed unpredictably;
each batch is an independent invocation of
  cone3041_shift_cover resume <batch_leaves> <batch_anc> 500 50 \
      0.000377 0.03 <batch_frontier>
over a disjoint subset of the G3033 frontier leaves (grouped by
their G3031 ancestor).  This script sums the totals and depth
histograms and concatenates the frontiers.
"""
import re
from collections import defaultdict
from pathlib import Path

files = ['chunk0_results.txt'] + [f'batch{k}_results.txt' for k in range(73)]
tot = [0, 0, 0, 0]
low = float('inf')
rows = defaultdict(lambda: [0, 0, 0])
wall = 0.0; shift = 0.0; na = 0
for fn in files:
    s = Path(fn).read_text()
    m = re.search(r'tests (\d+) pass (\d+) reserved (\d+) unresolved (\d+) min accepted (\S+)', s)
    t, p, h, o = map(int, m.groups()[:4])
    tot[0] += t; tot[1] += p; tot[2] += h; tot[3] += o
    low = min(low, float(m.group(5)))
    for d, a, b, c in re.findall(r'depth (\d+) pass (\d+) reserve (\d+) open (\d+)', s):
        r = rows[int(d)]; r[0] += int(a); r[1] += int(b); r[2] += int(c)
    m2 = re.search(r'anchor translation total seconds (\S+) anchors built (\d+) wall seconds (\S+)', s)
    if m2:
        shift += float(m2.group(1)); na += int(m2.group(2)); wall += float(m2.group(3))
P = sum(a / 2 ** (d + 1) for d, (a, b, c) in rows.items())
H = sum(b / 2 ** (d + 1) for d, (a, b, c) in rows.items())
O = sum(c / 2 ** (d + 1) for d, (a, b, c) in rows.items())
out = [f'target 0.000377 reserve halfwidth 0.029999999999999999 tests {tot[0]} pass {tot[1]} reserved {tot[2]} unresolved {tot[3]} min accepted {low!r}']
for d in sorted(rows):
    a, b, c = rows[d]
    if a or b or c:
        out.append(f'depth {d} pass {a} reserve {b} open {c}')
out.append(f'passed volume {P!r} reserved volume {H!r} open volume {O!r}')
out.append(f'anchor translation total seconds {shift!r} anchors built {na} wall seconds (sum over chunk0 + 73 batches) {wall!r}')
Path('cone3041_resume500_results.txt').write_text('\n'.join(out) + '\n')
with open('cone3041_resume500_frontier.txt', 'w') as f:
    f.write(Path('chunk0_frontier.txt').read_text())
    for k in range(73):
        f.write(Path(f'batch{k}_frontier.txt').read_text())
print('\n'.join(out))
