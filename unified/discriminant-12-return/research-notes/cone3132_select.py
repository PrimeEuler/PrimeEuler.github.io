"""Select all residual depth11/12 cells of frozen G3129 frontier."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
p=Path('cone3129_resume_frontier.txt');J=json.loads(Path('cone3129_partition.json').read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==J['frontier_sha256']=='97469d9473c6c62c211959d9c3563f4ed6612fd5ac51426928b3d52a224edd34'
rows=p.read_text().splitlines();idx=[i for i,x in enumerate(rows) if int(x.split()[1]) in (11,12)]
Path('cone3132_selected_indices.txt').write_text('\n'.join(map(str,idx))+'\n')
Path('cone3132_selected_roots.txt').write_text('\n'.join(rows[i] for i in idx)+'\n')
assert Path('cone3132_selected_roots.txt').read_bytes()==Path('cone3128_shallow_roots.txt').read_bytes()
print('depth11/12 roots',len(idx),'volume',float(100*sum(F(1,2**(int(rows[i].split()[1])+1)) for i in idx)))
