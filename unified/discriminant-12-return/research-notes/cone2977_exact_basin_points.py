"""Exact eigenvalue brackets and normal derivative at dyadic basin proposals.
Numerical search selects points/intervals only. All sign tests use rational arithmetic."""
from pathlib import Path
from fractions import Fraction as F
import sympy as S
from itertools import permutations
import numpy as np
from math import sqrt
rows=[list(map(int,s.split())) for s in Path('cone2919_chart_coeffs.txt').read_text().splitlines()[1:]]
W=S.diag(*([S.Rational(14648519,6953463036),S.Rational(2357973,285047695)]*3+[S.Rational(14648519,13906926072),S.Rational(2357973,285047695)]))
def evaluate(q,chart):
    D=1+sum(x*x for x in q[:3]);P=[F(0)]*32;Pt=[F(0)]*32
    pows=[[x**k for k in range(9)] for x in q]
    for row in rows:
        e=row[:4];p=pows[0][e[0]]*pows[1][e[1]]*pows[2][e[2]]
        m=p*pows[3][e[3]]
        mt=p*e[3]*pows[3][max(0,e[3]-1)]
        for i,n in enumerate(row[4+16*chart:36+16*chart]):
            if n:P[i]+=n*m;Pt[i]+=n*mt
    C=S.Matrix(8,4,[S.Rational(x/(64*D**4)) for x in P]);Ct=S.Matrix(8,4,[S.Rational(x/(64*D**4)) for x in Pt])
    return C.T*W*C,Ct.T*W*C+C.T*W*Ct
def inertia(G,z):
    # leading pivots: exact LDL without pivoting, none zero at test endpoints
    A=G-z*S.eye(4);p=[]
    for i in range(4):
        h=A[i,i];assert h!=0;p.append(h)
        for j in range(i+1,4):
            for k in range(i+1,4):
                A[j,k]-=A[j,i]*A[i,k]/h
    return sum(bool(x<0) for x in p)
def horner_interval(p,zlo,zhi):
    lo=hi=S.Rational(0)
    for a in p.all_coeffs():
        t=[lo*zlo,lo*zhi,hi*zlo,hi*zhi]
        lo=min(t)+a;hi=max(t)+a
    return lo,hi
def detpoly(A,z):
    out=S.Poly(0,z)
    for p in permutations(range(4)):
        h=S.Poly((-1)**sum(p[i]>p[j] for i in range(4) for j in range(i+1,4)),z)
        for i in range(4):h*=S.Poly(A[i,p[i]],z)
        out+=h
    return out
def main():
    data=[(2,[.06719726,-.09435163,-.71401805,1.],91607,91609),
          (2,[-.07560102328,-.08798337952,1.,1.],262501,262505),
          (2,[-.03999000231,-.1191073648,.9216110542,.9132031587],357036,357041),
          (0,[.4709780549,-.9395197155,-.3466142063,.1776112609],2930505,2930511)]
    z=S.symbols('z')
    for k,(chart,point,lo,hi) in enumerate(data):
        q=[F(round(x*2**24),2**24) for x in point]
        if k==0:q=[F(1127383,16777216),F(-791479,8388608),F(-11979235,16777216),F(1)]
        G,Gt=evaluate(q,chart);L=S.Rational(lo,10**9);H=S.Rational(hi,10**9)
        assert inertia(G,L*L)==0 and inertia(G,H*H)==1
        print('chart',chart,'exact point',*[str(x) for x in q],'sigma bracket',float(L),float(H),flush=True)
        if k!=0:continue
        A=G-z*S.eye(4);p=detpoly(A,z);pt=S.Poly(0,z)
        for i in range(4):
            B=A.copy();B[i,:]=Gt[i,:];pt+=detpoly(B,z)
        pl0,pl1=horner_interval(p.diff(),L*L,H*H);pt0,pt1=horner_interval(pt,L*L,H*H)
        assert pl1<0 and pt1<0
        vals=[-x/y for x in (pt0,pt1) for y in (pl0,pl1)]
        print('exact normal derivative d(lambda_min)/d(t_q) in',float(min(vals)),float(max(vals)),flush=True)
        assert max(vals)<0
        # t=2 cos(alpha)-1; alpha half-separation, t=1-alpha^2+O(alpha^4)
        print('positive quadratic coefficient in lambda vs half-angle in',float(-max(vals)),float(-min(vals)))
        print('simple eigenvalue and normal slope point-only, not uniform collar monotonicity')
if __name__=='__main__':main()
