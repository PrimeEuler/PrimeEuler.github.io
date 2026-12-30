"""Degree-8 full-retarded Gram, determinant of retained Gram through degree 12.
Independent entry-vs-polynomial analytic remainder as in G3059."""
from cone3059_det_remainder import *
D8=8;R8=F(1,32)
def multi_n(n):
    return [tuple(seq.count(i) for i in range(4)) for d in range(n+1) for seq in combinations_with_replacement(range(4),d)]
M8=multi_n(8);M12=multi_n(12)
assert len(M8)==495 and len(M12)==1820
def read8(face):
    name='aligned' if face else 'separated';H={};tails={};seen=set()
    for line in Path('cone3067_'+name+'_taylor.txt').read_text().splitlines():
        i,j,k,*z=line.split();i,j,k=map(int,(i,j,k))
        assert (i,j,k) not in seen;seen.add((i,j,k));key=i,j
        if k<0:tails[key]=tuple(ri('0x0p+0',a).b for a in z);assert all(t>=0 for t in tails[key])
        else:H.setdefault(key,{})[M8[k]]=Z(ri(*z[:2]),ri(*z[2:]))
    assert len(H)==11 and len(tails)==11 and all(len(m)==495 for m in H.values())
    return H,tails
def extended8(face):
    name='aligned' if face else 'separated';H,tails=read8(face)
    p={e:z.r for e,z in H[4,4].items()};old=F(tails[4,4][0],S)
    for e in [zero]+[eunit(i) for i in range(3 if face else 4)]:
        a=p.pop(e);assert a.a<=0<=a.b
    if face:assert p[eunit(3)].b<0
    out={};ptail=None
    for line in Path('cone3069_'+name+'_det.txt').read_text().splitlines():
        i,j,k,*z=line.split();assert i==j=='4';k=int(k)
        if k<0:ptail=F(ri('0x0p+0',z[0]).b,S)
        else:
            assert M12[k] not in out;out[M12[k]]=ri(*z[:2])
    assert len(out)==1820 and ptail is not None
    for e in p:p[e]=I.raw(max(p[e].a,out[e].a),min(p[e].b,out[e].b))
    high=[sum(ab(z) for e,z in out.items() if sum(e)==n) for n in range(9,13)]
    return H,tails,p,old,high,ptail
def rem8(data,r):
    H,tails,p,old,high,ptail=data
    d={ij:sum((ab(z.r)+ab(z.i))*r**sum(e) for e,z in P.items()) for ij,P in H.items() if ij!=(4,4)}
    eps={ij:F(sum(tails[ij]),S) for ij in d};err=F(0)
    for perm in permutations(range(4)):
        ix=[tuple(sorted((i,j))) for i,j in enumerate(perm)]
        for k in range(4):
            val=eps[ix[k]]
            for j in range(4):
                if j<k:val*=d[ix[j]]+eps[ix[j]]*r**9
                elif j>k:val*=d[ix[j]]
            err+=val
    extra=sum(h*r**i for i,h in enumerate(high))+ptail*r**4
    return min(old,err+extra),err,extra
def corner8(H,tails,r):
    def entry(i,j):
        key=min(i,j),max(i,j);M=H[key]
        rad=sum((ab(z.r)+ab(z.i))*r**sum(e) for e,z in M.items() if e!=zero)+F(sum(tails[key]),S)*r**9
        return M[zero],rad
    return min(F(entry(i,i)[0].r.a,S)-entry(i,i)[1]-sum(ab(entry(i,j)[0].r)+ab(entry(i,j)[0].i)+entry(i,j)[1] for j in range(1,4) if j!=i) for i in range(1,4))
def replay(face,data):
    H=data[0];old=extended(face,'cone3061','cone3061')[0];n=0
    for key,M in old.items():
        for e,z in M.items():
            inter_z(H[key][e],z*2**sum(e));n+=1
    assert n==2310
    print('aligned' if face else 'separated','cross-scale/degree coefficient overlaps',n,flush=True)
if __name__=='__main__':
    for face in [True,False]:
        data=extended8(face);replay(face,data)
        for r in [F(1,2),F(3,4),F(1)]:
            tau,err,extra=rem8(data,r);name='aligned' if face else 'separated'
            print(name,'rho',float(r),'old',float(data[3]),'new',float(tau),'entry',float(err),'high polynomial',float(extra),'B lower',float(corner8(data[0],data[1],r)),flush=True)
