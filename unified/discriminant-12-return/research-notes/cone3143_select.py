"""Frozen G3139 frontier: the entire depth 18--20 cohort."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
p=Path('cone3139_resume_frontier.txt')
J=json.loads(Path('cone3139_partition.json').read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==J['frontier_sha256']=='604b2b15296bcb8934f2c3bef4bfb2c50cacb468bb7449aa8a4e1e3e071a67ea'
rows=p.read_text().splitlines();assert len(rows)==63289
idx=[i for i,s in enumerate(rows) if int(s.split()[1]) in (18,19,20)]
Path('cone3143_selected_indices.txt').write_text('\n'.join(map(str,idx))+'\n')
Path('cone3143_selected_roots.txt').write_text('\n'.join(rows[i] for i in idx)+'\n')
print('roots',len(idx),'exact assigned',sum(F(1,2**(int(rows[i].split()[1])+1)) for i in idx),'percentage',float(100*sum(F(1,2**(int(rows[i].split()[1])+1)) for i in idx)))
