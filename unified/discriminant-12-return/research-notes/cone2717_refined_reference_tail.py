"""Sharp rational-integer tail for exact-initial reference.
Uses outward interval coefficient enclosures on 0<=j<=K and old Bessel bound outside K.
"""
from cone2716_reference_interval import fhe
from cone2713_pair_tail import rational,ceil,floor,upp,product
from cone2708_anchor_bounds import tail
from fractions import Fraction as F
from mpmath import iv
from functools import lru_cache
K=512;scale=10**18
@lru_cache(None)
def series(a,k):
    lo=[];hi=[]
    for j in range(K+1):
        v=fhe(6,a,j)
        if k=='D':v=iv.mpf(36)/a**2*(fhe(4,a,j)-fhe(5,a,j))
        if k=='qF':v*=iv.mpf(j)/2
        l,h=map(rational,abs(v*(1+(j>0)))._mpi_)
        lo.append(max(0,floor(l*scale)));hi.append(ceil(h*scale))
    return lo,hi,F(sum(hi),scale)+F(tail(k,a,K))
def pt(ts,J):
    s=[series(a,k) for a,k in ts]
    return product(v[2] for v in s)-product(F(sum(v[0][:J+1]),scale) for v in s)
def sharp(J):
    A=pt([(1,'F'),(2,'D'),(1,'F')],J)/100
    B=pt([(1,'D'),(2,'F'),(1,'F')],J)/100
    C=pt([(1,'qF'),(2,'qF'),(1,'F')],J)/400
    return F(3,2)*(16*(A+B)+14*C)
if __name__=='__main__':
    for J in (32,47,64,96,128,256):
        print('J',J,'sharp reference bound',upp(sharp(J)),flush=True)
