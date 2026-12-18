"""Analytic tail bound for the derivative of conserved reference physical W."""
from cone2717_refined_reference_tail import series,K,scale
from cone2713_pair_tail import F,product,upp
from cone2708_anchor_bounds import tail_p
from functools import lru_cache
@lru_cache(None)
def weighted(a,k):
    if k=='F':p=F(tail_p(6,a,K,1))
    elif k=='qF':p=F(tail_p(6,a,K,2))
    else:p=F(36,a*a)*(F(tail_p(4,a,K,1))+F(tail_p(5,a,K,1)))
    lo,hi,_=series(a,k)
    return F(sum(j*v for j,v in enumerate(hi)),2*scale)+p
def pt(ts,J):
    v=[series(a,k) for a,k in ts]
    full=[a[2] for a in v];lo=[F(sum(a[0][:J+1]),scale) for a in v]
    W=F(0)
    for k,(a,m) in enumerate(ts):
        w=weighted(a,m);wl=F(sum(j*v[k][0][j] for j in range(J+1)),2*scale)
        W+=product(w if i==k else full[i] for i in range(3))-product(wl if i==k else lo[i] for i in range(3))
    return product(full)-product(lo),W
def cap(J):
    A,Aw=pt([(1,'F'),(2,'D'),(1,'F')],J)
    B,Bw=pt([(1,'D'),(2,'F'),(1,'F')],J)
    C,Cw=pt([(1,'qF'),(2,'qF'),(1,'F')],J)
    AB=(A+B)/100;ABw=(Aw+Bw)/100;C/=400;Cw/=400
    # Wref_s <= 1.5 [(186+8k)(A+B)+(174+6k)C] (s<=.06)
    return F(3,2)*(186*AB+8*ABw+174*C+6*Cw)
if __name__=='__main__':
    for J in (32,47,64,96,128,256):
        print('J',J,'reference derivative tail cap',upp(cap(J)),flush=True)
