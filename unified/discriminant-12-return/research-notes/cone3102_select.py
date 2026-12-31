"""Deterministic assignments from pinned open frontier."""
from pathlib import Path
from collections import defaultdict
import hashlib
p=Path('cone3086_sandbox_frontier.txt')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='3cf71c927d3cb044676f8062833436e93bf93afd0176c8210519b62fa0b8f16f'
rows=p.read_text().splitlines();D=defaultdict(list)
for l in rows:
    c,d=map(int,l.split()[:2]);D[c,d].append(l)
out=[]
for c in (0,2):
    for d in range(9,17):
        a=sorted(D[c,d]);k=min(6,len(a))
        out.extend(a[(2*i+1)*len(a)//(2*k)] for i in range(k))
assert len(out)==96
Path('cone3099_benchmark_roots.txt').write_text('\n'.join(out)+'\n')
for gate,fn in ((3102,lambda d:d<=11),(3104,lambda d:d in (12,13))):
    pick=[(i,x) for i,x in enumerate(rows) if fn(int(x.split()[1]))]
    Path(f'cone{gate}_selected_roots.txt').write_text('\n'.join(x for i,x in pick)+'\n')
    Path(f'cone{gate}_selected_indices.txt').write_text('\n'.join(str(i) for i,x in pick)+'\n')
    print(gate,len(pick),hashlib.sha256(Path(f'cone{gate}_selected_roots.txt').read_bytes()).hexdigest())
