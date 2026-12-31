"""Check all matched benchmark forests and exact moment aggregation."""
from cone3103_partition import *
D=defaultdict(lambda:[0,0]);old={}
for l in Path('cone3097_projected_orders.txt').read_text().splitlines():
    a=list(map(int,l.split()));k=tuple(a[:6]);D[k][0]+=a[-2];D[k][1]+=a[-1]
for l in Path('cone3027_projected_moments6.txt').read_text().splitlines():
    a=list(map(int,l.split()));old[tuple(a[:6])]=a[-2:]
assert set(D)==set(old) and len(D)==1390
assert all(D[k][0]<=old[k][0]<=old[k][1]<=D[k][1] for k in D)
print('aggregate 1390 coefficient intervals contain old G3027; max widening endpoints',max(max(old[k][0]-D[k][0],D[k][1]-old[k][1]) for k in old))
source=SOURCE.read_text().splitlines()
roots=Path('cone3099_benchmark_roots.txt').read_text().splitlines()
assert len(set(roots))==len(roots)==96 and set(roots)<=set(source)
for p in sorted(Path('.').glob('cone31*_bench_*_records.txt'))+sorted(Path('.').glob('cone3099_bench_*_records.txt')):
    by=defaultdict(list);V=defaultdict(F)
    for s in p.read_text().splitlines():
        i,c,*rest=s.split();i=int(i);ch,d,B=parse(' '.join(rest[:-1]));q,d0,R=parse(roots[i])
        assert ch==q and d>=d0 and all(a<=x<y<=b for (a,b),(x,y) in zip(R,B))
        if c=='P':assert F(float.fromhex(rest[-1]))>F(float(.000377))
        elif c=='L':assert islocal(ch,B)
        else:assert c=='O'
        by[i].append((c,B));V[c]+=vol(B)
    assert len(by)==96
    for i,s in enumerate(roots):ch,d,B=parse(s);assert Counter((c,Q) for c,_,Q in decode(encode(by[i],B),B,d))==Counter(by[i])
    assert sum(V.values())==sum(vol(parse(x)[2]) for x in roots)
    print(p.name,'P exact',V['P'],'percent',float(100*V['P']),'sha256',hashlib.sha256(p.read_bytes()).hexdigest())
