"""Exact sphere monomial majorants and parity derivative bound, G3109."""
from fractions import Fraction as F
from collections import defaultdict
from math import isqrt,prod
from pathlib import Path
from functools import lru_cache
S=1<<60
def sqrtup(f,scale=1<<80):
    f=F(f); n=isqrt((f.numerator*scale*scale)//f.denominator)
    if F(n*n,scale*scale)<f:n+=1
    assert F(n*n,scale*scale)>=f
    return F(n,scale)
@lru_cache(None)
def monsq(e):
    d=sum(e)
    return prod(F(a,d)**a for a in e if a)
@lru_cache(None)
def bounds(e):
    m=sqrtup(monsq(e))
    g=sqrtup(sum(a*a*monsq(tuple(b-int(j==i) for j,b in enumerate(e))) for i,a in enumerate(e) if a))
    return m,g+2*m
rows=[list(map(int,l.split())) for l in Path('cone3097_projected_orders.txt').read_text().splitlines()]
old=[int(l.split()[1]) for l in Path('cone3098_order_tail_results.txt').read_text().splitlines()]
with open('cone3109_amgm_tail_table.txt','w') as out:
    for k in range(7):
        C=defaultdict(lambda:[0,0])
        for x,y,z,e,r,im,j,a,b in rows:
            if j<=k:continue
            v=C[x,y,z,e,r,im];v[0]+=a;v[1]+=b
        D=defaultdict(F)
        for (x,y,z,e,r,im),(a,b) in C.items():
            m,g=bounds((x,y,z));v=F(max(abs(a),abs(b)),S)
            D[r,im,0]+=v*m;D[r,im,1]+=v*g
        R=sqrtup(8*sum(v*v for v in D.values()),S)
        n=int(R*S);assert n<=old[k]
        print(k,n,float(R),sum(x[6]<=k for x in rows),file=out)
        print(k,'old',float(F(old[k],S)),'new',float(R),'ratio',float(F(old[k],n)) if n else 1)
