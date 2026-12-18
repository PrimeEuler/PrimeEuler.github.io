"""Exact rational segment-by-segment integration of all-band majorants.
Use alternating log upper bound instead of t-1; no numerical quadrature.
"""
from cone2714_shell_remainder import shell,F,upp
from functools import lru_cache
def sup_log(t):
    x=t-1
    assert 0<=x<=F(3,50)
    return x-x*x/2+x**3/3-x**4/4+x**5/5
@lru_cache(None)
def moments(n):
    # Exact normalized integrals of x^k (1-x)^l over equal subintervals.
    from math import comb
    def m(a,b,k,l):return sum((-1)**j*comb(l,j)*(b**(k+j+1)-a**(k+j+1))/F(k+j+1) for j in range(l+1))
    return [[m(F(i,n),F(i+1,n),k,l) for k,l in [(0,0),(2,0),(0,2),(2,2),(4,0),(0,1),(4,1),(4,2)]] for i in range(n)]
def cap(t,J=128,tlo=None,n=8):
    if tlo is None:tlo=t
    s=sup_log(t)
    pairs,den,miss=shell(J);BS=4*s*miss;BR=12*s*miss
    # pre-scale moments to physical units.
    M=[[a*s,b*s**3,c*s**3,d*s**5,e*s**5,f*s*s,g*s**6,h*s**7] for a,b,c,d,e,f,g,h in moments(n)]
    for b,p in enumerate(pairs):
        if not p:continue
        k2=F(b*b,4);o2=3*k2;g2=2+F(3,2)*k2;w2=1+k2
        # Integrate bounding polynomial products over each segment and choose
        # the best valid upper integral on each segment separately.
        S=R=F(0)
        for a,b0,c,d,e,f,g,h in M:
            S+=min(4*a,o2*b0,g2*c,o2*g2*d/4)
            R+=min(12*a,o2**2*e/8,4*(a+f+w2*c),o2**2*(e+g+w2*h)/24)
        BS+=F(p,den)*S;BR+=F(p,den)*R
    return F(3,2)/tlo**2*(6*BS+F(49,20)*BR)
if __name__=='__main__':
    for t in map(F,('1.02','1.04','1.06')):
        for n in (1,8,32):
            print('t',float(t),'n',n,'piecewise remainder cap',upp(cap(t,128,n=n)),flush=True)
