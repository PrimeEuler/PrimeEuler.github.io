"""Rigorous coherent multi-frequency global injectivity via extrapolation.
w<=c eta^(1/p); highest frequency p*w; common synchronized TT amplitude.
"""
from fractions import Fraction as F
from cone2886_coherent_extrapolation import norms
from cone2887_coherent_derivative import bounds
def check(p,c):
    W=p*c # conservative eta<=1/2, w<=c
    Te,Tk,Be,Bk,Je,Jk,Re,Rk=bounds(p,W)
    t=c**p/2 # bound w**p uniformly
    pe=t*Te;pk=t*Tk
    A=1-42*pe
    if A<=0:return False,None
    K=456*c**p*(293*Re+Rk)
    tests=(42/A<43,(289+42*pk)/A<293,
           F(3,125)-pe-(F(9,25)+pe)/16>F(3,2500),
           F(8,147)-c**p*Be>F(1,19),K<F(1,2))
    return all(tests),(K,pe,pk)
def select(p):
    # Search rational decimal grid (nonoptimal); take 95% of threshold
    lo,hi=0,10**8
    while hi-lo>1:
        m=(hi+lo)//2
        if check(p,F(m,10**9))[0]:lo=m
        else:hi=m
    c=F(lo*95//100,10**9)
    assert c>0 and check(p,c)[0]
    return c
if __name__=='__main__':
    for p in range(2,9):
        c=select(p);ok,(K,pe,pk)=check(p,c);S,Sj=norms(p)
        assert ok
        w=float(c)*(.5**(1/p))
        print('p',p,'c exact',c,'max contraction',float(K),'Pe',float(pe),'Pk',float(pk),
              'eta=.5 base',w,'highest',p*w,'base improvement vs G2884',w/2e-8,
              'dual noise B',float(11*S),'J*w',float(66*Sj),flush=True)
