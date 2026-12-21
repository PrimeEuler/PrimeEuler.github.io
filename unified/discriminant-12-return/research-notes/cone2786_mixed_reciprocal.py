"""Directed mixed time-difference envelope for conformally normalized reciprocal optics.
Finite euclidean shell pairs and separable analytic high-coordinate tails.
"""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from cone2737_euclidean_shell import shell_euclidean,ru,up,mul,add,sumup
from cone2713_pair_tail import FAC,K,SCALE,coeffs,product,upp
from cone2708_anchor_bounds import tail_p
# |Mtilde_q|<=A c_q, |Mtilde_q,s|<=D c_q for Mtilde=e^(2(s-s0))*M.
# These are unscaled Sigma bounds of G2776, sqrt3<=2, t0>=1.
def env(k,H):
    A=42+F(9,5)*k;D=396+116*k+4*k*k
    # half difference M(+u)-M(-u) includes odd spatial phase <=min(1,2ku).
    # Beta(2,2) average of min(A,uD)*min(1,2ku).
    return min(A,D*H/2,A*k*H,D*2*k*F(3,10)*H*H)
@lru_cache(None)
def one_tail(a,m,J,H):
    _,hi,_=coeffs(a,m)
    near=2*sum(F(hi[K+j],SCALE)*env(2*j,H) for j in range(J+1,K+1))
    # dyadic bands j=B+1,...,2B: use complete tail at B and monotone f(4B).
    B=K
    while B<2**24:
        near+=F(tail_p(3,a,B,m))*env(4*B,H)
        B*=2
    # beyond last band: env(2j,H)<=42+3.6j =42 +7.2|q_i|.
    near+=42*F(tail_p(3,a,B,m))+F(36,5)*F(tail_p(3,a,B,m+1))
    return near
@lru_cache(None)
def mixed(H,J=128):
    V,_,_,_=shell_euclidean(J)
    j=np.arange(len(V),dtype=float);k=(j[:,None]+j[None,:])/2
    A=add(42.,mul(ru(F(9,5)),k));D=add(add(396.,mul(116.,k)),mul(4.,mul(k,k)))
    h=ru(H)
    E=np.minimum.reduce([A,mul(D,ru(H/2)),mul(mul(A,k),h),mul(mul(mul(D,k),ru(F(3,5))),mul(h,h))])
    inner=sumup(mul(mul(V[:,None],V[None,:]),E))
    # Pair outside cube: max of six coordinate integers j>J; k_out<=sqrt(3)*j<2j.
    # Assign env to the maximizing coordinate, then overcount using all six.
    M=sum(product(coeffs(*p)[2] for p in a)/10 for a in FAC)
    one=sum(product(one_tail(*p,J,H) if i==j else coeffs(*p)[2] for j,p in enumerate(a))/10 for a in FAC for i in range(3))
    tail=2*M*one
    # actual screen mixed error <=2*||half difference M||.
    return add(mul(2.,inner),ru(2*tail)),inner,ru(tail)
if __name__=='__main__':
    for H in map(F,('0.000001','0.000003','0.00001','0.00003','0.00005','0.0001','0.0002','0.0005','0.001')):
        a,b,c=mixed(H)
        print('H',float(H),'mixed screen upper',a,'inner half',b,'outer half',c,flush=True)
