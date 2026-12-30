"""Physical u-space tensor interpolation of normalized curvature matrix C(V^-1 u).
Exact dyadic V; inverse enclosed by Gauss-Jordan over exact rationals.
No tests at vertices outside u domain. Chain Hessian bound from polynomial in y.
"""
from cone3070_degree8_hat_psd import *
def inverse(V):
    assert all(z.a==z.b for row in V for z in row)
    M=[[F(z.a,S) for z in row]+[F(i==j) for j in range(4)] for i,row in enumerate(V)]
    for j in range(4):
        k=next(i for i in range(j,4) if M[i][j]);M[j],M[k]=M[k],M[j]
        d=M[j][j];M[j]=[z/d for z in M[j]]
        for i in range(4):
            if i!=j:
                a=M[i][j];M[i]=[x-a*y for x,y in zip(M[i],M[j])]
    assert [a[:4] for a in M]==[[F(i==j) for j in range(4)] for i in range(4)]
    return [a[4:] for a in M]
def physical_proof(face,r,data,limit=2400,mu=F(1,128)):
    V,Dp,yn,C,tail,eta,tau,pn=frame(face,r,data)
    H,tails,*_=data;b=corner8(H,tails,r)
    if b<=0:return
    A=inverse(V);Ar=[[rat(z) for z in row] for row in A]
    P=matmul(V,Dp);growth=mu/sum(ab(z)**2 for row in P for z in row)/R8**2
    root=tuple((-r,F(0) if face and j==3 else r) for j in range(4))
    # Fixed coefficient polynomial and exact rational coordinate transformation.
    terms=list(C.items());cache={}
    def val(u):
        if u in cache:return cache[u]
        y=[rat(sum(z*x for z,x in zip(row,u))) for row in A]
        pw=[[I(1) for _ in range(7)] for _ in y]
        for j in range(4):
            for n in range(1,7):pw[j][n]=pw[j][n-1]*y[j]
        M=[[I() for _ in range(4)] for _ in range(4)]
        for e,B in terms:
            w=I(1)
            for j,n in enumerate(e):
                if n:w=w*pw[j][n]
            for i in range(4):
                for j in range(i,4):
                    if not (B[i][j].a==B[i][j].b==0):M[i][j]+=w*B[i][j]
        for i in range(4):
            for j in range(i):M[i][j]=M[j][i]
        cache[u]=M;return M
    # Bound true matrix row-sums of each y-Hessian derivative globally.
    # A is exact rational, y interval obtained from the physical root.
    Y=[sum((Ar[i][j]*I.raw(rat(l).a,rat(h).b) for j,(l,h) in enumerate(root)),I()) for i in range(4)]
    Ymax=[ab(z) for z in Y]
    rs=[[ [F(0) for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for e,B in terms:
        rr=[sum(ab(z) for z in row) for row in B]
        for i in range(4):
            for j in range(4):
                k=e[i]*(e[j]-(i==j))
                if not k:continue
                f=F(k)
                for l in range(4):f*=Ymax[l]**(e[l]-(l==i)-(l==j))
                for m in range(4):rs[i][j][m]+=f*rr[m]
    # Exact chain rule for pure u_jj derivatives. Bound each row separately.
    d2=[[sum(abs(A[i][j]*A[k][j])*rs[i][k][m] for i in range(4) for k in range(4)) for m in range(4)] for j in range(4)]
    def error(B):
        return max(sum((h-l)**2*d2[j][m]/8 for j,(l,h) in enumerate(B)) for m in range(4))
    stack=[(root,0)];n=ok=depthmax=0;emax=F(0)
    while stack:
        B,depth=stack.pop();n+=1;depthmax=max(depth,depthmax)
        rl=max(max(abs(l),abs(h)) for l,h in B);rt=max(map(abs,B[3]))
        T=[[z*rat(tau*rl**7) for z in row] for row in pn]
        if face and rt:
            a=F(-data[2][eunit(3)].b,S)
            extra=min(a/r,max(F(0),a/rt-F(eta.a,S)))
            E=rat(extra);T=[[T[i][j]-E*P[3][i]*P[3][j] for j in range(4)] for i in range(4)]
        err=error(B);d=rat(mu+err);Dd=I.raw(d.b)
        if all(ldlt(val(u),Dd,T) for u in product(*B)):ok+=1;emax=max(emax,err);continue
        if n>=limit or depth>=24:
            print('FAIL physical','aligned' if face else 'separated','rho',float(r),'nodes',n,'depth',depth,'accepted',ok,'pending',len(stack),'vertices',len(cache),'tail',float(tail),flush=True)
            return
        # Split strongest interpolation error coordinate; no more than factor 4 anisotropy
        widths=[h-l for l,h in B];wmax=max(widths)
        k=max((j for j in range(4) if widths[j]>=wmax/4),key=lambda j:widths[j]**2*max(d2[j]))
        l,h=B[k];m=(l+h)/2;L=list(B);R=list(B);L[k]=(l,m);R[k]=(m,h)
        stack.append((tuple(R),depth+1));stack.append((tuple(L),depth+1))
    print('PASS physical','aligned' if face else 'separated','rho',float(r),'nodes',n,'leaves',ok,'depth',depthmax,'vertices',len(cache),'max interp',float(emax),'tail',float(tail),'growth',float(growth),flush=True)
    return {'rho':[r.numerator,r.denominator],'model_scale':[R8.numerator,R8.denominator],
            'V':[[[z.a,z.b] for z in row] for row in V],'Dp':[[[z.a,z.b] for z in row] for row in Dp],
            'normal_shift_numerator':eta.a,'remainder':[tau.numerator,tau.denominator],
            'B_lower':[b.numerator,b.denominator],'det_growth':[growth.numerator,growth.denominator],
            'cells':n,'accepted':ok,'depth':depthmax,'vertices':len(cache),'mu':[mu.numerator,mu.denominator],
            'max_interpolation':[emax.numerator,emax.denominator]}
if __name__=='__main__':
    def run(face):
        name='aligned' if face else 'separated';data=extended8(face)
        for r in ([F(5,8),F(9,16),F(1,2)] if face else [F(1),F(7,8),F(3,4)]):
            print('physical',name,'rho',float(r),flush=True)
            C=physical_proof(face,r,data,limit=1500)
            if C:
                Path('cone3073_'+name+'_certificate.json').write_text(json.dumps(C,indent=2)+'\n');return
    with ThreadPoolExecutor(2) as pool:list(pool.map(run,[True,False]))
