from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from cone3103_partition import parse,vol
# Benchmark totals only: production has separate exact forest certificates.
for p in sorted(Path('.').glob('cone3111_*_records.txt'))+[Path('cone3114_bench_records.txt')]+sorted(Path('.').glob('cone3117_bench*_records.txt')):
    V=defaultdict(F);n=0
    for line in p.read_text().splitlines():
        i,c,*rest=line.split()
        _,d,B=parse(' '.join(rest[:-1]));V[c]+=vol(B);n+=1
        if c=='P':assert F(float.fromhex(rest[-1]))>F(float(.000377))
    print(p,n,dict(V),float(100*V['P']))
