"""Exact fixed-dyadic interval Krawczyk certificate for a local boundary minimum.
Numerical Newton proposes the center only. Every interval operation uses integers.
"""
import mpmath as mp
from math import isqrt
from pathlib import Path
from itertools import permutations
from fractions import Fraction as F
BITS=160
S=1<<BITS
class I:
    __slots__=('a','b')
    def __init__(self,x=0):
        if isinstance(x,I):self.a,self.b=x.a,x.b
        else:self.a=self.b=int(x)*S
    @classmethod
    def raw(cls,a,b=None):
        o=cls();o.a=a;o.b=a if b is None else b;assert o.a<=o.b;return o
    @classmethod
    def rat(cls,a,b):
        f=F(a,b);n=f.numerator*S;d=f.denominator;return cls.raw(n//d,-((-n)//d))
    def __add__(self,y):
        y=I(y);return I.raw(self.a+y.a,self.b+y.b)
    __radd__=__add__
    def __neg__(self):return I.raw(-self.b,-self.a)
    def __sub__(self,y):return self+-I(y)
    def __rsub__(self,y):return I(y)+-self
    def __mul__(self,y):
        if isinstance(y,int):
            a,b=self.a*y,self.b*y;return I.raw(min(a,b),max(a,b))
        y=I(y);p=[self.a*y.a,self.a*y.b,self.b*y.a,self.b*y.b];return I.raw(min(p)//S,-((-max(p))//S))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=I(y);assert y.a*y.b>0
        fs=[F(a*S,b) for a in (self.a,self.b) for b in (y.a,y.b)]
        lo,hi=min(fs),max(fs);return I.raw(lo.numerator//lo.denominator,-((-hi.numerator)//hi.denominator))
    def absup(self):return max(abs(self.a),abs(self.b))
    def mid(self):return mp.mpf(self.a+self.b)/(2*S)
    def show(self):return (float(F(self.a,S)),float(F(self.b,S)))
def det(A):
    n=len(A);v=I(0)
    for p in permutations(range(n)):
        z=I((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
        for i in range(n):z*=A[i][p[i]]
        v+=z
    return v
def inv3(A):
    d=det(A);assert A[0][0].a>0 and det([r[:2] for r in A[:2]]).a>0 and d.a>0
    return [[det([[A[k][l] for l in range(3) if l!=i] for k in range(3) if k!=j])*((-1)**(i+j))/d for j in range(3)] for i in range(3)]
def dot(a,b):return sum((x*y for x,y in zip(a,b)),I())
def mv(A,v):return [dot(a,v) for a in A]
def matmul(A,B):return [[dot(a,b) for b in zip(*B)] for a in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def sc(A,k):return [[x*k for x in r] for r in A]
def arr(v):return [v[i:i+4] for i in range(0,32,4)]
def weighted(X,Y):
    return [[sum((X[k][i]*W[k]*Y[k][j] for k in range(8)),I()) for j in range(4)] for i in range(4)]
W=[I.rat(14648519,6953463036),I.rat(2357973,285047695)]*3+[I.rat(14648519,13906926072),I.rat(2357973,285047695)]
raw={}
for row in Path('cone2919_chart_coeffs.txt').read_text().splitlines()[1:]:
    a=list(map(int,row.split()));e=tuple(a[:3]);t=a[3]
    if e not in raw:raw[e]=([0]*32,[0]*32)
    for i,c in enumerate(a[36:68]):raw[e][0][i]+=c;raw[e][1][i]+=t*c
orders=[(0,0,0),*(tuple(int(k==i) for k in range(3)) for i in range(3)),*(tuple(int(k==i)+int(k==j) for k in range(3)) for i in range(3) for j in range(i,3))]
# Sparse polynomials for derivatives on t_q=1, plus separate normal derivative.
polys=[]
for d in orders+[None]:
    P=[]
    for e,(v,vt) in raw.items():
        if d is None:p=e;c=vt
        else:
            if any(e[j]<d[j] for j in range(3)):continue
            p=tuple(e[j]-d[j] for j in range(3));m=1
            for j in range(3):
                for k in range(d[j]):m*=e[j]-k
            c=[m*z for z in v]
        nz=[(i,z) for i,z in enumerate(c) if z]
        if nz:P.append((p,nz))
    polys.append(P)
def evalall(q):
    pw=[]
    for x in q[:3]:
        p=[I(1)]
        for _ in range(8):p.append(p[-1]*x)
        pw.append(p)
    N=[]
    for P in polys:
        out=[I() for _ in range(32)]
        for e,nz in P:
            m=pw[0][e[0]]*pw[1][e[1]]*pw[2][e[2]]
            for i,z in nz:out[i]+=m*z
        N.append(arr(out))
    D=1+sum((x*x for x in q[:3]),I())
    f=I(1)/(I(64)*D*D*D*D);C=sc(N[0],f)
    r=[-8*x/D for x in q[:3]]
    Ci=[add(sc(N[1+i],f),sc(C,r[i])) for i in range(3)]
    Cij={};k=4
    for i in range(3):
        for j in range(i,3):
            s=80*q[i]*q[j]/(D*D)-I(8*int(i==j))/D
            Cij[i,j]=add(add(sc(N[k],f),sc(N[1+i],f*r[j])),add(sc(N[1+j],f*r[i]),sc(C,s)));k+=1
    Ct=sc(N[-1],f)
    G=weighted(C,C)
    Gi=[add(weighted(A,C),weighted(C,A)) for A in Ci]
    Gij={(i,j):add(add(weighted(Cij[i,j],C),weighted(C,Cij[i,j])),add(weighted(Ci[i],Ci[j]),weighted(Ci[j],Ci[i]))) for i in range(3) for j in range(i,3)}
    Gt=add(weighted(Ct,C),weighted(C,Ct))
    la=q[3];A=[[G[i][j]-(la if i==j else 0) for j in range(1,4)] for i in range(1,4)]
    B=inv3(A);w=[I(1)]+mv(B,[-G[i][0] for i in range(1,4)]);n=dot(w,w)
    # F=(S_x,S_y,S_z,S), S=G00-lambda-b^T A^-1 b.
    p=[mv(g,w) for g in Gi];g=[dot(w,v) for v in p]
    schur=G[0][0]-la+dot(G[0][1:],w[1:])
    J=[[I() for _ in range(4)] for __ in range(4)]
    for i in range(3):
        for j in range(i,3):
            h=dot(w,mv(Gij[i,j],w))-2*dot(p[i][1:],mv(B,p[j][1:]));J[i][j]=J[j][i]=h
        J[i][3]=2*dot(p[i][1:],mv(B,w[1:]));J[3][i]=g[i]
    J[3][3]=-n
    st=dot(w,mv(Gt,w))
    return g+[schur],J,st,n
def iround(x):return int(mp.nint(x*S))
def main():
    mp.mp.dps=70
    cen=[iround(mp.mpf(x)) for x in ['.06719726317','-.09435162901','-.7140180577','8.391978910483e-9']]
    for k in range(5):
        F0,J,_,_=evalall([I.raw(x) for x in cen]);M=mp.matrix([[x.mid() for x in row] for row in J]);u=mp.matrix([x.mid() for x in F0]);d=mp.lu_solve(M,u)
        print('Newton',k,'max proposal step',mp.nstr(max(map(abs,d)),8),flush=True)
        cen=[x-iround(y) for x,y in zip(cen,d)]
    F0,J,_,_=evalall([I.raw(x) for x in cen]);R=mp.inverse(mp.matrix([[x.mid() for x in r] for r in J]))
    # Fixed preconditioner, all coefficients exact dyadics of precision BITS.
    R=[[I.raw(iround(R[i,j])) for j in range(4)] for i in range(4)]
    print('center integer numerators / 2^160',cen,flush=True)
    print('center approx',*[mp.nstr(mp.mpf(x)/S,30) for x in cen],flush=True)
    print('sqrt lambda',mp.nstr(mp.sqrt(mp.mpf(cen[3])/S),30),flush=True)
    for bits in (28,32,36,40,44):
        rad=S>>bits
        box=[I.raw(x-rad,x+rad) for x in cen]
        try:Fb,Jb,st,n=evalall(box)
        except AssertionError:print('box bits',bits,'A positivity not established',flush=True);continue
        P=matmul(R,Jb);E=[[I(int(i==j))-P[i][j] for j in range(4)] for i in range(4)]
        con=max(sum(x.absup() for x in row) for row in E);disp=max(x.absup() for x in mv(R,F0))
        # Contraction bound in infinity norm and self-map condition, EXACT.
        ok=con<S and disp*S+con*rad<rad*S
        H=[r[:3] for r in Jb[:3]]
        pd=all(det([r[:k] for r in H[:k]]).a>0 for k in (1,2,3))
        print('box bits',bits,'contraction',float(F(con,S)),'center displacement/radius',float(F(disp,rad)),'positive tangent Schur Hessian',pd,'normal derivative',st.show(),'closed',ok,flush=True)
        if ok and pd and st.b<0:
            # Root in strict interior; strong block PD and Schur zero imply simple minimum eigenvalue.
            assert cen[3]-rad>0
            print('CERTIFIED unique root of stationary Schur equations in box; strict constrained local minimum at t_q=1',flush=True)
            err=(disp*S+S-con-1)//(S-con)
            assert err<rad
            print('root distance numerator / 2^160 <=',err,flush=True)
            L,H=cen[3]-err,cen[3]+err
            print('root lambda interval numerators / 2^160',L,H,flush=True)
            # sqrt(lambda) enclosure on a decimal grid, exact squared test.
            scale=10**32
            slo=isqrt(L*scale*scale//S);shi=isqrt(H*scale*scale//S)+1
            assert slo*slo*S<=L*scale*scale and shi*shi*S>=H*scale*scale
            print('root sigma bracket numerators / 10^32',slo,shi,flush=True)
            break
    else:print('NO CERTIFICATE',flush=True)
if __name__=='__main__':main()
