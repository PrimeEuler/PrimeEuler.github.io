"""All depth >=35 roots in the post-shallow frozen frontier (no gain filter)."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
p=Path('cone3134_resume_frontier.txt');J=json.loads(Path('cone3134_partition.json').read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==J['frontier_sha256']
rows=p.read_text().splitlines()
idx=[i for i,s in enumerate(rows) if int(s.split()[1])>=35]
Path('cone3135_selected_indices.txt').write_text('\n'.join(map(str,idx))+'\n')
Path('cone3135_selected_roots.txt').write_text('\n'.join(rows[i] for i in idx)+'\n')
depths=sorted(set(int(rows[i].split()[1]) for i in idx));Path('cone3135_depths.txt').write_text(','.join(map(str,depths))+'\n')
print('deep roots',len(idx),'depths',depths,'exact volume',sum(F(1,2**(int(rows[i].split()[1])+1)) for i in idx))
