"""Per-root exact tree certificate and global disjoint update.
Reconstruct from terminal boxes; compact forest records permit exact replay
of all partitions, even wholly accepted roots. Numerical P lower inequalities
are separately reproduced by the C++ runner."""
from fractions import Fraction as F
from pathlib import Path
from collections import defaultdict,Counter
from math import prod
import hashlib,json
N=1<<60
SOURCE=Path('cone3086_sandbox_frontier.txt')
SHA='3cf71c927d3cb044676f8062833436e93bf93afd0176c8210519b62fa0b8f16f'
assert hashlib.sha256(SOURCE.read_bytes()).hexdigest()==SHA
def parse(s):
    a=s.split();ch,d=map(int,a[:2]);assert ch in (0,2) and 0<=d<=60
    m,w=[[F(float.fromhex(x)) for x in a[k:k+4]] for k in (2,6)]
    assert all(t>0 and abs(c)+t<=1 for c,t in zip(m,w)) and prod(w)==F(1,2**d)
    B=tuple((int(N*(c-t)),int(N*(c+t))) for c,t in zip(m,w))
    assert all(F(x,N)==c-t and F(y,N)==c+t for (x,y),c,t in zip(B,m,w))
    return ch,d,B
def emit(ch,d,B):
    m=[float(F(a+b,2*N)).hex() for a,b in B];w=[float(F(b-a,2*N)).hex() for a,b in B]
    s=' '.join([str(ch),str(d),*m,*w]);assert parse(s)==(ch,d,B);return s
def vol(B):return F(prod(b-a for a,b in B),32*N**4)
def split(B,k):
    a,b=B[k];m=(a+b)//2;assert a<m<b and (a+b)%2==0
    L=list(B);R=list(B);L[k]=(a,m);R[k]=(m,b);return tuple(L),tuple(R)
def encode(rows,B):
    assert rows
    if len(rows)==1:
        kind,Q=rows[0];assert Q==B
        return kind
    for k,(a,b) in enumerate(B):
        m=(a+b)//2
        if any(x<m<y for _,q in rows for x,y in [q[k]]):continue
        L=[v for v in rows if v[1][k][1]<=m];R=[v for v in rows if v[1][k][0]>=m]
        if not L or not R:continue
        assert len(L)+len(R)==len(rows)
        U,V=split(B,k);return str(k)+encode(L,U)+encode(R,V)
    raise AssertionError('not a full dyadic partition')
def decode(code,B,d):
    it=iter(code)
    def walk(B,d):
        c=next(it)
        if c in 'POL':yield c,d,B;return
        assert c in '0123'
        L,R=split(B,int(c));yield from walk(L,d+1);yield from walk(R,d+1)
    r=list(walk(B,d));assert next(it,None) is None;return r
def islocal(ch,B):
    if ch!=2:return False
    centers=[['.07957169249','-.07716614991','-.89663429039','1.'],['-.03992269','-.11944161','.92229074','.91171582']]
    h=F(float(.03))
    return any(all(max(abs(F(a,N)-F(float(c))),abs(F(b,N)-F(float(c))))<=h for (a,b),c in zip(B,cen)) for cen in centers)
if __name__=='__main__':
    source=SOURCE.read_text().splitlines();idx=[int(x) for x in Path('cone3102_selected_indices.txt').read_text().splitlines()]
    assert idx==[i for i,s in enumerate(source) if int(s.split()[1])<=11]
    assert Path('cone3102_selected_roots.txt').read_text().splitlines()==[source[i] for i in idx]
    by=defaultdict(list);lows=defaultdict(list);counts=Counter();V=defaultdict(F)
    raw=Path('cone3102_records.txt')
    for s in raw.read_text().splitlines():
        i,c,*rest=s.split();i=int(i);assert 0<=i<len(idx) and c in 'POL'
        ch,d,B=parse(' '.join(rest[:-1]));q,d0,R=parse(source[idx[i]])
        assert ch==q and d>=d0 and all(a<=x<y<=b for (a,b),(x,y) in zip(R,B))
        assert vol(B)==F(1,2**(d+1))
        low=F(float.fromhex(rest[-1]))
        if c=='P':assert low>F(float(.000377));lows[i].append(low)
        elif c=='L':assert islocal(ch,B)
        else:assert low==0
        by[i].append((c,B));counts[c]+=1;V[c]+=vol(B)
    assert len(by)==len(idx)
    allopen=[];newlines=[];tree=[]
    pos={x:i for i,x in enumerate(idx)}
    for j,s in enumerate(source):
        if j not in pos:allopen.append(s);continue
        i=pos[j];ch,d,B=parse(s)
        code=encode(by[i],B)
        leaves=decode(code,B,d)
        assert Counter((c,Q) for c,_,Q in leaves)==Counter(by[i])
        assert sum(vol(Q) for _,_,Q in leaves)==vol(B)
        minlo=min(lows[i],default=F(0))
        tree.append(f'{j} {float(minlo).hex()} {code}')
        for c,dd,Q in leaves:
            if c!='P':newlines.append(emit(ch,dd,Q))
    # Untouched plus new gain-open: L kept open to avoid double count.
    allopen+=newlines
    Path('cone3103_forest.txt').write_text('\n'.join(tree)+'\n')
    p=Path('cone3103_resume_frontier.txt');p.write_text('\n'.join(allopen)+'\n')
    before=F(114125403572245,140737488355328);selected=sum(vol(parse(source[i])[2]) for i in idx)
    assert sum(V.values())==selected
    after=sum(vol(parse(s)[2]) for s in allopen);assert before-after==V['P']
    assert len(allopen)==len(source)-len(idx)+counts['O']+counts['L']
    assert len(set(allopen))==len(allopen)
    print('roots',len(idx),'selected volume',selected,float(100*selected))
    print('terminal counts',dict(counts),'exact volumes',dict(V))
    print('strict added',V['P'],float(100*V['P']),'strict total',1-after,float(100*(1-after)))
    print('frontier',len(allopen),'open',after,float(100*after))
    sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
    J={'source_sha256':SHA,'raw_terminal_sha256':sha(raw),'forest_sha256':sha('cone3103_forest.txt'),'frontier_sha256':sha(p),'selected_roots':len(idx),'terminals':dict(counts),'selected':[selected.numerator,selected.denominator],'added':[V['P'].numerator,V['P'].denominator],'gain_excluded':[(1-after).numerator,(1-after).denominator],'gain_open':[after.numerator,after.denominator],'frontier_count':len(allopen)}
    Path('cone3103_partition.json').write_text(json.dumps(J,indent=2)+'\n');print(J)
