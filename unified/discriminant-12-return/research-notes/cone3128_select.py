"""Selection for depth15 of the new, exact G3127 frontier."""
from pathlib import Path
from fractions import Fraction as F
from collections import Counter
import hashlib,json
p=Path('cone3127_resume_frontier.txt');J=json.loads(Path('cone3127_partition.json').read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==J['frontier_sha256']=='556970458bfac59c02f04857803b8b4ed97e4f7883057dc9163ce2a5beaaf0fe'
rows=p.read_text().splitlines()
idx=[i for i,x in enumerate(rows) if int(x.split()[1])==15]
Path('cone3128_selected_indices.txt').write_text('\n'.join(map(str,idx))+'\n')
Path('cone3128_selected_roots.txt').write_text('\n'.join(rows[i] for i in idx)+'\n')
print('depth15 roots',len(idx),'volume',float(100*F(len(idx),2**16)))
