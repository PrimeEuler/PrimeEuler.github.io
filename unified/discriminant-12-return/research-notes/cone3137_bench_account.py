from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
from cone3103_partition import parse,vol
for stem in ('cone3124_bench','cone3125_grouped','cone3125_narrow','cone3130_shallow'):
    for p in sorted(Path('.').glob(stem+'*_records.txt')):
        V=defaultdict(F);n=0
        for line in p.read_text().splitlines():
            i,c,*rest=line.split();_,d,B=parse(' '.join(rest[:-1]));V[c]+=vol(B);n+=1
            if c=='P':assert F(float.fromhex(rest[-1]))>F(float(.000377))
        print(p,n,dict(V),float(100*V['P']))
