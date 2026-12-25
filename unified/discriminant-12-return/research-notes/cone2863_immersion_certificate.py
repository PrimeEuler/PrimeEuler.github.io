"""Exact projective immersion on entire real sphere via interval Bernstein.
All decisions accepting/excluding rectangles use integer/Fraction arithmetic.
Float midpoints only choose which 3x3 minors to try first."""
import sympy as s
import numpy as np
from math import comb,lcm
from fractions import Fraction as F
from itertools import combinations
from cone2860_plucker import minors,u,v,d
from cone2858_bernstein_gain import split,minsq
triples=np.array(list(combinations(range(15),3)),dtype=int)
def bern_common(P,n=14):
    # same positive denominator multiplier for all polynomials & derivatives
    L=lcm(*(comb(n,i) for i in range(n+1)))
    W=[[comb(i,j)*(L//comb(n,j)) if j<=i else 0 for j in range(n+1)] for i in range(n+1)]
    pw=[[0]*(n+1) for _ in range(n+1)]
    for (a,b),c in P.terms():
        assert a<=n and b<=n
        for i in range(a+1):
            ci=int(c)*comb(a,i)*2**i*(-1)**(a-i)
            for j in range(b+1):pw[i][j]+=ci*comb(b,j)*2**j*(-1)**(b-j)
    A=[[sum(W[i][k]*pw[k][j] for k in range(i+1)) for j in range(n+1)] for i in range(n+1)]
    return [[sum(W[j][k]*A[i][k] for k in range(j+1)) for j in range(n+1)] for i in range(n+1)]
def add(a,b):return a[0]+b[0],a[1]+b[1]
def sub(a,b):return a[0]-b[1],a[1]-b[0]
def mul(a,b):
    z=[x*y for x in a for y in b];return min(z),max(z)
def det(a,b,c):
    return add(sub(mul(a[0],sub(mul(b[1],c[2]),mul(b[2],c[1]))),mul(a[1],sub(mul(b[0],c[2]),mul(b[2],c[0])))),mul(a[2],sub(mul(b[0],c[1]),mul(b[1],c[0]))))
def certify(south):
    P=[p.exquo(s.Poly(d,u,v)) for p in minors(south)]
    arrays=[bern_common(q) for p in P for q in (p,p.diff(u),p.diff(v))]
    todo=[((-F(1),F(1),-F(1),F(1)),arrays,0)]
    ok=out=sp=dep=0
    while todo:
        (a,b,c,e),Bs,depth=todo.pop();dep=max(depth,dep)
        if minsq(a,b)+minsq(c,e)>1:out+=1;continue
        bounds=[(min(map(min,B)),max(map(max,B))) for B in Bs]
        I=[bounds[i:i+3] for i in range(0,len(bounds),3)]
        # shared integer rescaling keeps midpoint conversion safe
        scale=max(abs(x) for pair in bounds for x in pair) or 1
        M=np.array([[(x+y)/scale for x,y in row] for row in I])
        scores=np.abs(np.linalg.det(M[triples]))
        passed=False
        for ii in np.argsort(scores)[-16:][::-1]:
            i,j,k=triples[ii];l,h=det(I[i],I[j],I[k])
            if l>0 or h<0:passed=True;break
        if passed:ok+=1;continue
        assert depth<24,(a,b,c,e,depth,ok,out,sp)
        j=0 if b-a>=e-c else 1
        S=[split(B,j) for B in Bs]
        if j==0:
            m=(a+b)/2;boxes=[(a,m,c,e),(m,b,c,e)]
        else:
            m=(c+e)/2;boxes=[(a,b,c,m),(a,b,m,e)]
        for ix,box in enumerate(boxes):todo.append((box,[x[ix] for x in S],depth+1))
        sp+=1
        if sp%100==0:print('progress',south,sp,ok,out,dep,flush=True)
    assert ok+out==sp+1
    print('chart south',south,'accepted outside splits depth',ok,out,sp,dep,flush=True)
if __name__=='__main__':
    for south in False,True:certify(south)
    print('exact projective immersion: rank [P,Pu,Pv]=3 throughout real sphere')
