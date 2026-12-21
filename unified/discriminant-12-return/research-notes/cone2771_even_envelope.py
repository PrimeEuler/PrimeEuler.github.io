"""Sharper center-displacement modulus using even separable positive envelope.
All arithmetic rational beyond inherited directed fixedpoint intervals.
"""
from cone2770_screen_modulus import moments
from cone2713_pair_tail import coeffs,K,SCALE,F,FAC,product,upp
from cone2708_anchor_bounds import tail_p
from functools import lru_cache
@lru_cache(None)
def axis_delta(a,m,r):
    _,hi,_=coeffs(a,m)
    # even weight; x<=r; 1-cos(q x) <= min(2, (q r)^2/2).
    near=sum(F(v,SCALE)*min(F(2),F(j*j,8)*r*r) for j,v in zip(range(-K,K+1),hi))
    far=min(2*F(tail_p(3,a,K,m)),r*F(tail_p(3,a,K,m+1)))
    return near+far
def cap(r):
    M=D=F(0)
    for a in FAC:
        ms=[moments(*v)[0] for v in a]
        M+=product(ms)/10
        for i in range(3):
            D+=product(axis_delta(*a[j],r) if j==i else ms[j] for j in range(3))/10
    # exact even pair factor: M_actual^2-(sum a_j cos(q dot x))^2 <= 2 M_actual D_actual.
    return F(27,5)*2*M*D
if __name__=='__main__':
    for r in map(F,('0.0001','0.0002','0.0004','0.001','0.002','0.003','0.005','0.01','0.02','0.05')):
        print('r',float(r),'screened W displacement cap',upp(cap(r)),flush=True)
