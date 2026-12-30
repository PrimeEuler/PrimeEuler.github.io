"""Exact disjoint accounting: intersect audited G3033 open frontier with
certified canonical chart-2 collars. Local-resolved is not a gain-only exclusion.
"""
from fractions import Fraction as F
from pathlib import Path
from math import prod
import json,hashlib,sys
S=1<<160
front=Path('cone3033_frontier_resume500.txt')
assert hashlib.sha256(front.read_bytes()).hexdigest()=='6691c2a386acee00d78b461b34f8015a9d54eb7c5fbc24b81cd9d921ec86d957'
old=F(103575781954673,1125899906842624)
prefix=sys.argv[1] if len(sys.argv)>1 else 'cone3066'
collars=[]
for name in ('aligned','separated'):
    C=json.loads(Path(prefix+'_'+name+'_certificate.json').read_text())
    box=tuple((F(a,S),F(b,S)) for a,b in C['canonical_box'])
    assert len(box)==4 and all(-1<=a<b<=1 for a,b in box)
    collars.append(box)
def intersection(a,b):
    return prod(max(F(0),min(y,v)-max(x,u)) for (x,y),(u,v) in zip(a,b))/32
assert intersection(*collars)==0
unique=set();tot=F(0);over=[F(0),F(0)];n=[0,0]
for line in front.read_text().splitlines():
    a=line.split();chart,d=map(int,a[:2]);q=tuple(F(float.fromhex(v)) for v in a[2:])
    assert chart in (0,2) and len(q)==8
    c,w=q[:4],q[4:]
    assert all(v>0 and abs(x)+v<=1 for x,v in zip(c,w))
    assert prod(w)==F(1,2**d)
    assert (chart,q) not in unique;unique.add((chart,q))
    vol=prod(w)/2;tot+=vol
    if chart!=2:continue
    box=tuple((x-v,x+v) for x,v in zip(c,w))
    vv=[intersection(box,b) for b in collars]
    assert sum(vv)<=vol
    for i,v in enumerate(vv):
        over[i]+=v;n[i]+=bool(v)
assert len(unique)==19524 and tot==1-old
for name,box,v,nleaf in zip(('aligned','separated'),collars,over,n):
    vol=prod(b-a for a,b in box)/32
    assert 0<=v<=vol
    print(prefix,name,'intersection leaves',nleaf,'entire collar fraction',vol,'open part',v,'fraction open',float(v/vol),'newly local-resolved percent',100*float(v),flush=True)
resolved=old+sum(over);remaining=1-resolved
assert remaining>=0
print('old gain-excluded',old,100*float(old),'percent')
print('new local-resolved contribution',sum(over),100*float(sum(over)),'percent')
print('combined resolved',resolved,100*float(resolved),'percent')
print('remaining unresolved',remaining,100*float(remaining),'percent')
# Avoid committing the large pinned frontier mirror; exact source hash above suffices.
Path(prefix+'_frontier_account.json').write_text(json.dumps({
    'source_frontier_sha256':hashlib.sha256(front.read_bytes()).hexdigest(),
    'gain_excluded':[old.numerator,old.denominator],
    'local_open_intersections':[[v.numerator,v.denominator] for v in over],
    'intersected_leaf_counts':n,'resolved':[resolved.numerator,resolved.denominator],
    'unresolved':[remaining.numerator,remaining.denominator]},indent=2)+'\n')
