"""Exact rational comparison of projected vs unprojected weak-readout bound."""
from fractions import Fraction as F
from itertools import permutations
from math import sqrt
from pathlib import Path
def det(M):
 n=len(M);out=F(0)
 for p in permutations(range(n)):
  z=F((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
  for i in range(n):z*=M[i][p[i]]
  out+=z
 return out
q=[F(1127383,16777216),F(-791479,8388608),F(-11979235,16777216),F(1)]
rows=[list(map(int,s.split())) for s in Path('cone2919_chart_coeffs.txt').read_text().splitlines()[1:]]
P=[F(0)]*32
for row in rows:
 a=F(1)
 for x,n in zip(q,row[:4]):a*=x**n
 for j,c in enumerate(row[36:68]):
  if c:P[j]+=a*c
D=1+sum(x*x for x in q[:3])
w=[3007,5960,3007,5960,3007,5960,2126,5960]
C=[[P[i*4+j]*F(w[i],65536)/(64*D**4) for j in range(4)] for i in range(8)]
K=[C[i] for i in [2,3,5]];L=[C[i] for i in [0,1,6,7]]
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
nu=[(-1)**j*det([[r[k] for k in range(4) if k!=j] for r in K]) for j in range(4)]
assert all(dot(nu,r)==0 for r in K)
n2=dot(nu,nu);v=[dot(r,nu) for r in L];v2=dot(v,v)
assert n2>0 and v2>0
tr=sum(dot(r,r) for r in K);a2=4*n2/tr**2
R=[sum(v[i]*L[i][j] for i in range(4)) for j in range(4)]
h2=dot(R,nu)**2/(n2*v2)
b2=dot(R,R)/v2;B2=sum(dot(r,r) for r in L)
proj=a2*h2/(a2+h2+b2);raw=a2*h2/(a2+h2+B2)
assert F('0.0000913')**2<proj<F('0.0000916')**2
assert raw<F('0.00007')**2
print('Exact rational lower-bound formula value intervals: projected > 9.13e-5, unprojected formula < 7e-5')
print('approx a,h,b,unprojected Frobenius',*[sqrt(float(x)) for x in [a2,h2,b2,B2]])
print('approx projected and unprojected bound',sqrt(float(proj)),sqrt(float(raw)))
