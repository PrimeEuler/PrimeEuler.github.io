"""Exact all-sphere cover for rational inverse denominator family.
Rounded Bernstein integer intervals: outward rounding at every half-step,
with exact int64 arithmetic proven bounded by 2^61 (no float acceptance).
Each polynomial has independent positive initial scaling."""
import sympy as s
import numpy as np
from fractions import Fraction as F
from math import comb,lcm
from cone2867_rational_inverse import inverse_x
from cone2863_immersion_certificate import bern_common
from cone2858_bernstein_gain import minsq,u,v,d,kn
scale=1<<60
def chart(poly,south):
    D=s.Poly(d,u,v);K=[s.Poly(t,u,v) for t in kn]
    if south:K[1]=-K[1];K[2]=-K[2]
    n=poly.total_degree()
    KP=[[p**i for i in range(n+1)] for p in K];DP=[D**i for i in range(n+1)]
    P=s.Poly(0,u,v)
    for m,c in poly.terms():
        P+=c*DP[n-sum(m)]*KP[0][m[0]]*KP[1][m[1]]*KP[2][m[2]]
    return P
def initial(poly):
    B=bern_common(poly,n=26)
    den=max(abs(q) for row in B for q in row)
    assert den>0
    lo=np.array([[scale*q//den for q in row] for row in B],dtype=np.int64)
    hi=np.array([[-((-scale*q)//den) for q in row] for row in B],dtype=np.int64)
    assert np.all(lo<=hi) and np.max(np.abs(lo))<=scale and np.max(np.abs(hi))<=scale
    return lo,hi,den
def bisect(B,axis):
    # arrays layout (poly, u, v), transpose to split last dim
    lo,hi=B
    if axis==0:lo=lo.transpose(0,2,1);hi=hi.transpose(0,2,1)
    n=lo.shape[-1]-1
    leftlo=np.empty_like(lo);lefthi=np.empty_like(hi);rightlo=np.empty_like(lo);righthi=np.empty_like(hi)
    leftlo[...,0]=lo[...,0];lefthi[...,0]=hi[...,0]
    rightlo[...,n]=lo[...,n];righthi[...,n]=hi[...,n]
    for j in range(1,n+1):
        # addition magnitude <= 2^61; +1 safe. Both outputs remain within initial magnitude.
        lo=(lo[...,:-1]+lo[...,1:])//2
        hi=(hi[...,:-1]+hi[...,1:]+1)//2
        leftlo[...,j]=lo[...,0];lefthi[...,j]=hi[...,0];rightlo[...,n-j]=lo[...,-1];righthi[...,n-j]=hi[...,-1]
    if axis==0:return [(a.transpose(0,2,1),b.transpose(0,2,1)) for a,b in [(leftlo,lefthi),(rightlo,righthi)]]
    return [(leftlo,lefthi),(rightlo,righthi)]
def cover(arrays,south,ratios):
    A=(np.stack([a for a,b,c in arrays]),np.stack([b for a,b,c in arrays]))
    L=lcm(*(comb(26,i) for i in range(27)))
    # |Q(k)| on disk >= normalized interval * scale denominator / L^2 / 2^13.
    # Q(p_unit)=Q(k)/||p(k)||^2 and ||p(k)|| <= 1011.
    factors=[F(c,scale*L**2*2**13*1011**2)/F(sum(abs(t) for t in ar+br)) for (_,_,c),(ar,br) in zip(arrays,ratios)]
    bound=None
    todo=[((-F(1),F(1),-F(1),F(1)),A,0)]
    ok=out=sp=dep=0;witness=np.zeros(len(arrays),dtype=np.int64)
    while todo:
        (a,b,c,e),B,depth=todo.pop();dep=max(depth,dep)
        if minsq(a,b)+minsq(c,e)>1:out+=1;continue
        lo,hi=B
        cert=(lo.min(axis=(1,2))>0)|(hi.max(axis=(1,2))<0)
        if np.any(cert):
            scores=[max(0,int(l),-int(h))*f for l,h,f in zip(lo.min(axis=(1,2)),hi.max(axis=(1,2)),factors)]
            best=max(scores);assert best>0
            ix=scores.index(best);witness[ix]+=1;ok+=1
            bound=best if bound is None else min(bound,best)
            continue
        assert depth<30,(south,a,b,c,e,depth,ok,out,sp)
        j=0 if b-a>=e-c else 1
        S=bisect(B,j)
        if j==0:
            m=(a+b)/2;boxes=[(a,m,c,e),(m,b,c,e)]
        else:
            m=(c+e)/2;boxes=[(a,b,c,m),(a,b,m,e)]
        for box,V in zip(boxes,S):todo.append((box,V,depth+1))
        sp+=1
        if sp%1000==0:print('progress',south,sp,ok,out,dep,flush=True)
    assert ok+out==sp+1
    print('chart south',south,'accepted outside splits depth',ok,out,sp,dep,'witness counts',[int(n) for n in witness],flush=True)
    assert bound is not None and bound>0
    print('normalized denominator margin',float(bound),flush=True)
    return bound
if __name__=='__main__':
    _,ratios,den=inverse_x()
    bounds=[]
    for south in False,True:
        print('building chart',south,flush=True)
        arrays=[initial(chart(p,south)) for p in den]
        bounds.append(cover(arrays,south,ratios))
    print('certified: some exact k_x denominator nonzero at every real unit direction')
    bound=min(bounds)
    # choose a conservative decimal power from exact rational comparison
    j=0
    while F(1,10**j)>=bound:j+=1
    print('strict normalized margin > 1e-'+str(j),flush=True)
