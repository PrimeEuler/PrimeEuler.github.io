"""Validated Schur stationary equations for the two finite-frequency branches.
The C++ evaluator supplies full complex Gram jets; fixedpoint interval Krawczyk
proves a joint equal-gain root, not global optimality.
"""
from cone2988_stationary_krawczyk import I,S,matmul,mv,det,inv3
from fractions import Fraction as F
from decimal import Decimal,getcontext
from itertools import permutations
from concurrent.futures import ThreadPoolExecutor
import mpmath as mp
import subprocess,sys,ast,re
from pathlib import Path
getcontext().prec=200;mp.mp.dps=65
EXEC="./cone3024_quad_interval"
V=5
pairs=[(i,j) for i in range(V) for j in range(i,V)]
def hexrat(s):
    if s[0]=='-':return -hexrat(s[1:])
    a,b=s.split('p');a=a[2:];whole,_,frac=a.partition('.')
    return F(int(whole+frac,16),16**len(frac))*F(2)**int(b)
def ri(a,b):
    a,b=hexrat(a),hexrat(b);return I.raw(a.numerator*S//a.denominator,-((-b.numerator*S)//b.denominator))
def dec(a):return str(Decimal(a)/Decimal(S))
class Z:
    __slots__=('r','i')
    def __init__(self,r=0,i=0):self.r=I(r);self.i=I(i)
    def __add__(self,y):
        y=wrap(y);return Z(self.r+y.r,self.i+y.i)
    __radd__=__add__
    def __neg__(self):return Z(-self.r,-self.i)
    def __sub__(self,y):return self+-wrap(y)
    def __mul__(self,y):
        y=wrap(y);return Z(self.r*y.r-self.i*y.i,self.r*y.i+self.i*y.r)
    __rmul__=__mul__
    def conj(self):return Z(self.r,-self.i)
    def divreal(self,y):return Z(self.r/y,self.i/y)
def wrap(x):return x if isinstance(x,Z) else Z(x)
def dot(a,b):return sum((x.conj()*y for x,y in zip(a,b)),Z())
def mvZ(A,v):return [sum((x*y for x,y in zip(row,v)),Z()) for row in A]
def detZ(A):
    n=len(A);z=Z()
    for p in permutations(range(n)):
        a=Z((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
        for i in range(n):a*=A[i][p[i]]
        z+=a
    return z
def invZ(A):
    d=detZ(A);assert d.i.a<=0<=d.i.b
    for k in range(1,4):
        z=detZ([r[:k] for r in A[:k]]);assert z.r.a>0 and z.i.a<=0<=z.i.b
    return [[(detZ([[A[k][l] for l in range(3) if l!=i] for k in range(3) if k!=j])*((-1)**(i+j))).divreal(d.r) for j in range(3)] for i in range(3)]
def gram(q):
    inp=''.join(dec(x.a)+' '+dec(x.b)+'\n' for x in q)
    p=subprocess.run([EXEC],input=inp,text=True,capture_output=True,check=True)
    g=[[[Z() for _ in range(4)] for _ in range(4)] for _ in range(21)]
    for row in p.stdout.splitlines():
        i,j,k,*a=row.split();i,j,k=map(int,(i,j,k));v=Z(ri(*a[:2]),ri(*a[2:]))
        if k: v=v*(256 if k<=5 else (65536*(2 if pairs[k-6][0]==pairs[k-6][1] else 1)))
        g[k][i][j]=v;g[k][j][i]=v.conj()
    assert len(p.stdout.splitlines())==210
    return g[0],g[1:6],dict(zip(pairs,g[6:])),p.stderr.strip()
def branch(q,lam,inds):
    H,G,GG,tail=gram(q)
    B=[[H[i][j]-(Z(lam) if i==j else Z()) for j in range(1,4)] for i in range(1,4)]
    A=invZ(B);v=[Z(1)]+mvZ(A,[-H[i][0] for i in range(1,4)])
    n=dot(v,v).r;schur=(H[0][0]-Z(lam)+sum((H[0][j]*v[j] for j in range(1,4)),Z())).r
    pv=[mvZ(G[i],v) for i in range(V)]
    dr=[dot(v,z).r for z in pv]
    Av=[mvZ(A,z[1:]) for z in pv];vlam=mvZ(A,v[1:])
    hess=[[dot(v,mvZ(GG[min(i,j),max(i,j)],v)).r-2*dot(pv[i][1:],Av[j]).r for j in range(V)] for i in range(V)]
    mix=[2*dot(pv[i][1:],vlam).r for i in range(V)]
    F0=[dr[i] for i in inds]+[schur]
    # full derivatives in x,y,z,t,omega,lambda
    J=[hess[i]+[mix[i]] for i in inds]+[dr+[-n]]
    Hess=[[hess[i][j] for j in inds] for i in inds]
    return F0,J,Hess,dr[3]/n,dr[4]/n,tail
def system(x):
    qa=x[:3]+[I(1),x[8]];qb=x[3:7]+[x[8]];la=x[7]
    with ThreadPoolExecutor(2) as pool:
        M=pool.submit(branch,qa,la,[0,1,2]);N=pool.submit(branch,qb,la,[0,1,2,3]);A,B=M.result(),N.result()
    F0=A[0]+B[0];J=[]
    for r in A[1]:J.append(r[:3]+[I()]*4+[r[5],r[4]])
    for r in B[1]:J.append([I()]*3+r[:4]+[r[5],r[4]])
    return F0,J,A,B
def mid(x):return x.mid()
def ir(x):return int(mp.nint(x*S))
def mat(a):return mp.matrix([[mid(x) for x in r] for r in a])
def newton(cen=None):
    q=['.07955','-.0772','-.8965','.12950','-.04329','-1.08425','.91171','.0000001422','.00689']
    if cen is None:cen=[ir(mp.mpf(x)) for x in q]
    for k in range(5):
        F0,J,*_=system([I.raw(x) for x in cen]);dx=mp.lu_solve(mat(J),mp.matrix([mid(x) for x in F0]))
        print('Newton',k,'max step',mp.nstr(max(map(abs,dx)),7),'F max interval radius',float(F(max(x.b-x.a for x in F0),2*S)),flush=True)
        cen=[a-ir(d) for a,d in zip(cen,dx)]
        if max(map(abs,dx))<mp.mpf('1e-13'):break
    print('center approx',*[mp.nstr(mp.mpf(x)/S,26) for x in cen],flush=True)
    print('center integer numerators / 2^160',cen,flush=True)
    return cen
def prove(cen):
    global EXEC
    EXEC="./cone3024_quad_interval"
    F0,J,*_=system([I.raw(x) for x in cen]);R0=mp.inverse(mat(J));R=[[I.raw(ir(R0[i,j])) for j in range(9)] for i in range(9)]
    delta=mv(R,F0)
    print('preconditioned center residual',*[x.show() for x in delta],flush=True)
    EXEC="./cone3022_retarded_interval"  # lower precision sufficient for derivative bounds on small boxes
    for n in (42,44,46,48,50):
        # diagonal scaling radii: lambda changes much less than coordinate, omega moderately less
        rad=[S>>n]*7+[S>>(n+12),S>>(n+4)]
        q=[I.raw(c-r,c+r) for c,r in zip(cen,rad)]
        try:Fb,Jb,A,B=system(q)
        except AssertionError:print('radius bits',n,'corner block positivity fail',flush=True);continue
        P0=matmul(R,Jb);E=[[I(int(i==j))-P0[i][j] for j in range(9)] for i in range(9)]
        # infinity row sums after diagonal scaling, exact fractions
        con=max(sum(F(E[i][j].absup()*rad[j],S*rad[i]) for j in range(9)) for i in range(9))
        disp=max(F(delta[i].absup(),rad[i]) for i in range(9))
        pd=[all(det([r[:k] for r in M[:k]]).a>0 for k in range(1,len(M)+1)) for M in (A[2],B[2])]
        slope=A[4]-B[4]
        ok=con+disp<1 and all(pd) and A[3].b<0 and slope.a>0
        print('radius bits',n,'contraction',float(con),'displacement',float(disp),'PD Hessians',pd,'face normal lambda_t',A[3].show(),'slope diff',slope.show(),'closed',ok,flush=True)
        if ok:
            err=[(F(r)*disp/(1-con)).__ceil__() for r in rad]
            print('joint crossing root unique in box, exact root error numerators / 2^160',err,flush=True)
            print('lambda interval numerators / 2^160',cen[7]-err[7],cen[7]+err[7],flush=True)
            print('omega interval numerators / 2^160',cen[8]-err[8],cen[8]+err[8],flush=True)
            print('frequency interval',I.raw(cen[8]-err[8],cen[8]+err[8]).show(),'lambda interval',I.raw(cen[7]-err[7],cen[7]+err[7]).show(),flush=True)
            print('t interior interval',I.raw(cen[6]-err[6],cen[6]+err[6]).show(),'lambda slopes',A[4].show(),B[4].show(),flush=True)
            print('strict local minima, transverse crossing; global dominance not proved',flush=True)
            return
    print('NO CERTIFICATE',flush=True)
if __name__=='__main__':
    if len(sys.argv)>1:
        cen=ast.literal_eval(re.search(r'center integer numerators / 2\^160 (\[.*\])',Path(sys.argv[1]).read_text())[1])
    else:cen=None
    cen=newton(cen)
    prove(cen)
