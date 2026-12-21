"""Exact rational weighted field l1 and spatial/time modulus of screened Weyl.
Only previously frozen coefficient majorants; no dynamic evolution.
"""
from cone2713_pair_tail import coeffs,K,SCALE,F,FAC,product,upp
from cone2708_anchor_bounds import tail_p
from math import isqrt
from functools import lru_cache
@lru_cache(None)
def moments(a,m):
    _,hi,M=coeffs(a,m)
    W=F(sum(abs(j)*v for j,v in zip(range(-K,K+1),hi)),2*SCALE)+F(tail_p(3,a,K,m+1))
    assert isqrt(K)**2==K
    # q^1.5 <= |j| ceil(sqrt(|j|))/2. At |j|>K use q^1.5 <= |j|^1.5/2.
    C=F(tail_p(3,a,K,m))*(3-m)*K**(3-m)/2
    tail=C/(F(3,2)-m)/F(isqrt(K)**(3-2*m))
    H=F(sum(abs(j)*(isqrt(abs(j))+(isqrt(abs(j))**2<abs(j)))*v for j,v in zip(range(-K,K+1),hi)),2*SCALE)+tail
    return M,W,H
@lru_cache(None)
def caps():
    M=Q=H=F(0)
    for a in FAC:
        z=[moments(*i) for i in a]
        M+=product(v[0] for v in z)/10
        for i in range(3):
            Q+=product(v[1] if i==j else v[0] for j,v in enumerate(z))/10
            # (sum |q_i|)^1.5 <= sqrt(3)*sum |q_i|^1.5 < 2 sum
            H+=2*product(v[2] if i==j else v[0] for j,v in enumerate(z))/10
    pair0=M*M
    pair1=2*M*Q
    pair15=3*M*H # 2 sqrt(2)<3
    # R physical per unit pair mass: 1.5*(1.5+21 s) <= 5.4
    # physical derivative: 1.5*((25.5+93s)+(1.5+15s)k)
    R0=F(27,5)*pair0
    R1=F(27,5)*pair1
    R15=F(27,5)*pair15
    Rs=F(3,2)*(F(174,5)*pair0+3*pair1)
    print('M, first, 3/2 moment',*[upp(v) for v in (M,Q,H)],flush=True)
    print('pair moments',*[upp(v) for v in (pair0,pair1,pair15)],flush=True)
    print('R0,R spatial Lipschitz,R center 3/2,R log-time Lipschitz',*[upp(v) for v in (R0,R1,R15,Rs)],flush=True)
    return R0,R1,R15,Rs
if __name__=='__main__':caps()
