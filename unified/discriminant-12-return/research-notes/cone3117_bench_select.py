from pathlib import Path
from collections import defaultdict
import hashlib
p=Path('cone3105_resume_frontier.txt')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='78c8a3ed5cd6d08c637eb9761b14a777c658025fb1a28982be1c07200dcc5410'
s=p.read_text().splitlines()
d=defaultdict(list)
for i,l in enumerate(s):d[int(l.split()[1])].append(i)
sel=sorted(d[j][k*len(d[j])//32] for j in range(14,21) for k in range(32))
Path('cone3117_bench_indices.txt').write_text('\n'.join(map(str,sel))+'\n')
Path('cone3117_bench_roots.txt').write_text('\n'.join(s[i] for i in sel)+'\n')
