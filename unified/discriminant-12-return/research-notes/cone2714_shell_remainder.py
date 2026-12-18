"""All-band initial-source anchor remainder, via exact mass shells.
No numerical evolution or dynamic FFT. Uses cone2713_pair_tail fixedpoint intervals.
"""
from cone2713_pair_tail import *
from math import isqrt
from functools import lru_cache
@lru_cache(None)
def shell(J=64):
    # positive octant weights; integer upper and lower product majorant masses.
    f={}
    for a,m in [(1,0),(1,1),(2,0),(2,1)]:
        lo,hi,_=coeffs(a,m)
        f[a,m]=([lo[K+j]*(1+(j>0)) for j in range(J+1)],
                [hi[K+j]*(1+(j>0)) for j in range(J+1)])
    H=[0]*(3*J+1); low=0
    for a in FAC:
        x,y,z=[f[i] for i in a]
        low+=sum(x[0])*sum(y[0])*sum(z[0])
        for i in range(J+1):
            for j in range(J+1):
                h=x[1][i]*y[1][j];n=i*i+j*j
                for k in range(J+1):
                    b=isqrt(n+k*k);b+=b*b<n+k*k
                    H[b]+=h*z[1][k]
    den=10*SCALE**3
    M=sum(product(coeffs(*i)[2] for i in a)/10 for a in FAC)
    missing=M*M-F(low,den)**2
    pairs=[0]*(len(H)*2-1)
    for i,h in enumerate(H):
        if h:
            for j,k in enumerate(H):
                if k:pairs[i+j]+=h*k
    return pairs,den**2,missing
def cap(t,J=64):
    # s<=t-1; S correction <= min(2, Omega² u²/2).
    # r correction <= min(4, Omega⁴ u⁴/24), from stress conservation.
    s=t-1;pairs,den,miss=shell(J)
    S=2*s*miss;R=4*s*miss
    for b,p in enumerate(pairs):
        o2=F(3*b*b,4)
        S+=F(p,den)*min(2*s,o2*s**3/6)
        R+=F(p,den)*min(4*s,o2*o2*s**5/120)
    # use rational strict upper constants 14.49 and 7.73
    return F(3,2)/t**2*(F(1449,100)*S+F(773,100)*R)
if __name__=='__main__':
    for J in (32,64,128):
        for t in map(F,('1.02','1.04','1.06')):
            print('J',J,'t',float(t),'all-band dynamic anchor remainder cap',upp(cap(t,J)),flush=True)
