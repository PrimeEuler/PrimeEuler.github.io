"""Rotate root-centered determinant into a fixed dyadic curvature frame.
Allocate each higher monomial to its two stiffest available factors rather
than spreading it over all pairs via Euler weights. Polynomial identity exact.
"""
from cone3050_determinant_growth6 import *
def pplus(a,b):
    out=a.copy()
    for e,z in b.items():out[e]=out.get(e,I())+z
    return out
def pmul(a,b):
    out={}
    for e,x in a.items():
        for f,y in b.items():
            g=tuple(i+j for i,j in zip(e,f));out[g]=out.get(g,I())+x*y
    return out
def substitute(p,V):
    pow=[]
    for i in range(4):
        t={eunit(j):V[i][j] for j in range(4)};a=[{zero:I(1)}]
        for n in range(D):a.append(pmul(a[-1],t))
        pow.append(a)
    out={}
    for e,z in p.items():
        if sum(e)<2:continue
        a={zero:z}
        for i,n in enumerate(e):
            if n:a=pmul(a,pow[i][n])
        out=pplus(out,a)
    return out
def alloc(p,eig):
    Q=defaultdict(lambda:[[I() for _ in range(4)] for _ in range(4)])
    for e,z in p.items():
        keys=sorted((i for i,n in enumerate(e) for _ in range(n)),key=lambda j:eig[j],reverse=True)
        i,j=keys[:2];f=list(e);f[i]-=1;f[j]-=1;A=Q[tuple(f)]
        if i==j:A[i][j]+=z
        else:A[i][j]+=z*I.rat(1,2);A[j][i]+=z*I.rat(1,2)
    return Q
def rows(A):return max(sum(ab(z) for z in row) for row in A)
def solve(face):
    name='aligned' if face else 'separated';H,tails=read(face)
    p={e:z.r for e,z in H[4,4].items()};tail=F(tails[4,4][0],S)
    for e in [zero]+[eunit(i) for i in range(3 if face else 4)]:
        a=p.pop(e);assert a.a<=0<=a.b
    if face:assert p[eunit(3)].b<0
    Q=qmat(p);eig,U=mp.eigsy(midpoint(Q[zero]));assert min(eig)>0
    # V dyadic frame defined exactly, rowwise inverse-norm via V^T proposal
    V=[[point(U[i,j]) for j in range(4)] for i in range(4)]
    W=tr(V);E=[[I(int(i==j))-z for j,z in enumerate(row)] for i,row in enumerate(matmul(W,V))]
    err=rows(E);assert err<1
    invnorm=rows(W)/(1-err)
    vv=matmul(W,V)
    p2=substitute(p,V);Q=alloc(p2,eig)
    # Want congruence by diagonal scaling (already in eigenframe, no orthogonality assumption)
    Dp=[[point(1/mp.sqrt(eig[i])) if i==j else I() for j in range(4)] for i in range(4)]
    C={e:matmul(Dp,matmul(A,Dp)) for e,A in Q.items()};pn=matmul(Dp,matmul(vv,Dp))
    Q0=C[zero]
    print(name,'frame inverse norm upper',float(invnorm),'center residual',float(rows([[x-int(i==j) for j,x in enumerate(row)] for i,row in enumerate(Q0)])),flush=True)
    for r in [F(1),F(3,4),F(1,2),F(3,8),F(1,4),F(3,16),F(1,8),F(3,32),F(1,16),F(1,32),F(1,64),F(1,128)]:
        y=invnorm*r
        # Bound each factor independently in y, including y outside unit cube
        # if rho=1; model tail still evaluated on original |u|<=rho.
        errors=[F(0) for i in range(4)]
        for e,A in C.items():
            for i in range(4):
                for j in range(4):
                    z=A[i][j]-int(e==zero and i==j)
                    errors[i]+=ab(z)*y**sum(e)
        for i in range(4):errors[i]+=tail*r**(D-1)*sum(ab(z) for z in pn[i])
        em=max(errors);b=corner_lower(H,tails,r);passed=em<1 and b>0
        print(name,'rho',float(r),'radius about actual root',float(r*scale),'residual',float(em),'B lower',float(b),'PASS',passed,flush=True)
        if passed:
            P=matmul(V,Dp);m=(1-em)/sum(ab(z)**2 for row in P for z in row)/scale**2
            print(name,'det lower quadratic coefficient',float(m),flush=True)
            Path('cone3050_'+name+'_certificate.json').write_text(json.dumps({
                'rho':[r.numerator,r.denominator],'V':[[[z.a,z.b] for z in row] for row in V],
                'Dp':[[[z.a,z.b] for z in row] for row in Dp],
                'row_bounds':[[x.numerator,x.denominator] for x in errors],'B_lower':[b.numerator,b.denominator],
                'det_growth':[m.numerator,m.denominator]},indent=2)+'\n')
            return r
    return None
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:res=list(pool.map(solve,[True,False]))
    print('certified actual-root radii',res,flush=True)
