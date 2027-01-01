"""Noncertifying center SVD diagnostic; compare depth strata and local collars.
This is not an exclusion or counterexample proof; it directs future exact work."""
import numpy as np
from pathlib import Path
from fractions import Fraction as F
import subprocess,hashlib,json
p=Path('cone3119_resume_frontier.txt')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='b33ccb1fc3e271f404b1b7004bfb3cced59ff038af7688d4b625f78a7fece838'
rows=p.read_text().splitlines();idx=[i for i,s in enumerate(rows) if int(s.split()[1])>=35]
m=np.array([[float.fromhex(s) for s in rows[i].split()[2:6]] for i in idx])
ch=np.array([int(rows[i].split()[0]) for i in idx])
dep=np.array([int(rows[i].split()[1]) for i in idx])
cen=[]
for name in ('aligned','separated'):
    q=json.loads(Path(f'cone3091_{name}_certificate.json').read_text())
    box=np.array(q['canonical_box'],dtype=float)/float(1<<160)
    cen.append(box)
local=np.zeros(len(idx),bool)
for box in cen:local|=(ch==2)&np.all((m>=box[:,0])&(m<=box[:,1]),axis=1)
inp=''.join(str(c)+' '+' '.join(format(x,'.17g') for x in q)+'\n' for c,q in zip(ch,m))
r=subprocess.run(['./cone3108_probe'],input=inp,text=True,capture_output=True,check=True)
a=np.fromstring(r.stdout,sep=' ').reshape(len(idx),2,32,4,4)
v=np.linalg.svd(a[:,:,:,:,0]+1j*a[:,:,:,:,1],compute_uv=False)[:,:,-1]
for sel,label in ((np.ones(len(idx),bool),'all'),(local,'inside collars'),(~local,'outside collars'),(dep==50,'depth50')):
    if not np.any(sel):continue
    print(label,'count',sum(sel),'gain2 min/max',min(v[sel,0]),max(v[sel,0]),'gain6 min/max',min(v[sel,1]),max(v[sel,1]),'gain6 < threshold',sum(v[sel,1]<.000377))
print('deep full-order smallest points')
for j in np.argsort(v[:,1])[:12]:
    print(idx[j],dep[j],ch[j],*m[j],v[j,0],v[j,1],bool(local[j]))
# rank by approximate gain only for diagnostic use, not certificate
np.savez('cone3131_deep_probe_arrays.npz',indices=idx,chart=ch,depth=dep,centers=m,inside=local,gain=v)
