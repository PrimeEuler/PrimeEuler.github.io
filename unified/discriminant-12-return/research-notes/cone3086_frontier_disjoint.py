"""Verify the actual, pinned Sandbox open frontier and disjointness independently.
Use exact endpoints on a common dyadic integer lattice; no volume estimates."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json
N=1<<60
source=Path('cone3086_sandbox_frontier.txt')
assert hashlib.sha256(source.read_bytes()).hexdigest()=='3cf71c927d3cb044676f8062833436e93bf93afd0176c8210519b62fa0b8f16f'
def read(path):
    out={0:[],2:[]};tot=F(0);seen=set()
    for line in path.read_text().splitlines():
        c,d,*v=line.split();c,d=int(c),int(d)
        x=tuple(F(float.fromhex(s)) for s in v);mid,half=x[:4],x[4:]
        assert c in out and len(x)==8 and all(w>0 and abs(z)+w<=1 for z,w in zip(mid,half))
        assert __import__('math').prod(half)==F(1,2**d)
        p=tuple((int(N*(a-b)),int(N*(a+b))) for a,b in zip(mid,half))
        assert all(F(l,N)==a-b and F(h,N)==a+b for (l,h),a,b in zip(p,mid,half))
        assert (c,p) not in seen;seen.add((c,p));out[c].append(p);tot+=F(1,2**(d+1))
    return out,tot
def parse_old():
    p=Path('cone3033_frontier_resume500.txt')
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='6691c2a386acee00d78b461b34f8015a9d54eb7c5fbc24b81cd9d921ec86d957'
    return read(p)
ROOT=tuple((-N,N) for _ in range(4))
def tree(boxes,R):
    # Every box must lie within the current dyadic node.
    if not boxes:return None
    if len(boxes)==1:return boxes[0]
    for j,(l,h) in enumerate(R):
        m=(l+h)//2
        if m==l:continue
        if any(a<m<b for box in boxes for a,b in [box[j]]):continue
        L=[b for b in boxes if b[j][1]<=m];U=[b for b in boxes if b[j][0]>=m]
        assert len(L)+len(U)==len(boxes)
        RL=list(R);RU=list(R);RL[j]=(l,m);RU[j]=(m,h)
        return (j,m,tree(L,tuple(RL)),tree(U,tuple(RU)))
    raise AssertionError('no dyadic separating cut: overlapping or non-tree boxes')
def contained(T,b):
    if T is None:return False
    if isinstance(T[0],tuple):
        return all(l<=a<b0<=h for (l,h),(a,b0) in zip(T,b))
    j,m,L,U=T
    if b[j][1]<=m:return contained(L,b)
    if b[j][0]>=m:return contained(U,b)
    # A new leaf might straddle an arbitrary reconstruction cut even if
    # it belongs to an old leaf: old boxes themselves never straddle that cut;
    # so crossing it cannot be contained in one old leaf.
    return False
if __name__=='__main__':
    old,vo=parse_old();new,vn=read(source)
    assert sum(map(len,old.values()))==19524 and vo==1-F(103575781954673,1125899906842624)
    assert sum(map(len,new.values()))==42084 and vn==F(114125403572245,140737488355328)
    for c in (0,2):
        T=tree(old[c],ROOT)
        assert all(contained(T,b) for b in new[c])
        tree(new[c],ROOT)
        print('chart',c,'old',len(old[c]),'new',len(new[c]),'disjoint and contained in original open partition')
    print('new open volume',vn,'strict exclusion',1-vn,float(100*(1-vn)))
