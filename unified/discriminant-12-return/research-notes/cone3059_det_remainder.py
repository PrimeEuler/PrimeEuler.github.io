"""Exact dyadic l1 determinant remainder using extended polynomial determinant.
H=H6+E, ||E_ij||_l1<=tau_ij; all error degrees >=7.
For each permutation telescope the four factors, one E at a time;
this bounds the full error in coefficient l1 including degrees 7..10.
"""
from cone3052_adaptive_allocation import *
from itertools import permutations,combinations_with_replacement
M10=[tuple(seq.count(i) for i in range(4)) for n in range(11) for seq in combinations_with_replacement(range(4),n)]
assert len(M10)==1001
def extended(face,gram_prefix="cone3050",det_prefix="cone3059"):
    name='aligned' if face else 'separated'
    if gram_prefix=="cone3050":
        H,tails,p,old=raw(face)
    else:
        H={};tails={};seen=set()
        for line in Path(gram_prefix+'_'+name+'_taylor.txt').read_text().splitlines():
            i,j,k,*z=line.split();i,j,k=map(int,(i,j,k))
            assert (i,j,k) not in seen;seen.add((i,j,k));key=i,j
            if k<0:tails[key]=tuple(ri('0x0p+0',a).b for a in z)
            else:H.setdefault(key,{})[multi[k]]=Z(ri(*z[:2]),ri(*z[2:]))
        assert len(H)==11 and len(tails)==11 and all(len(m)==210 for m in H.values())
        p={e:z.r for e,z in H[4,4].items()};old=F(tails[4,4][0],S)
        for e in [zero]+[eunit(i) for i in range(3 if face else 4)]:
            a=p.pop(e);assert a.a<=0<=a.b
        if face:assert p[eunit(3)].b<0
    out={};ptail=None
    for line in Path(det_prefix+'_'+name+'_det.txt').read_text().splitlines():
        i,j,k,*z=line.split();assert i==j=='4';k=int(k)
        if k<0:ptail=F(ri('0x0p+0',z[0]).b,S)
        else:
            assert M10[k] not in out;out[M10[k]]=ri(*z[:2])
    assert len(out)==1001 and ptail is not None
    # Low polynomial of full det equals polynomial det of H6 at <=6;
    # intersect the two certified enclosures, then retain old exact cancellations.
    for e in p:
        p[e]=I.raw(max(p[e].a,out[e].a),min(p[e].b,out[e].b))
    high=[sum(ab(z) for e,z in out.items() if sum(e)==n) for n in range(7,11)]
    assert all(x>=0 for x in high)
    return H,tails,p,old,high,ptail
def rem(data,r):
    H,tails,p,old,high,ptail=data
    # Bound coefficient norm at radius r, but factor r^7 from every telescoping term.
    d={ij:sum((ab(z.r)+ab(z.i))*r**sum(e) for e,z in P.items()) for ij,P in H.items() if ij!=(4,4)}
    eps={ij:F(sum(tails[ij]),S) for ij in d}
    err=F(0)
    for perm in permutations(range(4)):
        ix=[tuple(sorted((i,j))) for i,j in enumerate(perm)]
        for k in range(4):
            val=eps[ix[k]]
            for j in range(4):
                if j<k:val*=d[ix[j]]+eps[ix[j]]*r**7
                elif j>k:val*=d[ix[j]]
            err+=val
    extra=sum(h*r**i for i,h in enumerate(high))+ptail*r**4
    return min(old,err+extra),err,extra
if __name__=='__main__':
    for face in [True,False]:
        data=extended(face)
        for r in [F(1,2),F(3,4),F(1)]:
            total,err,extra=rem(data,r)
            print('aligned' if face else 'separated','rho',float(r),'old',float(data[3]),'new',float(total),'analytic H error',float(err),'polynomial high',float(extra),'gain',float(data[3]/total),flush=True)
