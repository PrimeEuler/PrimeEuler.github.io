from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
import hashlib
source=Path('cone3105_resume_frontier.txt')
assert hashlib.sha256(source.read_bytes()).hexdigest()=='78c8a3ed5cd6d08c637eb9761b14a777c658025fb1a28982be1c07200dcc5410'
rows=source.read_text().splitlines()
by=defaultdict(list)
for i,s in enumerate(rows):by[int(s.split()[1])].append(i)
# Stratified across all charts and source order, fixed equally spaced sample per depth.
sel=sorted(j for d in range(10,15) for i,j in enumerate(by[d]) if i in {len(by[d])*k//32 for k in range(32)})
assert len(sel)==160
Path('cone3111_bench_indices.txt').write_text('\n'.join(map(str,sel))+'\n')
Path('cone3111_bench_roots.txt').write_text('\n'.join(rows[i] for i in sel)+'\n')
# Freeze production cohort before looking at benchmark results.
sel=[i for i,s in enumerate(rows) if int(s.split()[1])<=12]
assert len(sel)==1187
Path('cone3112_selected_indices.txt').write_text('\n'.join(map(str,sel))+'\n')
Path('cone3112_selected_roots.txt').write_text('\n'.join(rows[i] for i in sel)+'\n')
print('production roots',len(sel),'volume',float(100*sum(F(1,2**(int(rows[i].split()[1])+1)) for i in sel)))
