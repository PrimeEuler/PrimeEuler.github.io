"""Time-reflected centered chord magnetic-only bound. Exact high-tail bins."""
from fractions import Fraction as F
from functools import lru_cache
import numpy as np
from cone2737_euclidean_shell import shell_euclidean,ru,mul,add,sumup
from cone2713_pair_tail import FAC,K,SCALE,coeffs,product,upp
from cone2708_anchor_bounds import tail_p
# A=8.3+1.56k, D=83+41k+3.13k^2 bound e^(2(s-s_c)) sym M, derivative.
# Vector sqrt(9/8)*(78+18 k); TT sqrt(3)/2 * k*(25.2+3.6 k).
assert F('1.061')**2>F(9,8) and F('.867')**2>F(3,4)
assert F(83)>=F('1.061')*78 and F(41)>=F('1.061')*18+F('.867')*F('25.2')
assert F('3.13')>=F('.867')*F('3.6')
def env(k,q,H):
    A=F('8.3')+F('1.56')*k;D=83+41*k+F('3.13')*k*k
    # normalized base beta mean |v|=3H/16 and v^2=H^2/20, |x|=sqrt(3)|v|.
    return min(A,D*3*H/16,A*F('1.733')*q*3*H/16,D*F('1.733')*q*H*H/20)
@lru_cache(None)
def one_tail(a,m,J,H):
    _,hi,_=coeffs(a,m)
    near=2*sum(F(hi[K+j],SCALE)*env(F('1.733')*j,F(j),H) for j in range(J+1,K+1))
    # For |j|>K, use fixed pointwise power coefficient C determined by tail_p at K.
    exponent=3-m
    C=F(tail_p(3,a,K,m))*exponent*K**exponent
    B=K
    while B<2**24:
        B1=(9*B+7)//8
        mass=C/exponent*(F(1,B**exponent)-F(1,B1**exponent))
        near+=mass*env(F('1.733')*B1,F(B1),H)
        B=B1
    # Ultimate tail env <= A(k), k<=1.733 j.
    near+=C*(F('8.3')*F(1,exponent*B**exponent)+F('1.56')*F('1.733')*F(1,(exponent-1)*B**(exponent-1)))
    return near
@lru_cache(None)
def half(H,J=128):
    V,_,_,_=shell_euclidean(J)
    j=np.arange(len(V),dtype=float);k=(j[:,None]+j[None,:])/2
    A=add(ru(F('8.3')),mul(ru(F('1.56')),k))
    D=add(add(83.,mul(41.,k)),mul(ru(F('3.13')),mul(k,k)))
    E=np.minimum.reduce([A,mul(D,ru(3*H/16)),mul(mul(A,k),ru(F('1.733')*3*H/16)),mul(mul(D,k),ru(F('1.733')*H*H/20))])
    inner=sumup(mul(mul(V[:,None],V[None,:]),E))
    M=sum(product(coeffs(*p)[2] for p in a)/10 for a in FAC)
    # If one input outside cube, greatest coordinate integer j>J,
    # k_out<=sqrt(3)j<1.733j and axial |q_i|<=j, assign f to that coordinate.
    one=sum(product(one_tail(*p,J,H) if i==j else coeffs(*p)[2] for j,p in enumerate(a))/10 for a in FAC for i in range(3))
    tail=2*M*one
    return add(inner,ru(tail)),inner,ru(tail)
if __name__=='__main__':
    for H in map(F,('0.00000001','0.0000001','0.000001','0.000003','0.00001','0.00003','0.0001')):
        b,c,d=half(H)
        print('H',float(H),'folded magnetic norm upper',b,'inner',c,'outer',d,flush=True)
