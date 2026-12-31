from pathlib import Path
from collections import Counter
from fractions import Fraction as F
import hashlib,json
p=Path('cone3113_resume_frontier.txt')
J=json.loads(Path('cone3113_partition.json').read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==J['frontier_sha256']=='d91c9228d8cf74e3b8f69b47a7a13f03da5ae0ed1ee9349b4cbf5da3e6465069'
rows=p.read_text().splitlines()
idx=[i for i,s in enumerate(rows) if int(s.split()[1])==13]
Path('cone3118_selected_indices.txt').write_text('\n'.join(map(str,idx))+'\n')
Path('cone3118_selected_roots.txt').write_text('\n'.join(rows[i] for i in idx)+'\n')
print('depth13 roots',len(idx),'volume',float(100*F(len(idx),2**14)))
