"""All still-open depth<21 cells from frozen G3147."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
p=Path('cone3147_resume_frontier.txt');J=json.loads(Path('cone3147_partition.json').read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==J['frontier_sha256']=='2facce146abeb2eed27985b55dd3ba0c9a45f419d454a4836cc6661b6eca7abe'
rows=p.read_text().splitlines()
idx=[i for i,s in enumerate(rows) if int(s.split()[1])<21]
d=sorted(set(int(rows[i].split()[1]) for i in idx))
Path('cone3148_selected_indices.txt').write_text('\n'.join(map(str,idx))+'\n')
Path('cone3148_selected_roots.txt').write_text('\n'.join(rows[i] for i in idx)+'\n')
Path('cone3148_depths.txt').write_text(','.join(map(str,d))+'\n')
print('coarse roots',len(idx),'assigned volume (%)',float(100*sum(F(1,2**(int(rows[i].split()[1])+1)) for i in idx)),'depths',d)
