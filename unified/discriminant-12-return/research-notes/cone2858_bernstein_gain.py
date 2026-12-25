"""Exact rational Bernstein positivity over two stereographic disk charts.
Prove unweighted six-coefficient sigma_min > 3/4 uniformly.
No floating-point arithmetic in certificate."""
import sympy as s
from fractions import Fraction as F
from math import comb,lcm
from cone2854_inverse_map import Rs,high
u,v,t,w=s.symbols('u v t w');d=1+u*u+v*v
kn=s.Matrix([2*u,2*v,1-u*u-v*v])
pn=s.Matrix([1-u*u+v*v,-2*u*v,-2*u])
qn=s.Matrix([-2*u*v,1+u*u-v*v,-2*v])
def scaled_high(k,E):
    x,y,z=k;xx,xy,yy,xz,yz=E[0,0],E[0,1],E[1,1],E[0,2],E[1,2]
    # H from k/d,E/d² multiplied by d⁴
    return [-xx*z*d-4*xy*y*z+xz*x*d+xz*y*y+xz*d*d-2*yy*x*z-2*yy*z*d+2*yz*x*y+2*yz*y*d,
            -xx*y*z+xy*x*z+xy*z*d+xz*x*y+xz*y*d-yz*x*x-2*yz*x*d-yz*d*d]
def polycols(south):
    S=s.diag(1,-1,-1) if south else s.eye(3)
    C=[]
    for E in [pn*pn.T-qn*qn.T,pn*qn.T+qn*pn.T]:
        col=[]
        for R in Rs:
            Q=s.Matrix(R).T*S
            numer=scaled_high(Q*kn,Q*E*Q.T)
            # independent exact cancellation check at generic rational point
            sub={u:s.Rational(2,7),v:s.Rational(-1,3)}
            ref=high(Q*kn/d,Q*E*Q.T/d**2)
            assert all(s.cancel((n-d**4*r).subs(sub))==0 for n,r in zip(numer,ref))
            col+=numer
        C.append([s.Poly(x,u,v) for x in col])
    return C
def bern(P):
    # substitute u=2t-1, v=2w-1 via exact coefficient transform
    n,m=P.degree(u),P.degree(v)
    pow=[[0 for j in range(m+1)] for i in range(n+1)]
    for (a,b),c in P.terms():
        c=int(c)
        for i in range(a+1):
            ci=c*comb(a,i)*2**i*(-1)**(a-i)
            for j in range(b+1):
                pow[i][j]+=ci*comb(b,j)*2**j*(-1)**(b-j)
    first=[[sum(F(comb(i,a),comb(n,a))*pow[a][j] for a in range(i+1)) for j in range(m+1)] for i in range(n+1)]
    B=[[sum(F(comb(j,b),comb(m,b))*first[i][b] for b in range(j+1)) for j in range(m+1)] for i in range(n+1)]
    den=lcm(*(v.denominator for row in B for v in row))
    return [[int(x*den) for x in row] for row in B] # positive denominator irrelevant
def split1(a):
    # multiply all half-interval Bernstein coefficients by common 2^n.
    n=len(a)-1;L=[a[0]<<n];R=[a[-1]<<n];b=a
    for k in range(1,n+1):
        b=[b[i]+b[i+1] for i in range(len(b)-1)]
        L.append(b[0]<<(n-k));R.append(b[-1]<<(n-k))
    return L,R[::-1]
def split(B,j):
    if j==0:
        a,b=split(list(map(list,zip(*B))),1)
        return list(map(list,zip(*a))),list(map(list,zip(*b)))
    left,right=[],[]
    for row in B:
        a,b=split1(row);left.append(a);right.append(b)
    return left,right
def minsq(a,b):return F(0) if a<=0<=b else min(a*a,b*b)
def cover(Ps):
    B=[bern(P) for P in Ps];print('Bernstein degrees',[(len(b)-1,len(b[0])-1) for b in B],flush=True)
    todo=[((-F(1),F(1),-F(1),F(1)),B,0)]
    ok=out=sp=dep=0
    while todo:
        (a,b,c,e),Bs,depth=todo.pop();dep=max(dep,depth)
        if minsq(a,b)+minsq(c,e)>1:out+=1;continue
        if all(min(min(row) for row in A)>0 for A in Bs):ok+=1;continue
        assert depth<30,(a,b,c,e,depth)
        j=0 if b-a>=e-c else 1
        S=[split(A,j) for A in Bs]
        if j==0:
            m=(a+b)/2;boxes=[(a,m,c,e),(m,b,c,e)]
        else:
            m=(c+e)/2;boxes=[(a,b,c,m),(a,b,m,e)]
        for ix,box in enumerate(boxes):todo.append((box,[x[ix] for x in S],depth+1))
        sp+=1
    assert ok+out==sp+1
    return ok,out,sp,dep
if __name__=='__main__':
    for south in (False,True):
        a,b=polycols(south);A=16*sum(x*x for x in a)-9*s.Poly(d**8,u,v)
        B=16*sum(x*y for x,y in zip(a,b))
        C=16*sum(x*x for x in b)-9*s.Poly(d**8,u,v)
        G=A*C-B*B
        print('chart south',south,'certificate',cover([A,G]),flush=True)
    print('uniform unweighted six-coefficient sigma_min > 3/4 (strict Bernstein positivity)')
