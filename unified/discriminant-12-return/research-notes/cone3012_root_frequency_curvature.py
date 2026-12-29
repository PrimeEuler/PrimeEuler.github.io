"""Exact fixedpoint enclosure for the omega^2 coefficient at certified static root.
Full 32-output whitened quotient Gram via exact rational ray moment inner products.
"""
from cone2988_stationary_krawczyk import I,S,matmul,add,sc,dot,mv,inv3,det
from cone3011_retarded_moments import load,gram
from pathlib import Path
from fractions import Fraction as F
from math import isqrt
import ast,re
def rat(f):f=F(f);return I.rat(f.numerator,f.denominator)
def tr(M):return list(map(list,zip(*M)))
def sub(A,B):return add(A,sc(B,-1))
def outer(a,b):return [[x*y for y in b] for x in a]
def vneg(a):return [-x for x in a]
def root():
    txt=Path('cone2988_stationary_krawczyk_results.txt').read_text()
    p=ast.literal_eval(re.search(r'center integer numerators / 2\^160 (\[.*\])',txt)[1])
    r=int(re.search(r'root distance numerator / 2\^160 <= (\d+)',txt)[1])
    return [I.raw(x-r,x+r) for x in p]
def frame(q):
    w,x,y,z=q[0],q[1],I(1),q[2];D=w*w+x*x+y*y+z*z
    return sc([[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],
               [2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],
               [2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]],I(1)/D)
def rolls():
    eye=[[I(int(i==j)) for j in range(3)] for i in range(3)]
    h=isqrt(S*S//2);assert 2*h*h<S*S<2*(h+1)**2
    h=I.raw(h,h+1)
    return [[[eye[(i-j)%3][k] for k in range(3)] for i in range(3)] for j in range(3)]+[[[I(1),I(),I()],[I(),h,-h],[I(),h,h]]]
def evalpair(f,k,p,q,n):
    # derivative at angle alpha=0, along k'=p, p'=-k.
    EE=[sub(outer(p,p),outer(q,q)),add(outer(p,q),outer(q,p))]
    DE=[sc(add(outer(k,p),outer(p,k)),-1),sc(add(outer(k,q),outer(q,k)),-1)]
    powers=[]
    for x in k:
        a=[I(1)]
        for _ in range(6):a.append(a[-1]*x)
        powers.append(a)
    ij=[(0,0),(0,1),(1,1),(0,2),(1,2)]
    out=[[I() for _ in range(4)] for _ in range(n+1)]
    for ex,co in f.terms():
        j,*rest=ex;ex=rest[:3];ev=rest[3:];assert sum(ev)==1;b=ev.index(1);a0,b0=ij[b]
        coeff=rat(co);v=coeff
        for t in range(3):v*=powers[t][ex[t]]
        dv=I()
        for t in range(3):
            if not ex[t]:continue
            a=coeff*ex[t]*p[t]
            for l in range(3):a*=powers[l][ex[l]-(l==t)]
            dv+=a
        for col in range(2):
            out[j][col]+=v*EE[col][a0][b0]
            out[j][col+2]+=dv*EE[col][a0][b0]+v*DE[col][a0][b0]
    return out
def fullgram(A,B,W):return sc(matmul(matmul(tr(A),W),B),I.rat(1,3))
def calc():
    fs=load('cone3011_retarded_moments_n2.txt');q=root();m,d,n=tr(frame(q));Dmax=max(f.degree(fs[0].gens[0]) for f in fs);W=[[rat(x) for x in row] for row in gram(Dmax).tolist()]
    G=[[ [[I() for j in range(4)] for i in range(4)] for j in range(3)] for k in range(3)]
    for R in rolls():
        M=[evalpair(f,mv(tr(R),m),mv(tr(R),d),mv(tr(R),n),Dmax) for f in fs]
        for i in range(3):
            for j in range(3):G[i][j]=add(G[i][j],fullgram(M[i],M[j],W))
    # Verify full static equals independent audited weighted compact static matrix at exact same root enclosure.
    from cone2988_stationary_krawczyk import raw,weighted,arr
    pw=[]
    for x in q[:3]:
        v=[I(1)]
        for _ in range(8):v.append(v[-1]*x)
        pw.append(v)
    out=[I() for _ in range(32)]
    for e,(v,vt) in raw.items():
        a=pw[0][e[0]]*pw[1][e[1]]*pw[2][e[2]]
        for j,b in enumerate(v):out[j]+=a*b
    DD=1+sum((x*x for x in q[:3]),I());C=sc(arr(out),I(1)/(64*DD*DD*DD*DD));H0=weighted(C,C)
    E=sub(G[0][0],H0);assert all(x.a<=0<=x.b for r in E for x in r)
    print('static Gram cross-check max interval error',max(float(F(x.absup(),S)) for r in E for x in r))
    H=G[0][0];K=sub(G[1][0],G[0][1]);L=sub(G[1][1],sc(add(G[0][2],G[2][0]),I.rat(1,2)))
    assert all((K[i][j]+K[j][i]).a<=0<=(K[i][j]+K[j][i]).b for i in range(4) for j in range(4))
    la=q[3];A=[[H[i][j]-(la if i==j else 0) for j in range(1,4)] for i in range(1,4)]
    B=inv3(A);v=[I(1)]+mv(B,[-H[i][0] for i in range(1,4)]);n=dot(v,v)
    residual=H[0][0]-la+dot(H[0][1:],v[1:]);assert residual.a<=0<=residual.b
    Kv=mv(K,v);assert dot(v,Kv).a<=0<=dot(v,Kv).b
    a=dot(v,mv(L,v))/n;b=dot(Kv[1:],mv(B,Kv[1:]))/n;c=a-b
    print('fixed root direct second coefficient',a.show())
    print('fixed root mixing subtraction',b.show())
    print('lambda omega^2 coefficient',c.show(),'integer endpoints / 2^160',c.a,c.b)
    assert b.a>=0
    print('frequency curvature sign', 'positive' if c.a>0 else 'negative' if c.b<0 else 'UNRESOLVED')
    return c
if __name__=='__main__':calc()
