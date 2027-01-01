"""Frozen new source and matched scope for current continuation."""
from pathlib import Path
from collections import defaultdict
from fractions import Fraction as F
import hashlib
p=Path('cone3119_resume_frontier.txt')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b33ccb1fc3e271f404b1b7004bfb3cced59ff038af7688d4b625f78a7fece838'
rows=p.read_text().splitlines();assert len(rows)==66077
D=defaultdict(list)
for i,s in enumerate(rows):D[int(s.split()[1])].append(i)
def save(stem,idx):
    idx=sorted(idx);assert len(set(idx))==len(idx)
    Path(stem+'_indices.txt').write_text('\n'.join(map(str,idx))+'\n')
    Path(stem+'_roots.txt').write_text('\n'.join(rows[i] for i in idx)+'\n')
    print(stem,len(idx),float(100*sum(F(1,2**(int(rows[i].split()[1])+1)) for i in idx)))
# fixed depth-14 production cohort and independent stratified benchmark
save('cone3124_bench',[D[d][k*len(D[d])//32] for d in range(14,21) for k in range(32)])
save('cone3126_selected',D[14])
# difficult narrow cells: do NOT assume gain failure just from depth.
save('cone3125_narrow_bench',[D[d][k*len(D[d])//24] for d in range(21,29) for k in range(24)])
save('cone3128_shallow',[i for d in (11,12) for i in D[d]])
