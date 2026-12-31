"""Exact complete forest certificate for the frozen G3113 frontier."""
from cone3103_partition import *
from cone3105_merge import sha,local_account,loadforest
import sys
p=Path('cone3113_resume_frontier.txt');assert sha(p)=='d91c9228d8cf74e3b8f69b47a7a13f03da5ae0ed1ee9349b4cbf5da3e6465069'
source=p.read_text().splitlines();assert len(source)==62361
before=F(49028966631445,140737488355328)
assert sum(vol(parse(s)[2]) for s in source)==before
idx=[int(x) for x in Path('cone3118_selected_indices.txt').read_text().splitlines()]
assert idx==[i for i,s in enumerate(source) if int(s.split()[1])==13]
assert Path('cone3118_selected_roots.txt').read_text().splitlines()==[source[i] for i in idx]
if '--rebuild' not in sys.argv:
    by=defaultdict(list);lows=defaultdict(list);cnt=Counter()
    raw=Path('cone3118_records.txt')
    for s in raw.read_text().splitlines():
        i,c,*rest=s.split();i=int(i);assert 0<=i<len(idx) and c in 'POL'
        ch,d,B=parse(' '.join(rest[:-1]));q,d0,R=parse(source[idx[i]])
        assert ch==q and d>=d0 and all(a<=x<y<=b for (a,b),(x,y) in zip(R,B))
        low=F(float.fromhex(rest[-1]))
        if c=='P':assert low>F(float(.000377));lows[i].append(low)
        elif c=='L':assert islocal(ch,B) and low==0
        else:assert low==0
        by[i].append((c,B));cnt[c]+=1
    assert len(by)==len(idx);tree=[]
    for i,j in enumerate(idx):
        ch,d,B=parse(source[j]);code=encode(by[i],B)
        assert Counter((c,Q) for c,_,Q in decode(code,B,d))==Counter(by[i])
        tree.append(f'{j} {float(min(lows[i],default=F(0))).hex()} {code}')
    Path('cone3119_forest.txt').write_text('\n'.join(tree)+'\n')
    rawsha=sha(raw)
else:rawsha=json.loads(Path('cone3119_partition.json').read_text())['raw_sha256']
by=loadforest('cone3119_forest.txt',source,set(idx))
added=F(0);V=defaultdict(F);cnt=Counter();new=[];front=[]
for i,s in enumerate(source):
    if i not in by:front.append(s);continue
    ch,d,Q=parse(s)
    for c,dd,R in by[i]:
        cnt[c]+=1;V[c]+=vol(R)
        if c=='P':added+=vol(R)
        else:new.append(emit(ch,dd,R))
front+=new
after=sum(vol(parse(s)[2]) for s in front)
assert sum(V.values())==sum(vol(parse(source[i])[2]) for i in idx)
assert after==before-added
assert len(front)==len(set(front))==len(source)-len(idx)+cnt['O']+cnt['L']
out=Path('cone3119_resume_frontier.txt');out.write_text('\n'.join(front)+'\n')
print('roots',len(idx),'terminal counts',dict(cnt),'volumes',dict(V))
print('strict added',added,float(100*added),'total strict',1-after,float(100*(1-after)),'gain-open',float(100*after),'leaf count',len(front))
def pair(x):return [x.numerator,x.denominator]
J={'source_sha256':sha(p),'raw_sha256':rawsha,'forest_sha256':sha('cone3119_forest.txt'),'frontier_sha256':sha(out),'selected_roots':len(idx),'terminals':dict(cnt),'terminal_volumes':{k:pair(v) for k,v in V.items()},'added':pair(added),'gain_excluded':pair(1-after),'gain_open':pair(after),'frontier_count':len(front)}
J.update(local_account(front,1-after))
if '--rebuild' in sys.argv:assert J==json.loads(Path('cone3119_partition.json').read_text())
else:Path('cone3119_partition.json').write_text(json.dumps(J,indent=2)+'\n')
print(J)
