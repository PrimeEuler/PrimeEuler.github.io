"""Merge two disjoint explicit assignments of the pinned G3041-SB frontier.
The compact P/O/L forest retains wholly accepted roots and exact partitions.
Replay mode forms the same frontier using only certified forest data."""
from cone3103_partition import *
import sys,base64,gzip
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def encode_second(source,idx):
    by=defaultdict(list);lows=defaultdict(list);V=defaultdict(F);cnt=Counter()
    raw=Path('cone3104_records.txt')
    for s in raw.read_text().splitlines():
        i,c,*rest=s.split();i=int(i);assert 0<=i<len(idx) and c in 'POL'
        ch,d,B=parse(' '.join(rest[:-1]));q,d0,R=parse(source[idx[i]])
        assert ch==q and d>=d0 and all(a<=x<y<=b for (a,b),(x,y) in zip(R,B))
        low=F(float.fromhex(rest[-1]))
        if c=='P':assert low>F(float(.000377));lows[i].append(low)
        elif c=='L':assert islocal(ch,B)
        else:assert low==0
        by[i].append((c,B));V[c]+=vol(B);cnt[c]+=1
    assert len(by)==len(idx)
    tree=[]
    for i,j in enumerate(idx):
        ch,d,B=parse(source[j]);code=encode(by[i],B)
        assert Counter((c,Q) for c,_,Q in decode(code,B,d))==Counter(by[i])
        tree.append(f'{j} {float(min(lows[i],default=F(0))).hex()} {code}')
    p=Path('cone3105_forest.txt');p.write_text('\n'.join(tree)+'\n')
    return sha(raw),cnt,V
def loadforest(fn,source,allowed):
    p=Path(fn)
    if not p.exists():
        p.write_bytes(gzip.decompress(base64.b64decode(Path(fn.replace('.txt','_gz_b64.txt')).read_text())))
    r={}
    for s in p.read_text().splitlines():
        j,lo,code=s.split();j=int(j);assert j in allowed and j not in r
        ch,d,B=parse(source[j]);leaves=decode(code,B,d)
        if any(c=='P' for c,_,_ in leaves):assert F(float.fromhex(lo))>F(float(.000377))
        else:assert float.fromhex(lo)==0
        assert sum(vol(Q) for _,_,Q in leaves)==vol(B)
        assert all(c!='L' or islocal(ch,Q) for c,_,Q in leaves)
        r[j]=leaves
    assert set(r)==allowed
    return r
def inter(a,b):return prod(max(F(0),min(y,v)-max(x,u)) for (x,y),(u,v) in zip(a,b))/32
def local_account(front,newaccepted):
    S=1<<160
    boxes=[]
    for name in ('aligned','separated'):
        C=json.loads(Path('cone3091_'+name+'_certificate.json').read_text())
        boxes.append(tuple((F(a,S),F(b,S)) for a,b in C['canonical_box']))
    assert inter(*boxes)==0
    v=[F(0),F(0)];n=[0,0]
    for s in front:
        ch,_,B=parse(s)
        if ch!=2:continue
        Q=tuple((F(a,N),F(b,N)) for a,b in B)
        a=[inter(Q,b) for b in boxes];assert sum(a)<=vol(B)
        for i,x in enumerate(a):v[i]+=x;n[i]+=bool(x)
    assert all(x<=prod(b-a for a,b in B)/32 for x,B in zip(v,boxes))
    resolved=newaccepted+sum(v)
    print('local intersect counts',n,'local addition percentage points',float(100*sum(v)),'combined resolved',float(100*resolved),'remaining',float(100*(1-resolved)))
    return {'local_intersection':[[x.numerator,x.denominator] for x in v],'local_leaf_counts':n,'combined_resolved':[resolved.numerator,resolved.denominator]}
if __name__=='__main__':
    source=SOURCE.read_text().splitlines()
    A={i for i,s in enumerate(source) if int(s.split()[1])<=11}
    B={i for i,s in enumerate(source) if int(s.split()[1]) in (12,13)}
    assert not A&B and len(A)==1243 and len(B)==2940
    idx=[int(x) for x in Path('cone3104_selected_indices.txt').read_text().splitlines()]
    assert idx==sorted(B) and Path('cone3104_selected_roots.txt').read_text().splitlines()==[source[i] for i in idx]
    if '--rebuild' not in sys.argv:
        rawsha,cnt,V=encode_second(source,idx);print('second batch raw sha',rawsha,'counts',dict(cnt),'volumes',dict(V),flush=True)
    else:rawsha=json.loads(Path('cone3105_merge.json').read_text())['second_raw_sha256']
    a=loadforest('cone3103_forest.txt',source,A)
    assert sha('cone3103_forest.txt')=='adff7611e1cca089060c500f2d440f702df159aabcc396491677159efa91daa7'
    b=loadforest('cone3105_forest.txt',source,B)
    by={**a,**b};assert len(by)==4183
    gains=[F(0),F(0)];open0=[];open1=[];counts=Counter()
    for j,s in enumerate(source):
        if j not in by:open0.append(s);continue
        ch,d,Q=parse(s)
        for c,dd,R in by[j]:
            counts[c]+=1
            if c=='P':gains[int(j in B)]+=vol(R)
            else:open1.append(emit(ch,dd,R))
    assert gains[0]==F(572575,4194304)
    before=F(114125403572245,140737488355328)
    open_=open0+open1
    after=sum(vol(parse(s)[2]) for s in open_);assert after==before-sum(gains)
    assert len(open_)==len(source)-len(by)+counts['O']+counts['L'] and len(set(open_))==len(open_)
    p=Path('cone3105_resume_frontier.txt');p.write_text('\n'.join(open_)+'\n')
    print('first/second added',gains,[float(100*x) for x in gains],'strict excluded',1-after,float(100*(1-after)),'gain-open',after,float(100*after),'open leaf count',len(open_))
    out={'source_sha256':SHA,'first_forest_sha256':sha('cone3103_forest.txt'),'second_forest_sha256':sha('cone3105_forest.txt'),'second_raw_sha256':rawsha,'frontier_sha256':sha(p),'selected_roots':len(by),'terminal_counts':dict(counts),'new_gain_excluded':[[g.numerator,g.denominator] for g in gains],'gain_excluded':[(1-after).numerator,(1-after).denominator],'gain_open':[after.numerator,after.denominator],'frontier_count':len(open_)}
    out.update(local_account(open_,1-after))
    if '--rebuild' in sys.argv:assert out==json.loads(Path('cone3105_merge.json').read_text())
    else:Path('cone3105_merge.json').write_text(json.dumps(out,indent=2)+'\n')
    print(out)
