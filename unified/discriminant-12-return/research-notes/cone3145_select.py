"""All fine cells in the frozen G3144 frontier, without numerical gain filtering."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import hashlib,json
p=Path('cone3144_resume_frontier.txt');J=json.loads(Path('cone3144_partition.json').read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==J['frontier_sha256']=='c69c9b9a7d1c33bd5b96a4331975a3b8e62a870650bf3d64033aa06042c402f4'
rows=p.read_text().splitlines()
idx=[i for i,s in enumerate(rows) if int(s.split()[1])>=21]
d=sorted(set(int(rows[i].split()[1]) for i in idx))
Path('cone3145_selected_indices.txt').write_text('\n'.join(map(str,idx))+'\n')
Path('cone3145_selected_roots.txt').write_text('\n'.join(rows[i] for i in idx)+'\n')
Path('cone3145_depths.txt').write_text(','.join(map(str,d))+'\n')
print('fine roots',len(idx),'assigned volume (%)',float(100*sum(F(1,2**(int(rows[i].split()[1])+1)) for i in idx)),'depths',d)
print('other depths',Counter(int(s.split()[1]) for s in rows if int(s.split()[1])<21))
