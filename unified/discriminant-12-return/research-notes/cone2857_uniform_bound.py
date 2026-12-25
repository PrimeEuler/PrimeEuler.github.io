"""Exact rational interval cover of S² for a normalized single-plane
directional determinant, then conservative all-plane singular bound."""
from fractions import Fraction as F
from math import sqrt
def I(x):return (F(x),F(x))
def add(a,b):return a[0]+b[0],a[1]+b[1]
def neg(a):return -a[1],-a[0]
def sub(a,b):return add(a,neg(b))
def mul(a,b):
    p=[x*y for x in a for y in b];return min(p),max(p)
def sq(a):
    return (F(0) if a[0]<=0<=a[1] else min(a[0]**2,a[1]**2),max(a[0]**2,a[1]**2))
def abslo(a):return F(0) if a[0]<=0<=a[1] else min(abs(a[0]),abs(a[1]))
one=I(1)
def det(x,y,z):
    xp=add(one,x);y2=sq(y)
    P=add(add(sq(xp),mul(I(3),mul(mul(xp,sub(x,I(4))),y2))),mul(I(6),sq(y2)))
    return mul(mul(z,xp),P)
def certify(target):
    stack=[(((-F(1),F(1)),)*3,0)];accepted=0;outside=0;split=0;maxdepth=0
    while stack:
        Q,depth=stack.pop()
        maxdepth=max(maxdepth,depth)
        norm=add(add(sq(Q[0]),sq(Q[1])),sq(Q[2]))
        if norm[0]>1 or norm[1]<1:outside+=1;continue
        low=max(abslo(det(Q[i],Q[(i+1)%3],Q[(i+2)%3])) for i in range(3))
        if low>=target:accepted+=1;continue
        j=max(range(3),key=lambda k:Q[k][1]-Q[k][0]);a,b=Q[j];m=(a+b)/2
        assert depth<50, (Q,depth,low)
        for v in ((a,m),(m,b)):
            B=list(Q);B[j]=v;stack.append((tuple(B),depth+1))
        split+=1
    assert accepted+outside==split+1
    return accepted,outside,split,maxdepth
if __name__=='__main__':
    # Exact covering proof: all boxes either exclude unit sphere using
    # rational squared norm or show one cyclic determinant >= 1/1048576.
    target=F(1,1048576);print('target',target,'accepted/outside/split/max depth',certify(target),flush=True)
    # |E_ij|<=1 for unit amplitude each transverse polarization;
    # termwise H4 bound 16, H5 bound 9; ||H||F <= sqrt(674)<26.
    assert 2*(16**2+9**2)<26**2
    print('unweighted stacked normalized coefficient singular lower bound',target/26)
