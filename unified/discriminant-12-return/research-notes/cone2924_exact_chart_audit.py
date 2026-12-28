"""Independent exact rational checks on chart coefficient table and dyadic split identity."""
import sympy as s
from cone2916_compact_secant import build_symbolic
from fractions import Fraction as F
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
args,C=build_symbolic()
lines=Path('cone2919_chart_coeffs.txt').read_text().splitlines()
n,k=map(int,lines[0].split());assert (n,k)==(825,32)
tables=[{},{}]
for ln in lines[1:]:
 vals=list(map(int,ln.split()));e=tuple(vals[:4]);assert len(vals)==68
 for j in [0,1]:tables[j][e]=tuple(vals[4+32*j:4+32*(j+1)])
def ev(T,p):
 out=[F(0)]*32
 for e,v in T.items():
  x=F(1)
  for a,b in zip(p,e):x*=a**b
  for j,y in enumerate(v):out[j]+=x*y
 return out
def split(T,j,sg):
 from math import comb
 out=defaultdict(lambda:[F(0)]*32)
 for e,row in T.items():
  for k in range(e[j]+1):
    f=list(e);f[j]=k;w=F(comb(e[j],k)*sg**(e[j]-k),2**e[j])
    for i,v in enumerate(row):out[tuple(f)][i]+=w*v
 return out
for j,ch in enumerate([0,2]):
 for p in [(F(1,3),F(-2,5),F(3,7),F(2,9)),(F(-1),F(1,2),F(1),F(1)),(F(0),F(0),F(0),F(-1))]:
    q=[s.Rational(v.numerator,v.denominator) for v in p[:3]];q.insert(ch,s.Integer(1))
    w,x,y,z=q;D=sum(v*v for v in q)
    R=s.Matrix([[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]])/D
    assert R.T*R==s.eye(3) and R.det()==1
    exact=C.subs(dict(zip(args,[*list(R.T),s.Rational((1+p[3])/2)])),simultaneous=True)*64*D**4
    assert all(s.Rational(v.numerator,v.denominator)==w for v,w in zip(ev(tables[j],p),exact))
 # Independent exact rational shift check, all four variables with signs.
 Y=tables[j];p=[F(-2,7),F(3,11),F(1,3),F(-1,5)];before=p.copy()
 for dim,sg in [(0,-1),(2,1),(3,-1),(1,1)]:Y=split(Y,dim,sg);before[dim]=(before[dim]+sg)/2
 assert ev(Y,p)==ev(tables[j],before)
 print('chart',ch,'three exact rational evaluations and four successive dyadic split checks pass')
print('chart coefficient SHA256',sha256(Path('cone2919_chart_coeffs.txt').read_bytes()).hexdigest())
