"""Piecewise multilinear matrix interpolation on the curvature frame.
For exact symmetric C(y), ||C(y)-I_cell C(y)||_inf <= sum_i h_i²/8
 times row sums of componentwise absolute second derivative envelopes.
Vertex interval LDL proves PSD with margin for every allowed coefficient.
"""
from cone3069_degree8_remainder import *
import cone3050_curvature_pair_allocation6 as poly6
poly6.D=8 # polynomial substitution only; full analytic model separately validated

from itertools import product
def frame(face,r,data):
    H,tails,p0,*_=data;tau,*_=rem8(data,r);p=p0.copy()
    eta=I()
    if face:
        a=F(-p[eunit(3)].b,S);eta=I.raw((a/r*S).__floor__())
        assert F(eta.a,S)*r<=a
        p[(0,0,0,2)]=p.get((0,0,0,2),I())+eta
    eig,U=mp.eigsy(midpoint(qmat(p)[zero]));assert min(eig)>0
    V=[[point(U[i,j]) for j in range(4)] for i in range(4)]
    W=tr(V);E=[[I(int(i==j))-z for j,z in enumerate(row)] for i,row in enumerate(matmul(W,V))]
    er=rows(E);assert er<1
    invnorm=rows(W)/(1-er)
    ynorm=[sum(ab(z) for z in W[i])+sum(ab(z) for z in E[i])*invnorm for i in range(4)]
    vv=matmul(W,V);p2=substitute(p,V);Q=alloc(p2,eig);rebuilt={}
    for e,A in Q.items():
        for i in range(4):
            for j in range(4):
                f=list(e);f[i]+=1;f[j]+=1;f=tuple(f);rebuilt[f]=rebuilt.get(f,I())+A[i][j]
    assert set(rebuilt)==set(p2) and all(rebuilt[e].a<=p2[e].a<=p2[e].b<=rebuilt[e].b for e in p2)
    Dp=[[point(1/mp.sqrt(eig[i])) if i==j else I() for j in range(4)] for i in range(4)]
    C={e:matmul(Dp,matmul(A,Dp)) for e,A in Q.items()}
    pn=matmul(Dp,matmul(vv,Dp));tail_margin=tau*r**7*rows(pn)
    return V,Dp,ynorm,C,tail_margin,eta,tau,pn
def ldlt(A,d,T):
    # Interval Gaussian elimination for symmetric matrix; all pivots strictly positive.
    B=[[A[i][j]-T[i][j]-(d if i==j else 0) for j in range(4)] for i in range(4)]
    for k in range(4):
        p=B[k][k]
        if p.a<=0:return False
        for i in range(k+1,4):
            for j in range(i,4):
                B[i][j]=B[i][j]-B[k][i]*B[k][j]/p;B[j][i]=B[i][j]
    return True
def proof(face,r,data,limit=2400,model_scale=scale,mu=F(1,128)):
    V,Dp,yn,C,tail,eta,tau,pn=frame(face,r,data)
    H,tails,*_=data;b=corner8(H,tails,r);assert b>0
    bounds=[F((y*r*2**20).__ceil__(),2**20) for y in yn];box=tuple((-h,h) for h in bounds)
    P=matmul(V,Dp);growth=mu/sum(ab(z)**2 for row in P for z in row)/model_scale**2
    # Fixed dyadic exact C coefficients; cache vertex interval matrices.
    cache={};terms=[(e,A) for e,A in C.items()]
    def val(y):
        if y in cache:return cache[y]
        pw=[[I(1) for i in range(7)] for v in y]
        for j in range(4):
            for n in range(1,7):pw[j][n]=pw[j][n-1]*rat(y[j])
        M=[[I() for j in range(4)] for i in range(4)]
        for e,A in terms:
            w=I(1)
            for j in range(4):w=w*pw[j][e[j]]
            for i in range(4):
                for j in range(i,4):M[i][j]+=w*A[i][j]
        for i in range(4):
            for j in range(i):M[i][j]=M[j][i]
        cache[y]=M;return M
    # Row-sum second derivative bound per axis, computed from exact coefficients.
    rowterms=[(e,[sum(ab(z) for z in row) for row in A]) for e,A in terms]
    def error(B):
        a=[max(abs(l),abs(h)) for l,h in B]; row=[F(0)]*4
        for e,rs in rowterms:
            cost=F(0)
            for j in range(4):
                if e[j]<2:continue
                v=F(e[j]*(e[j]-1),8)*(B[j][1]-B[j][0])**2
                for k in range(4):v*=a[k]**(e[k]-2*(j==k))
                cost+=v
            for i in range(4):row[i]+=rs[i]*cost
        return max(row)
    def local_radius(B):
        Y=[I.raw(rat(l).a,rat(h).b) for l,h in B]
        rr=F(0);rt=F(0)
        for j in range(4):
            U=sum((V[j][i]*Y[i] for i in range(4)),I())
            l=-r;h=F(0) if face and j==3 else r
            lo=max(l,F(U.a,S));hi=min(h,F(U.b,S))
            if lo>hi:return None
            rr=max(rr,abs(lo),abs(hi))
            if j==3:rt=max(abs(lo),abs(hi))
        return rr,rt
    stack=[(box,0)];n=skip=ok=depthmax=0;emax=F(0);rawfail=0
    while stack:
        B,depth=stack.pop();n+=1;depthmax=max(depth,depthmax)
        rad=local_radius(B)
        if rad is None:skip+=1;continue
        rl,rt=rad
        # Fixed global coefficient tail valid also for local subradius.
        # For u=V y, congruence in scaled curvature coordinates gives exact pn.
        T=[[z*rat(tau*rl**7) for z in row] for row in pn]
        if face and rt>0:
            a=F(-data[2][eunit(3)].b,S)
            extra=max(F(0),a/rt-F(eta.a,S))
            # Additional normal quadratic is funded by the unused linear term.
            # u_t = (V Dp)[3,:] xi. Keep exact interval outer product.
            # Cap only for conditioning (may choose any smaller nonnegative amount).
            extra=min(extra,a/r)
            E=rat(extra)
            T=[[T[i][j]-E*P[3][i]*P[3][j] for j in range(4)] for i in range(4)]
        err=error(B);d=rat(mu+err)
        # Use upper endpoint of exact total error as diagonal subtraction.
        Dd=I.raw(d.b)
        good=all(ldlt(val(y),Dd,T) for y in product(*B))
        if good:ok+=1;emax=max(emax,err);continue
        if n>=limit or depth>=22:
            print('FAIL budget/depth',n,'depth',depth,'vertices',len(cache),'pending',len(stack),'accepted',ok,'skipped',skip,'tail',float(tail),flush=True)
            return None
        # Split longest normalized side; tie-break deterministic.
        k=max(range(4),key=lambda i:(B[i][1]-B[i][0])/bounds[i]);l,h=B[k];m=(l+h)/2
        Q=list(B);Q[k]=(l,m);R=list(B);R[k]=(m,h)
        stack.append((tuple(R),depth+1));stack.append((tuple(Q),depth+1))
    print('PASS','aligned' if face else 'separated','rho',float(r),'cells',n,'accepted',ok,'disjoint',skip,'depth',depthmax,'vertices',len(cache),'max interpolation',float(emax),'tail',float(tail),'growth',float(growth),flush=True)
    return {'rho':[r.numerator,r.denominator],'model_scale':[model_scale.numerator,model_scale.denominator],'V':[[[z.a,z.b] for z in row] for row in V],
            'Dp':[[[z.a,z.b] for z in row] for row in Dp],
            'normal_shift_numerator':eta.a,'remainder':[tau.numerator,tau.denominator],
            'B_lower':[b.numerator,b.denominator],'det_growth':[growth.numerator,growth.denominator],
            'cells':n,'accepted':ok,'disjoint':skip,'depth':depthmax,'vertices':len(cache),
            'mu':[mu.numerator,mu.denominator],'max_interpolation':[emax.numerator,emax.denominator]}
if __name__=='__main__':
    def run(face):
        name='aligned' if face else 'separated';data=extended8(face);replay(face,data)
        # Try widest feasible radius first. Bound caps/depth are failure criteria, not counterexamples.
        for r in ([F(5,8),F(1,2),F(7,16),F(3,8),F(5,16)] if face else [F(1),F(7,8),F(3,4),F(5,8),F(1,2)]):
            print(name,'degree8 rho',float(r),'entry/poly remainder',float(rem8(data,r)[0]),flush=True)
            if corner8(data[0],data[1],r)<=0:continue
            C=proof(face,r,data,limit=800,model_scale=R8)
            if C:
                Path('cone3070_'+name+'_certificate.json').write_text(json.dumps(C,indent=2)+'\n');return
        raise RuntimeError('no degree8 proof')
    with ThreadPoolExecutor(2) as pool:list(pool.map(run,[True,False]))
