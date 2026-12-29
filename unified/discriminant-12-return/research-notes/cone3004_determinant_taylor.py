"""Root-centered validated Taylor model of exact shifted Gram determinant.
All interval coefficients and omitted-term L1 bounds use fixed 2^-160 integers.
The tail is bounded by tail*||u||_inf^(degree+1) on ||u||_inf<=1.
"""
from cone2988_stationary_krawczyk import I,S
from pathlib import Path
from itertools import combinations
from math import comb
from fractions import Fraction as F
from collections import defaultdict
import ast,re,sys,time
DEG=int(sys.argv[1]) if len(sys.argv)>1 else 8
assert DEG>=4
Z=(0,0,0,0)
def ceildiv(a,b):return -((-a)//b)
def absup(x):return max(abs(x.a),abs(x.b))
class P:
    __slots__=('p','tail','bins')
    def __init__(self,p=None,tail=0):
        self.p={e:v for e,v in (p or {}).items() if v.a or v.b}
        self.tail=tail;self.bins=[0]*(DEG+1)
        for e,v in self.p.items():
            d=sum(e);assert d<=DEG;self.bins[d]+=absup(v)
    @classmethod
    def const(cls,x):return cls({Z:I(x)})
    def __add__(self,y):
        if not isinstance(y,P):y=P.const(y)
        p=self.p.copy()
        for e,v in y.p.items():p[e]=p.get(e,I())+v
        return P(p,self.tail+y.tail)
    __radd__=__add__
    def __neg__(self):return P({e:-v for e,v in self.p.items()},self.tail)
    def __sub__(self,y):return self+-y
    def __mul__(self,y):
        if not isinstance(y,P):
            y=I(y);return P({e:v*y for e,v in self.p.items()},ceildiv(self.tail*absup(y),S))
        # exact integer sum of endpoint products, round once per coefficient
        acc={};buckets=[[] for _ in range(DEG+1)]
        for e,v in y.p.items():buckets[sum(e)].append((e,v))
        for e,v in self.p.items():
            for d in range(DEG-sum(e)+1):
                for f,w in buckets[d]:
                    g=tuple(a+b for a,b in zip(e,f))
                    aa=v.a*w.a;ab=v.a*w.b;ba=v.b*w.a;bb=v.b*w.b
                    lo=min(aa,ab,ba,bb);hi=max(aa,ab,ba,bb)
                    if g in acc:acc[g][0]+=lo;acc[g][1]+=hi
                    else:acc[g]=[lo,hi]
        p={e:I.raw(lo//S,ceildiv(hi,S)) for e,(lo,hi) in acc.items()}
        omitted=sum(a*b for i,a in enumerate(self.bins) for j,b in enumerate(y.bins) if i+j>DEG)
        omitted+=self.tail*(sum(y.bins)+y.tail)+y.tail*sum(self.bins)
        return P(p,ceildiv(omitted,S))
    __rmul__=__mul__
    def pow(self,n):
        out=P.const(1)
        for _ in range(n):out=out*self
        return out
def diag(e):return tuple(int(i==e) for i in range(4))
def getroot():
    s=Path('cone2988_stationary_krawczyk_results.txt').read_text()
    c=ast.literal_eval(re.search(r'center integer numerators / 2\^160 (\[.*\])',s)[1])
    r=int(re.search(r'root distance numerator / 2\^160 <= (\d+)',s)[1])
    return [I.raw(x-r,x+r) for x in c]
root=getroot();c=root[:3]+[I(1)];lam=root[3];R=I.rat(1,128)
# exact coefficientwise translation, one axis at a time; retaining all N terms until shift done.
N={}
for row in Path('cone2919_chart_coeffs.txt').read_text().splitlines()[1:]:
    a=list(map(int,row.split()));N[tuple(a[:4])]=[I(x) for x in a[36:68]]
for j in range(4):
    pows=[I(1)];rp=[I(1)]
    for _ in range(8):pows.append(pows[-1]*c[j]);rp.append(rp[-1]*R)
    fac=[[comb(n,k)*pows[n-k]*rp[k] for k in range(n+1)] for n in range(9)]
    out={}
    for e,v in N.items():
        for k in range(e[j]+1):
            f=list(e);f[j]=k;f=tuple(f);z=fac[e[j]][k]
            if f not in out:out[f]=[I() for _ in range(32)]
            for i,a in enumerate(v):
                if a.a or a.b:out[f][i]+=a*z
    N=out
pol=[]
for i in range(32):
    pol.append(P({e:v[i] for e,v in N.items() if sum(e)<=DEG},sum(absup(v[i]) for e,v in N.items() if sum(e)>DEG)))
print('translated matrix max coeff l1',float(F(max(sum(x.bins) for x in pol),S)),flush=True)
D=P.const(1)
for j in range(3):
    q=P({Z:c[j],diag(j):R});D+=q*q
scale=D.pow(8)*(lam*4096)
W=[I.rat(14648519,6953463036),I.rat(2357973,285047695)]*3+[I.rat(14648519,13906926072),I.rat(2357973,285047695)]
G=[[None]*4 for _ in range(4)]
for i in range(4):
    for j in range(i,4):
        v=sum((pol[k*4+i]*pol[k*4+j]*W[k] for k in range(8)),P())
        if i==j:v=v-scale
        G[i][j]=G[j][i]=v
print('Gram Taylor built',flush=True)
def minor(r,s,i,j):return G[r][i]*G[s][j]-G[r][j]*G[s][i]
v=P()
for i,j in combinations(range(4),2):
    k,l=[x for x in range(4) if x not in (i,j)]
    m=minor(0,1,i,j)*minor(2,3,k,l)
    v+=m if (1+i+j)%2==0 else -m
# At exact root, constant and the three tangent linear derivatives vanish exactly, by G2988.
for e in [Z]+[diag(i) for i in range(3)]:
    a=v.p.get(e,I());assert a.a<=0<=a.b
    print('exact zero coefficient enclosure',e,a.show(),flush=True);v.p.pop(e,None)
v=P(v.p,v.tail)
assert v.p[diag(3)].b<0
print('tail',float(F(v.tail,S)),'degree',DEG,'coefficient degree l1',*[float(F(x,S)) for x in v.bins],flush=True)
print('linear normal',v.p[diag(3)].show(),flush=True)
# Output exact fixed-point coefficients. Determinant sign unaffected by positive normalization.
path=Path(f'cone3004_determinant_taylor_d{DEG}_coeffs.txt')
with path.open('w') as f:
    print(DEG,len(v.p),v.tail,file=f)
    for e,a in sorted(v.p.items()):print(*e,a.a,a.b,file=f)
print('coeff table',path,flush=True)
