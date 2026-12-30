"""Exact frequency-ordered projected moment coefficients and signed-ray basis.
Combine rational cancellations before interval square-root normalization."""
from fractions import Fraction as F
from math import factorial,isqrt,comb
from collections import defaultdict
from pathlib import Path
from decimal import Decimal,getcontext
from cone2988_stationary_krawczyk import I,S
import sys
getcontext().prec=200
def iv(f):f=F(f);return I.rat(f.numerator,f.denominator)
def dec(a):return str(Decimal(a)/Decimal(S))
def fmt(x):return dec(x.a)+' '+dec(x.b)
nodes=list(range(2,8));G={};norm={};P={}
for p in (0,1):
    W=[F(2*n**p,2+(11-n)**2+(n+1)**2) for n in nodes]
    def dot(a,b):return sum(w*x*y for w,x,y in zip(W,a,b))
    v=[];zz=[]
    for k in range(6):
        a=[F(n**k) for n in nodes]
        for b,z in zip(v,zz):
            f=dot(a,b)/z;a=[x-f*y for x,y in zip(a,b)]
        z=dot(a,a);assert z>0 and all(dot(a,b)==0 for b in v)
        v.append(a);zz.append(z)
        if k<2:continue
        f=z*3;u=isqrt((f.numerator*S*S)//f.denominator);den=I.raw(u,u+1)
        idx=2*(k-2)+p;norm[idx]=den
        P[idx]=[iv(w*x)/den for w,x in zip(W,a)]
        for d in range(p,18,2):
            G[idx,d]=dot(a,[F(n**((d-p)//2)) for n in nodes])
C=defaultdict(F)
for ln in Path('cone3011_retarded_moments_n6.txt').read_text().splitlines():
    j,d,x,y,z,*e,a,b=map(int,ln.split());assert sum(e)==1;jj=e.index(1)
    for row in range(d%2,8,2):
        val=F(a,b*factorial(j))*((-1)**((j+1)//2))*G.get((row,d),0)
        if not val:continue
        # Reduce k_z^2 exactly on sphere, before normalization.
        n=z//2
        for i in range(n+1):
            for k in range(n-i+1):
                m=comb(n,i)*comb(n-i,k)*(-1)**(i+k)
                C[(j,x+2*i,y+2*k,z%2,jj,row)]+=m*val
C={k:iv(v)/norm[k[-1]] for k,v in C.items() if v}
with open('cone3034_ordered_projected_moments.txt','w') as f:
    for row in range(8):
        for p in P[row]:print(fmt(p),file=f)
    print(len(C),file=f)
    for key,v in sorted(C.items()):
        print(*key,fmt(v),file=f)
print('nonzero ordered moment coefficients',len(C),'per order',{j:sum(k[0]==j for k in C) for j in range(7)})
# Cross-check summation of frequency-ordered coefficients against G3027 table.
c=F('0.00688403902631572');h=F(1,10**10);w=I.raw(iv(c-h).a,iv(c+h).b);pw=[I(1)]
for j in range(6):pw.append(pw[-1]*w)
D=defaultdict(I)
for (j,x,y,z,e,row),v in C.items():D[x,y,z,e,row,j%2]+=v*pw[j]
mx=0
for ln in Path('cone3027_projected_moments6.txt').read_text().splitlines():
    x,y,z,e,row,i,a,b=map(int,ln.split());v=D.pop((x,y,z,e,row,i),I())
    # Old table is independently rounded; check enclosure overlap.
    lo,hi=a*(S>>60),b*(S>>60)
    assert v.a<=hi and lo<=v.b
    mx=max(mx,abs(float(v.mid())-(a+b)/(2*2**60)))
assert all(v.a<=0<=v.b for v in D.values())
print('ordered coefficient slab replay max midpoint discrepancy',mx)
