"""Compare Gram and scalar norm certificates on near-local and exterior cells."""
from cone3149_collar import *
from pathlib import Path
p=Path('cone3147_resume_frontier.txt');assert sha(p)=='2facce146abeb2eed27985b55dd3ba0c9a45f419d454a4836cc6661b6eca7abe'
rows=p.read_text().splitlines()
local=[];ext=[];fine=[];distance=[[],[]]
for i,s in enumerate(rows):
    ch,d,B=parse(s)
    if d<21:continue
    k,_,_=classify(s)
    if k!='E':local.append(i)
    else:
        ext.append(i)
        if ch==2:
            Q=tuple((F(a,N),F(b,N)) for a,b in B)
            for j,C in enumerate(collars):
                dist=max(max(F(0),a-y,x-b) for (x,y),(a,b) in zip(Q,C))
                distance[j].append((dist,i))
near=set(i for D in distance for _,i in sorted(D)[:64])
other=[i for i in ext if i not in near]
sel=sorted(set(local)|near|{other[k*len(other)//128] for k in range(128)})
Path('cone3149_bench_indices.txt').write_text('\n'.join(map(str,sel))+'\n')
Path('cone3149_bench_roots.txt').write_text('\n'.join(rows[i] for i in sel)+'\n')
print('local-intersecting',len(local),'nearest 64 each',len(near),'total benchmark',len(sel))
