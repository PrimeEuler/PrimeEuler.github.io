"""Prepare outward-rounded binary64 component models with analytic tails."""
from cone3006_local_quadratic import read,mid,qmat,rat,Z
from cone2988_stationary_krawczyk import I,S
from pathlib import Path
from fractions import Fraction as F
import numpy as np, math,sys,re,ast
from itertools import product
def lower(x):
    f=float(F(x,S))
    if F(f)>F(x,S):f=math.nextafter(f,-math.inf)
    assert F(f)<=F(x,S);return f
def upper(x):
    f=float(F(x,S))
    if F(f)<F(x,S):f=math.nextafter(f,math.inf)
    assert F(f)>=F(x,S);return f
d,M,p=read();D=int(sys.argv[1]) if len(sys.argv)>1 else 6
assert 2<=D<=d
Q=qmat(p);H=[[2*Q[Z][i][j] for j in range(3)] for i in range(3)]
A=[[rat(float(x)) for x in r] for r in np.linalg.inv([[mid(x) for x in r] for r in H])]
der=[]
for j in range(4):
    out={}
    for e,c in p.items():
        if not e[j]:continue
        f=list(e);f[j]-=1;out[tuple(f)]=e[j]*c
    der.append(out)
polys=[{e:c*I.rat(1,2**30) for e,c in p.items()}]
tails=[M*I.rat(1,2**30)]
for row in A:
    keys=set().union(*(der[j] for j in range(3)))
    polys.append({e:sum((row[j]*der[j].get(e,I()) for j in range(3)),I()) for e in keys})
    tails.append(96*M*sum((I.raw(x.absup()) for x in row),I()))
polys.append({e:c*I.rat(1,2**26) for e,c in der[3].items()})
tails.append(96*M*I.rat(1,2**26))
for i,P in enumerate(polys):
    cutoff=D-(i>0)
    tails[i]+=sum((I.raw(c.absup()) for e,c in P.items() if sum(e)>cutoff),I())
    polys[i]={e:c for e,c in P.items() if sum(e)<=cutoff}
# verify dyadic superset of collar translated by any exact root in certified interval
s=Path('cone2988_stationary_krawczyk_results.txt').read_text()
c=ast.literal_eval(re.search(r'center integer numerators / 2\^160 (\[.*\])',s)[1]);r=int(re.search(r'root distance numerator / 2\^160 <= (\d+)',s)[1])
lims=[(F(-5,8),F(1,2)),(F(-15,16),F(1,8)),(F(-5,8),F(1,2)),(F(-1),F(0))]
for j in range(3):
    m=[17,-25,-183][j]
    a=128*(F(m-1,256)-F(c[j]+r,S));b=128*(F(m+1,256)-F(c[j]-r,S))
    assert lims[j][0]<=a<=b<=lims[j][1]
    print('u collar axis',j,'actual enclosure',float(a),float(b),'superset',lims[j])
es=sorted(e for e in product(range(D+1),repeat=4) if sum(e)<=D)
name=f'cone3007_stationary_polys_d{D}.txt'
with open(name,'w') as f:
    print(D,len(es),file=f)
    print(*(upper(x.b).hex() for x in tails),file=f)
    for e in es:
        print(*e,*[z for P in polys for z in (lower(P.get(e,I()).a).hex(),upper(P.get(e,I()).b).hex())],file=f)
print('tails', [upper(x.b) for x in tails], 'output',name)
