"""All gain-open cells of G3151, with no numerical filtering."""
from pathlib import Path
from fractions import Fraction as F
import hashlib,json
p=Path('cone3151_resume_frontier.txt');J=json.loads(Path('cone3151_partition.json').read_text())
assert hashlib.sha256(p.read_bytes()).hexdigest()==J['frontier_sha256']=='4a54579d272eaeef1ac975dddee2185ddfa6bc7f4e1fed9206f23e7acb07b962'
rows=p.read_text().splitlines();assert len(rows)==45015
Path('cone3154_selected_indices.txt').write_text('\n'.join(map(str,range(len(rows))))+'\n')
Path('cone3154_selected_roots.txt').write_text('\n'.join(rows)+'\n')
d=sorted(set(int(s.split()[1]) for s in rows));Path('cone3154_depths.txt').write_text(','.join(map(str,d))+'\n')
print('all roots',len(rows),'depths',d)
