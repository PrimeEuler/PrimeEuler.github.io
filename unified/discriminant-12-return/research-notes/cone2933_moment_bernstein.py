"""Exact stereographic sphere bound for four-plane projected moment."""
import sympy as S
import numpy as np
from cone2932_direct_moment import *
from cone2858_bernstein_gain import u,v,d,cover
from math import ceil,sqrt
def polynumer(p,south):
    # two chart disks: k=(2u,2v,1-u²-v²)/d, south is (x,-y,-z).
    # cover() certifies only within u²+v²<=1.
    n=p.total_degree();kn=(2*u,(-1 if south else 1)*2*v,(-1 if south else 1)*(1-u*u-v*v))
    num=sum(b*S.prod(h**a for h,a in zip(kn,m))*d**(n-sum(m)) for m,b in p.terms())
    return S.Poly(num,u,v),S.Poly(d**n,u,v)
def prove(p,M):
    for south in (False,True):
        a,b=polynumer(p,south);poly=(M*M*b-a).clear_denoms()[1]
        print('bound',M,'south',south,'certificate',cover([poly]),flush=True)
if __name__=='__main__':
    rows=main()
    vals=[contract(r) for r in rows]
    ders=[reduce(sum(contract(angular(r,j)).as_expr() for j in range(3))) for r in rows]
    # base row pair and rolled pair; use factor 2 worst for rolled row only.
    ps=[vals[0]+vals[1],ders[0]+ders[1],2*vals[0]+vals[1],2*ders[0]+ders[1]]
    rng=np.random.default_rng(2933);k=rng.normal(size=(100000,3));k/=np.linalg.norm(k,axis=1)[:,None]
    for p in ps:
        f=S.lambdify(ks,p.as_expr(),'numpy',cse=True);mx=float(np.max(f(*k.T)))
        M=ceil(sqrt(mx)*1.10)+1 # numerical proposal ONLY; exact certificate below.
        print('sample lower estimate',sqrt(mx),'proposed strict upper',M,flush=True);prove(p,M)
