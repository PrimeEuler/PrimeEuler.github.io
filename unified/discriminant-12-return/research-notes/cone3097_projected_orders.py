"""Exact orthogonal signed-ray moment compression and uniform order-six truncation."""
from fractions import Fraction as F
from math import factorial,isqrt
from collections import defaultdict
from pathlib import Path
from decimal import Decimal,getcontext
from cone2988_stationary_krawczyk import I,S
getcontext().prec=200
def iv(f):f=F(f);return I.rat(f.numerator,f.denominator)
def dec(a):return str(Decimal(a)/Decimal(S))
nodes=list(range(2,8))
# frequency slab exact rational endpoints
center=F('0.00688403902631572');band=F(1,10**10)
om=I.raw(iv(center-band).a,iv(center+band).b)
ip=[I(1)]
for j in range(6):ip.append(ip[-1]*om)
N=6;U=6
rE=F(48*U**(N+1),factorial(N+1))+F(72*U**N,factorial(N))
rk=F(60*U**(N+1),factorial(N+1))+F((48*6+144)*U**N,factorial(N))+F(72*6*U**(N-1),factorial(N-1))
err=24*(rE+rk)*(center+band)**(N+1)
assert err<F(12,10**10)
print('slab',center-band,center+band,'exact remainder coefficient',24*(rE+rk),'bound',float(err),'< 1.2e-9',flush=True)
# Per parity, monic orthogonal polynomials in n, including nuisance degrees 0,1.
G={};w=[]
for p in (0,1):
    W=[F(2*n**p,2+(11-n)**2+(n+1)**2) for n in nodes]
    def dot(a,b):return sum(w*x*y for w,x,y in zip(W,a,b))
    v=[];norm=[]
    for k in range(6):
        a=[F(n**k) for n in nodes]
        for b,z in zip(v,norm):
            f=dot(a,b)/z;a=[x-f*y for x,y in zip(a,b)]
        z=dot(a,a);assert z>0 and all(dot(a,b)==0 for b in v)
        v.append(a);norm.append(z)
        if k<2:continue
        # sqrt(norm*3) exact interval. Row index paired by residual degree.
        f=z*3;u=isqrt((f.numerator*S*S)//f.denominator);den=I.raw(u,u+1)
        idx=2*(k-2)+p
        for d in range(p,18,2):
            a=dot(v[-1],[F(n**((d-p)//2)) for n in nodes])
            G[idx,d]=iv(a)/den
        print('basis row',idx,'degree',2*k+p,'norm^2',float(z),flush=True)
# coeffs after exact ray projection; group per monomial and tensor component.
C=defaultdict(lambda:I())
counts=defaultdict(int)
for ln in Path('cone3011_retarded_moments_n6.txt').read_text().splitlines():
    j,d,x,y,z,*e,a,b=map(int,ln.split());assert sum(e)==1;jj=e.index(1)
    fac=ip[j]*iv(F(a,b*factorial(j)))*((-1)**((j+1)//2))
    for row in range(d%2,8,2):
        if (row,d) not in G:continue
        g=G[row,d]
        if not g.absup():continue
        key=(x,y,z,jj,row,j%2,j)
        C[key]=C[key]+fac*g
    counts[j]+=1
# coefficients for terms in z^2 eliminated using k.k=1 after projection, exact enclosure
from math import comb
R=defaultdict(lambda:I())
for (x,y,z,e,row,im,j),c in C.items():
    # (1-x^2-y^2)^floor(z/2) z^(z%2)
    n=z//2
    for i in range(n+1):
        for k in range(n-i+1):
            m=comb(n,i)*comb(n-i,k)*(-1)**(i+k)
            key=(x+2*i,y+2*k,z%2,e,row,im,j)
            R[key]=R[key]+c*m
# Very tiny coefficient intervals centered exactly zero can be retained (not discarded).
# group monomial then component
with open('cone3097_projected_orders.txt','w') as f:
    for key,v in sorted(R.items()):
        if v.absup()==0:continue
        print(*key,v.a//(S>>60),-((-v.b)//(S>>60)),file=f)
print('moments',dict(counts),'coefficient rows',sum(v.absup()!=0 for v in R.values()),'max absolute',max(float(F(v.absup(),S)) for v in R.values()),flush=True)
