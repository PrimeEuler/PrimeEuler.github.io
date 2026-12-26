"""Positive-frequency coherent Richardson synthesis, exact weights and noise norms.
Requires a common complex TT tensor at all frequencies (or known scaling removed).
"""
from fractions import Fraction as F
from math import comb,isqrt
def weights(p):
    return [(-1)**(j-1)*comb(p,j) for j in range(1,p+1)]
def ceil_sqrt(q,den=1000):
    q=F(q);z=isqrt(q.numerator*den*den//q.denominator)
    return F(z+(F(z*z,den*den)<q),den)
def norms(p):
    v=weights(p)
    return ceil_sqrt(sum(t*t for t in v)),ceil_sqrt(sum(F(t*t,j*j) for j,t in enumerate(v,1)))
if __name__=='__main__':
    for p in range(1,9):
        v=weights(p)
        assert [sum(t*j**n for j,t in enumerate(v,1)) for n in range(p+1)]==[1]+[0]*(p-1)+[(-1)**(p-1)*__import__('math').factorial(p)]
        S,Sj=norms(p)
        print('p',p,'weights',v,'ceil S,Sj',S,Sj,'B dual',11*S,'J dual*w',66*Sj)
