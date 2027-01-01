"""Freeze all depth16 and 17 roots after the complete deep-cap clearance."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
p=Path('cone3136_resume_frontier.txt');J=json.loads(Path('cone3136_partition.json').read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==J['frontier_sha256']
rows=p.read_text().splitlines()
idx=[i for i,s in enumerate(rows) if int(s.split()[1]) in (16,17)]
Path('cone3138_selected_indices.txt').write_text('\n'.join(map(str,idx))+'\n')
Path('cone3138_selected_roots.txt').write_text('\n'.join(rows[i] for i in idx)+'\n')
print('depth16/17 roots',len(idx),'volume',float(100*sum(F(1,2**(int(rows[i].split()[1])+1)) for i in idx)))
