"""Direct scalar sign on rotated boxes outside an already-certified moving collar.
No requirement that the chosen Q(y) be PD off the direction y.
Root-centered determinant polynomial coefficients, exact normal linear sign,
analytic tail, old collar inclusion, exact dyadic recursive partition.
"""
from cone3065_localized_hat_psd import *
from math import prod
def scalar_proof(face,r,data,model_scale,old_radius,old_growth,degree=6,
                 remfun=rem,cornerfun=corner_lower,limit=2000):
    H,tails,p,*_=data;tau,*_=remfun(data,r);b=cornerfun(H,tails,r)
    if b<=0:return None
    # Use eigencoordinates of raw quadratic. Keep aligned p1 * u_t separate,
    # taking the certified positive lower bound over actual feasible u_t.
    eig,U=mp.eigsy(midpoint(qmat(p)[zero]));assert min(eig)>0
    V=[[point(U[i,j]) for j in range(4)] for i in range(4)]
    W=tr(V);E=[[I(int(i==j))-z for j,z in enumerate(row)] for i,row in enumerate(matmul(W,V))]
    er=rows(E);assert er<1
    invnorm=rows(W)/(1-er)
    ynorm=[sum(ab(z) for z in W[i])+sum(ab(z) for z in E[i])*invnorm for i in range(4)]
    p2=substitute(p,V) # excludes linear and constant by design
    bounds=[F((y*r*2**20).__ceil__(),2**20) for y in ynorm]
    root=tuple((-h,h) for h in bounds)
    old=old_radius/model_scale
    # Fixed required growth at least 1/256 of old (can choose weaker positive
    # global coefficient); compare each box against local upper ||u||^2.
    req=old_growth/256
    # Exact interval power, monotonicity including even powers straddling zero.
    def pow_range(l,h,n):
        if n==0:return I(1)
        a,b=l**n,h**n
        if n%2==0 and l<=0<=h:return I.raw(0,rat(max(a,b)).b)
        return I.raw(rat(min(a,b)).a,rat(max(a,b)).b)
    terms=sorted(p2.items())
    def scalar_lower(B):
        pw=[[pow_range(l,h,n) for n in range(degree+1)] for l,h in B]
        z=I()
        for e,c in terms:
            t=c
            for j,n in enumerate(e):
                if n:t=t*pw[j][n]
            z+=t
        return F(z.a,S)
    def phys(B):
        Y=[I.raw(rat(l).a,rat(h).b) for l,h in B];box=[]
        for j in range(4):
            U=sum((V[j][i]*Y[i] for i in range(4)),I())
            l=-r;h=F(0) if face and j==3 else r
            lo=max(l,F(U.a,S));hi=min(h,F(U.b,S))
            if lo>hi:return None
            box.append((lo,hi))
        return box
    stack=[(root,0)];n=skip=inner=ok=depthmax=0;minmargin=None
    while stack:
        B,depth=stack.pop();n+=1;depthmax=max(depthmax,depth)
        u=phys(B)
        if u is None:skip+=1;continue
        a=[max(abs(l),abs(h)) for l,h in u];rl=max(a)
        if rl<=old:inner+=1;continue
        low=scalar_lower(B)
        if face:low+=F(-p[eunit(3)].b,S)*max(F(0),-u[3][1])
        lower=low-tau*rl**(degree+1)-req*model_scale**2*sum(v*v for v in a)
        if lower>0:
            ok+=1;minmargin=lower if minmargin is None else min(minmargin,lower);continue
        if n>=limit or depth>=32:
            print('FAIL scalar', 'aligned' if face else 'separated','rho',float(r),'nodes',n,'depth',depth,'pending',len(stack),'accepted',ok,'old',inner,'disjoint',skip,'rl',float(rl),'low',float(low),'tail',float(tau*rl**(degree+1)),flush=True)
            return None
        # Longest relative width, biased toward stiff directions where
        # the local interval variation is largest (proposal only).
        # First simple balanced split to guarantee diameter contraction.
        k=max(range(4),key=lambda j:(B[j][1]-B[j][0])/bounds[j])
        l,h=B[k];m=(l+h)/2;L=list(B);R=list(B);L[k]=(l,m);R[k]=(m,h)
        stack.append((tuple(R),depth+1));stack.append((tuple(L),depth+1))
    print('PASS scalar','aligned' if face else 'separated','rho',float(r),'nodes',n,'accepted',ok,'old',inner,'disjoint',skip,'depth',depthmax,'growth',float(req),'minmargin',float(minmargin) if minmargin is not None else None,flush=True)
    return {'rho':[r.numerator,r.denominator],'model_scale':[model_scale.numerator,model_scale.denominator],
            'source_old_radius':[old_radius.numerator,old_radius.denominator],
            'V':[[[z.a,z.b] for z in row] for row in V],
            'remainder':[tau.numerator,tau.denominator],'B_lower':[b.numerator,b.denominator],
            'det_growth':[req.numerator,req.denominator],
            'cells':n,'accepted':ok,'inner':inner,'disjoint':skip,'depth':depthmax}
if __name__=='__main__':
    face=True;name='aligned';C=json.loads(Path('cone3065_'+name+'_certificate.json').read_text())
    old=F(*C['rho'])*F(*C['model_scale']);growth=F(*C['det_growth'])
    data=extended(face,'cone3061','cone3061')
    for r in [F(3,4),F(11,16)]:
        out=scalar_proof(face,r,data,F(1,64),old,growth,limit=6000)
        if out:
            Path('cone3071_'+name+'_certificate.json').write_text(json.dumps(out,indent=2)+'\n');break
