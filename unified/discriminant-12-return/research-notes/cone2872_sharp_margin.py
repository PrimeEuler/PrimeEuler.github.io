"""Sharpen G2868 normalized inverse margin by enclosing numerator and
Plucker norm square on the same charts/patches. Exact integer outward rounding."""
import sympy as s
import numpy as np
from fractions import Fraction as F
from cone2868_denominator_cover import chart,bisect,scale
from cone2863_immersion_certificate import bern_common
from cone2858_bernstein_gain import minsq,u,v,d
from cone2867_rational_inverse import inverse_x
from cone2866_direction_polynomial import plucker
def initial(poly):
    B=bern_common(poly,n=28)
    m=max(abs(q) for row in B for q in row);assert m>0
    lo=np.array([[scale*q//m for q in row] for row in B],dtype=np.int64)
    hi=np.array([[-((-scale*q)//m) for q in row] for row in B],dtype=np.int64)
    assert np.all(lo<=hi) and np.max(np.abs(lo))<=scale and np.max(np.abs(hi))<=scale
    return lo,hi,m
def build(south,den):
    D=s.Poly(d,u,v)
    ps=[chart(p,south)*D**(7-p.total_degree()) for p in plucker()]
    norm=sum((p*p for p in ps),s.Poly(0,u,v))
    Q=[chart(q,south)*D**(14-q.total_degree()) for q in den]
    return [initial(p) for p in Q+[norm]]
def cover(A,ratios,target):
    # both Q and norm correspond to d^14 times the physical polynomials.
    # Their Bernstein common L² factor cancels, as does the 2^60 scale.
    M=A[-1][2]
    factors=[F(m,M)/F(sum(abs(c) for c in ar+br)) for (_,_,m),(ar,br) in zip(A[:-1],ratios)]
    todo=[((-F(1),F(1),-F(1),F(1)),(np.stack([a for a,b,m in A]),np.stack([b for a,b,m in A])),0)]
    ok=out=sp=dep=0;bound=None
    while todo:
        (a,b,c,e),B,depth=todo.pop();dep=max(depth,dep)
        if minsq(a,b)+minsq(c,e)>1:out+=1;continue
        lo,hi=B;upper=int(hi[-1].max());assert upper>0
        scores=[max(0,int(l),-int(h))*f/upper for l,h,f in zip(lo[:-1].min(axis=(1,2)),hi[:-1].max(axis=(1,2)),factors)]
        best=max(scores)
        if best>target:ok+=1;bound=best if bound is None else min(bound,best);continue
        if depth>=24:
            print('unresolved at depth24',float(best),'box',[float(t) for t in (a,b,c,e)],flush=True)
            return None
        j=0 if b-a>=e-c else 1;S=bisect(B,j)
        if j==0:
            m=(a+b)/2;boxes=[(a,m,c,e),(m,b,c,e)]
        else:
            m=(c+e)/2;boxes=[(a,b,c,m),(a,b,m,e)]
        for box,V in zip(boxes,S):todo.append((box,V,depth+1))
        sp+=1
    assert ok+out==sp+1 and bound>target
    return (ok,out,sp,dep,float(bound))
if __name__=='__main__':
    _,ratios,den=inverse_x()
    for south in (False,True):
        A=build(south,den)
        for target in (F(1,20000),F(1,40000),F(1,50000)):
            r=cover(A,ratios,target)
            print('south',south,'target',target,'cert',r,flush=True)
            if r is not None:break
