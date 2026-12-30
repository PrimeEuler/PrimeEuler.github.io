"""Physical-coordinate hat proof with directional quadratic fallback.
A failed matrix-PD test does not imply determinant negativity: only the
actual normalized displacement x=Dp^-1 V^-1 u is needed.
"""
from cone3073_physical_hat import *
def dir_quad(A,T,d,x,surplus=I()):
    # Lower bound x^T (A - T - d I) x by centered quadratic expansion.
    # Exact interval coefficients; x given as an interval vector.
    B=[[A[i][j]-T[i][j]-(d if i==j else I()) for j in range(4)] for i in range(4)]
    c=[I.raw((z.a+z.b)//2) for z in x]
    dx=[z-y for z,y in zip(x,c)]
    lin=[sum((B[i][j]*c[j] for j in range(4)),I()) for i in range(4)]
    e=sum((c[i]*lin[i]+2*dx[i]*lin[i] for i in range(4)),I())
    for i in range(4):
        # Squares range exactly through zero.
        z=dx[i];m=max(abs(z.a),abs(z.b));n=0 if z.a<=0<=z.b else min(abs(z.a),abs(z.b))
        sq=I.raw(n*n//S,-(-m*m//S))
        e+=B[i][i]*sq
        for j in range(i):e+=2*B[i][j]*dx[i]*dx[j]
    return (e+surplus).a>0
def proof(face,r,data,limit=2200,mu=F(1,128),model_scale=R8,root=None):
    V,Dp,yn,C,tail,eta,tau,pn=frame(face,r,data)
    H,tails,*_=data;b=corner8(H,tails,r)
    if b<=0:return
    A=inverse(V);Ar=[[rat(z) for z in row] for row in A]
    # x = Dp^-1 A u (Dp is diagonal, exact dyadic).
    X=[[rat(A[i][j]/F(Dp[i][i].a,S)) for j in range(4)] for i in range(4)]
    P=matmul(V,Dp);growth=mu/sum(ab(z)**2 for row in P for z in row)/model_scale**2
    if root is None:root=tuple((-r,F(0) if face and j==3 else r) for j in range(4))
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
    Y=[sum((Ar[i][j]*I.raw(rat(l).a,rat(h).b) for j,(l,h) in enumerate(root)),I()) for i in range(4)]
    Ymax=[ab(z) for z in Y]
    rs=[[[F(0) for _ in range(4)] for _ in range(4)] for _ in range(4)]
    for e,B in terms:
        rr=[sum(ab(z) for z in row) for row in B]
        for i in range(4):
            for j in range(4):
                k=e[i]*(e[j]-(i==j))
                if not k:continue
                f=F(k)
                for l in range(4):f*=Ymax[l]**(e[l]-(l==i)-(l==j))
                for m in range(4):rs[i][j][m]+=f*rr[m]
    d2=[[sum(abs(A[i][j]*A[k][j])*rs[i][k][m] for i in range(4) for k in range(4)) for m in range(4)] for j in range(4)]
    def error(B):return max(sum((h-l)**2*d2[j][m]/8 for j,(l,h) in enumerate(B)) for m in range(4))
    stack=[(root,0)];n=psd=direction=depthmax=0;emax=F(0)
    while stack:
        B,depth=stack.pop();n+=1;depthmax=max(depth,depthmax)
        rl=max(max(abs(l),abs(h)) for l,h in B);rt=max(map(abs,B[3]))
        T=[[z*rat(tau*rl**7) for z in row] for row in pn]
        if face and rt:
            a=F(-data[2][eunit(3)].b,S)
            extra=min(a/r,max(F(0),a/rt-F(eta.a,S)))
            E=rat(extra);T=[[T[i][j]-E*P[3][i]*P[3][j] for j in range(4)] for i in range(4)]
        err=error(B);d=rat(mu+err);Dd=I.raw(d.b)
        vs=tuple(product(*B))
        if all(ldlt(val(u),Dd,T) for u in vs):
            psd+=1;emax=max(emax,err);continue
        box=[I.raw(rat(l).a,rat(h).b) for l,h in B]
        x=[sum((z*w for z,w in zip(row,box)),I()) for row in X]
        # Each vertex matrix is tested against ALL x in this physical cell.
        # Convex interpolation then gives the same mu*||x||^2 guarantee.
        # Directional fallback can use the actual scalar tail and all the
        # unallocated normal linear surplus, rather than the matrix tail.
        # p1<0 on face, eta is the part already built into C.
        surplus=-tau*rl**9
        if face:
            a=F(-data[2][eunit(3)].b,S);e0=F(eta.a,S)
            ll,hh=-B[3][1],-B[3][0]
            assert 0<=ll<=hh<=r
            surplus+=min(a*ll-e0*ll**2,a*hh-e0*hh**2)
        S0=I.raw(rat(surplus).a)
        Z0=[[I() for _ in range(4)] for _ in range(4)]
        if all(dir_quad(val(u),Z0,Dd,x,S0) for u in vs):
            direction+=1;emax=max(emax,err);continue
        if n>=limit or depth>=28:
            print('FAIL directional','aligned' if face else 'separated','rho',float(r),'nodes',n,'depth',depth,'psd',psd,'direction',direction,'pending',len(stack),'vertices',len(cache),'tail',float(tail),'failed box',[[float(a),float(b)] for a,b in B],flush=True)
            return
        widths=[h-l for l,h in B];wmax=max(widths)
        k=max((j for j in range(4) if widths[j]>=wmax/4),key=lambda j:widths[j]**2*max(d2[j]))
        l,h=B[k];m=(l+h)/2;L=list(B);R=list(B);L[k]=(l,m);R[k]=(m,h)
        stack.append((tuple(R),depth+1));stack.append((tuple(L),depth+1))
    print('PASS directional','aligned' if face else 'separated','rho',float(r),'nodes',n,'psd',psd,'direction',direction,'depth',depthmax,'vertices',len(cache),'max interp',float(emax),'tail',float(tail),'growth',float(growth),flush=True)
    return {'rho':[r.numerator,r.denominator],'model_scale':[model_scale.numerator,model_scale.denominator],
            'V':[[[z.a,z.b] for z in row] for row in V],'Dp':[[[z.a,z.b] for z in row] for row in Dp],
            'normal_shift_numerator':eta.a,'remainder':[tau.numerator,tau.denominator],
            'B_lower':[b.numerator,b.denominator],'det_growth':[growth.numerator,growth.denominator],
            'cells':n,'psd':psd,'direction':direction,'accepted':psd+direction,'depth':depthmax,'vertices':len(cache),
            'mu':[mu.numerator,mu.denominator],'max_interpolation':[emax.numerator,emax.denominator]}

def orthant_data(data,sgn):
    H,t,p,old,high,ptail=data
    q={e:I.raw(v.a if sum(n for n,s in zip(e,sgn) if s<0)%2==0 else v.b) for e,v in p.items()}
    return H,t,q,old,high,ptail
def run(r,face=True,limit=1000):
    data=extended8(face)
    out=[]
    signs=[s+(-1,) for s in product((-1,1),repeat=3)] if face else list(product((-1,1),repeat=4))
    for s in signs:
        B=tuple((F(0),r) if v>0 else (-r,F(0)) for v in s)
        print('orthant',s,'rho',float(r),flush=True)
        C=proof(face,r,orthant_data(data,s),limit=limit,root=B)
        if not C:return None
        C['signs']=list(s);out.append(C)
    growth=min(F(*C['det_growth']) for C in out);b=F(*out[0]['B_lower'])
    assert all(F(*C['B_lower'])==b for C in out)
    return {'rho':[r.numerator,r.denominator],'model_scale':[R8.numerator,R8.denominator],
            'B_lower':[b.numerator,b.denominator],'det_growth':[growth.numerator,growth.denominator],
            'orthants':out,'cells':sum(C['cells'] for C in out),
            'psd':sum(C['psd'] for C in out),'direction':sum(C['direction'] for C in out)}
if __name__=='__main__':
    for r in [F(1),F(7,8),F(3,4),F(11,16)]:
        C=run(r,limit=1000)
        if C:
            Path('cone3078_aligned_certificate.json').write_text(json.dumps(C,indent=2)+'\n')
            print('FULL PASS orthants',float(r),C['cells'],C['psd'],C['direction'],flush=True);break
