"""General rational positive-frequency nodes; interpolation error/noise design.
All checks exact, candidate rational node families (not globally optimized).
"""
from fractions import Fraction as F
from math import factorial,prod
from cone2886_coherent_extrapolation import ceil_sqrt
from cone2887_coherent_derivative import bounds
def design(nodes):
    r=list(map(F,nodes));p=len(r);assert len(set(r))==p and min(r)>0 and max(r)==1
    a=[prod(-s/(t-s) for s in r if s!=t) for t in r]
    assert [sum(v*t**n for v,t in zip(a,r)) for n in range(p+1)]==[1]+[0]*(p-1)+[(-1)**(p-1)*prod(r)]
    I=prod(r)/factorial(p)
    S=ceil_sqrt(sum(v*v for v in a));Sj=ceil_sqrt(sum((v/t)**2 for v,t in zip(a,r)))
    return a,I,S,Sj
def checks(p,I,c):
    Te,Tk,Be,Bk,Je,Jk,Re,Rk=bounds(p,c)
    q=I*c**p
    pe=q*Te/2;pk=q*Tk/2
    A=1-42*pe
    if A<=0:return False,None
    K=456*q*(293*Re+Rk)
    return (42/A<43 and (289+42*pk)/A<293 and
            F(3,125)-pe-(F(9,25)+pe)/16>F(3,2500) and
            F(8,147)-q*Be>F(1,19) and K<F(1,2)),K
def choose(nodes):
    p=len(nodes);a,I,S,Sj=design(nodes)
    lo,hi=0,10**10
    while hi-lo>1:
        mid=(lo+hi)//2
        if checks(p,I,F(mid,10**9))[0]:lo=mid
        else:hi=mid
    c=F(lo*95//100,10**9)
    ok,K=checks(p,I,c);assert ok and c>0
    return c,K,S,Sj
def node_family(p,ratio=None):
    return [F(j,p) for j in range(1,p+1)] if ratio is None else [ratio**(p-j) for j in range(1,p+1)]
if __name__=='__main__':
    for p in (3,4,6,8):
        for ratio in (None,F(4,5),F(3,4),F(2,3),F(3,5),F(1,2)):
            r=node_family(p,ratio);c,K,S,Sj=choose(r)
            W=float(c)*.5**(1/p)
            # J operator bound at circular certificate edge
            print('p',p,'ratio',ratio,'c',c,'circular W',W,'S',float(S),'Sj',float(Sj),
                  'J dual@W',66*float(Sj)/W,'K',float(K),flush=True)
