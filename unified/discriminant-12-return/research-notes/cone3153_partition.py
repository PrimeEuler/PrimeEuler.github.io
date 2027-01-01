"""Generic exact gain-only partition updater across a chain of frozen frontiers.
Parent JSON pins source SHA, exact open volume, and count. Selection rule is
explicitly supplied as a set of depths. A compact P/O/L dyadic tree for every
assigned root proves completeness even for wholly passed roots.
"""
from cone3103_partition import *
from cone3105_merge import sha,local_account
from cone3149_collar import collars
# This variant permits L on any cell wholly contained in an exact
# certified collar, not just the older smaller .03 reserve.
def islocal(ch,B):
    if ch!=2:return False
    Q=tuple((F(a,N),F(b,N)) for a,b in B)
    return any(all(a<=x<y<=b for (x,y),(a,b) in zip(Q,C)) for C in collars)
def loadforest(fn,source,allowed):
    r={}
    for s in Path(fn).read_text().splitlines():
        j,lo,code=s.split();j=int(j);assert j in allowed and j not in r
        ch,d,B=parse(source[j]);leaves=decode(code,B,d)
        if any(c=='P' for c,_,_ in leaves):assert F(float.fromhex(lo))>F(float(.000377))
        else:assert float.fromhex(lo)==0
        assert sum(vol(Q) for _,_,Q in leaves)==vol(B)
        assert all(c!='L' or islocal(ch,Q) for c,_,Q in leaves)
        r[j]=leaves
    assert set(r)==allowed
    return r
import argparse
ap=argparse.ArgumentParser()
ap.add_argument('source');ap.add_argument('parent');ap.add_argument('depths')
ap.add_argument('selection');ap.add_argument('raw');ap.add_argument('out')
ap.add_argument('--rebuild',action='store_true');a=ap.parse_args()
p=Path(a.source);parent=json.loads(Path(a.parent).read_text());assert sha(p)==parent['frontier_sha256']
source=p.read_text().splitlines();assert len(source)==parent['frontier_count']
before=F(*parent['gain_open'])
# parse every source cell exactly once, and pin source total.
parsed=[parse(s) for s in source]
assert sum(vol(B) for ch,d,B in parsed)==before
depths=set(map(int,a.depths.split(',')))
idx=[int(x) for x in Path(a.selection+'_indices.txt').read_text().splitlines()]
assert idx==[i for i,(_,d,_) in enumerate(parsed) if d in depths]
assert Path(a.selection+'_roots.txt').read_text().splitlines()==[source[i] for i in idx]
root=[parsed[i] for i in idx]
forest=Path(a.out+'_forest.txt');outj=Path(a.out+'_partition.json')
if not a.rebuild:
    by=defaultdict(list);lows=defaultdict(list)
    raw=Path(a.raw)
    for s in raw.read_text().splitlines():
        i,c,*rest=s.split();i=int(i);assert 0<=i<len(idx) and c in 'POL'
        ch,d,B=parse(' '.join(rest[:-1]));q,d0,R=root[i]
        assert ch==q and d>=d0 and all(x<=u<v<=y for (x,y),(u,v) in zip(R,B))
        low=F(float.fromhex(rest[-1]))
        if c=='P':assert low>F(float(.000377));lows[i].append(low)
        elif c=='L':assert islocal(ch,B) and low==0
        else:assert low==0
        by[i].append((c,B))
    assert len(by)==len(idx);tree=[]
    for i,j in enumerate(idx):
        ch,d,B=root[i];code=encode(by[i],B)
        assert Counter((c,Q) for c,_,Q in decode(code,B,d))==Counter(by[i])
        tree.append(f'{j} {float(min(lows[i],default=F(0))).hex()} {code}')
    forest.write_text('\n'.join(tree)+'\n')
    rawsha=sha(raw)
else:rawsha=json.loads(outj.read_text())['raw_sha256']
by=loadforest(str(forest),source,set(idx))
added=F(0);V=defaultdict(F);cnt=Counter();new=[];front=[]
for i,s in enumerate(source):
    if i not in by:front.append(s);continue
    ch,d,Q=parsed[i]
    for c,dd,R in by[i]:
        cnt[c]+=1;V[c]+=vol(R)
        if c=='P':added+=vol(R)
        else:new.append(emit(ch,dd,R))
front+=new
after=sum(vol(parse(s)[2]) for s in front)
assert sum(V.values())==sum(vol(B) for ch,d,B in root)
assert after==before-added
assert len(front)==len(set(front))==len(source)-len(idx)+cnt['O']+cnt['L']
out=Path(a.out+'_resume_frontier.txt');out.write_text('\n'.join(front)+'\n')
print('roots',len(idx),'terminal counts',dict(cnt),'volumes',dict(V))
print('strict added',added,float(100*added),'total strict',1-after,float(100*(1-after)),'gain-open',float(100*after),'leaf count',len(front))
def pair(x):return [x.numerator,x.denominator]
J={'source_sha256':sha(p),'raw_sha256':rawsha,'forest_sha256':sha(forest),'frontier_sha256':sha(out),'selection_depths':sorted(depths),'selected_roots':len(idx),'terminals':dict(cnt),'terminal_volumes':{k:pair(v) for k,v in V.items()},'added':pair(added),'gain_excluded':pair(1-after),'gain_open':pair(after),'frontier_count':len(front)}
J.update(local_account(front,1-after))
if a.rebuild:assert J==json.loads(outj.read_text())
else:outj.write_text(json.dumps(J,indent=2)+'\n')
print(J)
