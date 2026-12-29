"""Exact dyadic complement of the audited G2970 outer collar.
The partition is deliberately independent of numerical basin search.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
c=tuple(F(x,256) for x in [17,-25,-183,255]);w=(F(1,256),)*4
collar=(2,c,w,32)
def child(B,j,s):
    chart,c,w,d=B;c=list(c);w=list(w);w[j]/=2;c[j]+=s*w[j]
    return chart,tuple(c),tuple(w),d+1
def inside(A,B):
    return A[0]==B[0] and all(abs(x-y)+u<=v for x,y,u,v in zip(A[1],B[1],A[2],B[2]))
def disjoint(A,B):
    return A[0]!=B[0] or any(abs(x-y)>=u+v for x,y,u,v in zip(A[1],B[1],A[2],B[2]))
def walk(B):
    if B==collar:return
    if B[3]>=6 and disjoint(B,collar):
        out.append(B);return
    if B[3]>=6:assert inside(collar,B)
    j=B[3]%4
    for s in (-1,1):walk(child(B,j,s))
out=[]
for chart in (0,2):walk((chart,(F(0),)*4,(F(1),)*4,0))
for i,B in enumerate(out):
    assert disjoint(B,collar)
    assert all(disjoint(B,A) for A in out[:i])
assert sum(F(1,2**(B[3]+1)) for B in out)+F(1,2**33)==1
print('exact collar chart 2 center',*c,'halfwidth',w[0],'relative volume',F(1,2**33),file=sys.stderr)
print('complement partition boxes',len(out),'relative volume',1-F(1,2**33),file=sys.stderr)
for i,(chart,c,w,d) in enumerate(out):
    print('unresolved task',i,'chart',chart,'tested 0 frontier 1')
    print('box',d,*(float(x).hex() for x in c+w))
