"""Exact depth-volume stratification of the authenticated G3033 frontier.
Scheduling information only; no new proof from a shallow/deep leaf."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import hashlib
p=Path('cone3033_frontier_resume500.txt')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='6691c2a386acee00d78b461b34f8015a9d54eb7c5fbc24b81cd9d921ec86d957'
C=Counter(int(line.split()[1]) for line in p.read_text().splitlines())
V=sum(F(n,2**(d+1)) for d,n in C.items())
assert sum(C.values())==19524 and V==F(1022324124887951,1125899906842624)
for d in [8,9,10,11,12,13,14,16,20,50]:
    n=sum(C[k] for k in C if k<=d);v=sum(F(C[k],2**(k+1)) for k in C if k<=d)
    print('max depth',d,'cumulative leaves',n,'global volume',v,'percentage points',100*float(v),'share of open',100*float(v/V))
