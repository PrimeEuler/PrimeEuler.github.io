"""Exact interval local positivity of root-centered determinant; doubles only propose frame."""
from cone2988_stationary_krawczyk import I,S,matmul
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
import numpy as np
import sys, math,re,ast
Z=(0,0,0,0)
def rat(f): f=F(f);return I.rat(f.numerator,f.denominator)
def read():
    rows=Path('cone3004_determinant_taylor_d12_coeffs.txt').read_text().splitlines()
    d,n,M=map(int,rows[0].split());p={}
    for row in rows[1:]:
        *e,a,b=map(int,row.split());p[tuple(e)]=I.raw(a,b)
    assert len(p)==n
    return d,I.raw(M),p
def mat():return [[I() for _ in range(4)] for _ in range(4)]
def qmat(p):
    Q=defaultdict(mat)
    for e,c in p.items():
        d=sum(e)
        if d<2:continue
        for i in range(4):
            for j in range(4):
                k=e[i]*(e[j]-(i==j))
                if not k:continue
                f=list(e);f[i]-=1;f[j]-=1
                Q[tuple(f)][i][j]+=c*I.rat(k,d*(d-1))
    return Q
def mid(a):return float(F(a.a+a.b,2*S))
def transpose(A):return list(map(list,zip(*A)))
def main():
    d,M,p=read();Q=qmat(p);K=30000000;Q[Z][3][3]+=K
    vals,V=np.linalg.eigh(np.array([[mid(x) for x in row] for row in Q[Z]]))
    assert min(vals)>0
    T=[[rat(float(x)) for x in row] for row in V/np.sqrt(vals)]
    r=F(1,256);ri=rat(r);bounds=[I() for _ in range(4)]
    for e,A in Q.items():
        B=matmul(matmul(transpose(T),A),T)
        for i in range(4):
            for j in range(4):
                z=B[i][j]-(int(i==j) if e==Z else 0)
                bounds[i]+=I.raw(z.absup())*rat(r**sum(e))
    # Tail |R| <= M r^(d-1) ||u||^2. Bound transformed identity in row norm.
    H=matmul(transpose(T),T)
    for i in range(4):
        bounds[i]+=M*rat(r**(d-1))*sum((I.raw(x.absup()) for x in H[i]),I())
    a=-p[(0,0,0,1)];normal=a-K*ri
    assert max(x.b for x in bounds)<S and normal.a>0
    print('Q0 shifted eigenvalue proposals',vals)
    print('exact row upper numerators / 2^160',[x.b for x in bounds])
    print('row upper values',[x.show()[1] for x in bounds])
    print('normal coefficient lower numerator / 2^160',normal.a,'approx',normal.show()[0])
    print('PASS p(u)>0 for 0<||u||_inf<=1/256, u_t<=0')
if __name__=='__main__':main()
