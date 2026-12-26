"""Quantitative exact immersion margin using Plucker normalized derivative.
Rounded common-scale Bernstein intervals, exact determinant tests."""
import numpy as np
import sympy as s
from fractions import Fraction as F
from cone2860_plucker import minors,u,v,d
from cone2863_immersion_certificate import bern_common,triples,det
from cone2868_denominator_cover import bisect,scale
from cone2858_bernstein_gain import minsq
def build(south):
    P=[p.exquo(s.Poly(d,u,v)) for p in minors(south)]
    Bs=[bern_common(q) for p in P for q in (p,p.diff(u),p.diff(v))]
    m=max(abs(q) for B in Bs for row in B for q in row)
    lo=np.array([[[scale*q//m for q in row] for row in B] for B in Bs],dtype=np.int64)
    hi=np.array([[[-((-scale*q)//m) for q in row] for row in B] for B in Bs],dtype=np.int64)
    return lo,hi
def cover(south,A,target=F(1,10)):
    todo=[((-F(1),F(1),-F(1),F(1)),A,0)]
    ok=out=sp=dep=0
    while todo:
        (a,b,c,e),B,depth=todo.pop();dep=max(dep,depth)
        if minsq(a,b)+minsq(c,e)>1:out+=1;continue
        lo,hi=B;L=list(map(int,lo.min(axis=(1,2))));H=list(map(int,hi.max(axis=(1,2))))
        I=[list(zip(L[i:i+3],H[i:i+3])) for i in range(0,45,3)]
        norms=[sum(max(abs(row[j][0]),abs(row[j][1]))**2 for row in I) for j in range(3)]
        rhs=norms[0]**2*(norms[1]+norms[2])*target.numerator**2
        den=target.denominator**2
        M=np.array([[(x+y)/scale for x,y in row] for row in I])
        scores=np.abs(np.linalg.det(M[triples]))
        ss=0
        for ii in np.argsort(scores)[-48:][::-1]:
            i,j,k=triples[ii];l,h=det(I[i],I[j],I[k])
            ss+=max(0,l,-h)**2
            if ss*den>rhs:break
        if ss*den>rhs:ok+=1;continue
        if depth>=28:
            print('unresolved box',south,[float(v) for v in (a,b,c,e)],flush=True);return None
        j=0 if b-a>=e-c else 1;S=bisect(B,j)
        if j==0:
            m=(a+b)/2;boxes=[(a,m,c,e),(m,b,c,e)]
        else:
            m=(c+e)/2;boxes=[(a,b,c,m),(a,b,m,e)]
        for box,V in zip(boxes,S):todo.append((box,V,depth+1))
        sp+=1
        if sp%2000==0:print('progress',south,sp,ok,out,dep,flush=True)
    assert ok+out==sp+1
    return ok,out,sp,dep
if __name__=='__main__':
    for south in (False,True):
        A=build(south);result=cover(south,A)
        print('chart',south,'target normalized Plucker chart gain 1/10',result,flush=True)
        assert result is not None
    print('physical unit tangent normalized Plucker gain > 1/20; projector Frobenius gain > sqrt(2)/20')
