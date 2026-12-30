"""Degree-six certificate refinement using componentwise frame bounds and
one-sided normal-linear budget. Select radius with an explicit residual <.95.
For aligned p1=l*u_t, add eta*u_t^2 to the quadratic, paid by p1 for t<=1.
"""
from cone3050_curvature_pair_allocation6 import *
def raw(face):
    H,tails=read(face);p={e:z.r for e,z in H[4,4].items()};tail=F(tails[4,4][0],S)
    for e in [zero]+[eunit(i) for i in range(3 if face else 4)]:
        a=p.pop(e);assert a.a<=0<=a.b
    if face:assert p[eunit(3)].b<0
    return H,tails,p,tail
def certify(face,r,normal_frac,data):
    H,tails,p0,tail=data;p=p0.copy()
    eta=I()
    if face:
        # Use only downward rounded exact dyadic normal budget.
        a=F(-p[eunit(3)].b,S);eta0=a*normal_frac/r
        eta=I.raw((eta0*S).__floor__());assert F(eta.a,S)*r<=a
        e=(0,0,0,2);p[e]=p.get(e,I())+eta
    Q=qmat(p);eig,U=mp.eigsy(midpoint(Q[zero]))
    if min(eig)<=0:return None
    V=[[point(U[i,j]) for j in range(4)] for i in range(4)]
    W=tr(V);E=[[I(int(i==j))-z for j,z in enumerate(row)] for i,row in enumerate(matmul(W,V))]
    err=rows(E);assert err<1
    invnorm=rows(W)/(1-err)
    # Exact Neumann bound row by row.
    ynorm=[sum(ab(z) for z in W[i])+sum(ab(z) for z in E[i])*invnorm for i in range(4)]
    vv=matmul(W,V);p2=substitute(p,V);Q=alloc(p2,eig)
    # Reconstruct all quadratic-allocation coeffs to verify inclusion.
    rebuilt={}
    for e,A in Q.items():
        for i in range(4):
            for j in range(4):
                f=list(e);f[i]+=1;f[j]+=1;f=tuple(f)
                rebuilt[f]=rebuilt.get(f,I())+A[i][j]
    assert set(rebuilt)==set(p2)
    assert all(rebuilt[e].a<=p2[e].a and p2[e].b<=rebuilt[e].b for e in p2)
    Dp=[[point(1/mp.sqrt(eig[i])) if i==j else I() for j in range(4)] for i in range(4)]
    C={e:matmul(Dp,matmul(A,Dp)) for e,A in Q.items()};pn=matmul(Dp,matmul(vv,Dp))
    errors=[F(0) for i in range(4)]
    for e,A in C.items():
        f=r**sum(e)
        for y,k in zip(ynorm,e):f*=y**k
        for i in range(4):
            for j in range(4):
                z=A[i][j]-int(e==zero and i==j)
                errors[i]+=ab(z)*f
    for i in range(4):errors[i]+=tail*r**(D-1)*sum(ab(z) for z in pn[i])
    em=max(errors);b=corner_lower(H,tails,r)
    if em>=F(95,100) or b<=0:return em,None
    P=matmul(V,Dp);m=(1-em)/sum(ab(z)**2 for row in P for z in row)/scale**2
    return em,{
        'rho':[r.numerator,r.denominator],'V':[[[z.a,z.b] for z in row] for row in V],
        'Dp':[[[z.a,z.b] for z in row] for row in Dp],
        'normal_shift_numerator':eta.a,'normal_budget':[normal_frac.numerator,normal_frac.denominator],
        'row_bounds':[[x.numerator,x.denominator] for x in errors],'B_lower':[b.numerator,b.denominator],
        'det_growth':[m.numerator,m.denominator]}
def run(face):
    name='aligned' if face else 'separated';data=raw(face)
    best=None
    # Adaptive dyadic samples; no assumption of monotonicity of proposed frame or shift.
    for k in range(16,3,-1):
        r=F(k,16)
        candidates=[]
        for f in ([F(0),F(1,4),F(1,2),F(3,4),F(1)] if face else [F(0)]):
            out=certify(face,r,f,data)
            if out is None:continue
            em,C=out
            print(name,'rho',float(r),'normal budget fraction',float(f),'residual',float(em),'PASS',bool(C),flush=True)
            if C:candidates.append((em,C))
        if candidates:
            best=min(candidates,key=lambda x:x[0]);break
    if best is None:raise RuntimeError('no certificate')
    em,C=best
    Path('cone3052_'+name+'_certificate.json').write_text(json.dumps(C,indent=2)+'\n')
    print(name,'selected rho',float(F(*C['rho'])),'radius',float(F(*C['rho'])*scale),'residual',float(em),'shift numerator',C['normal_shift_numerator'],flush=True)
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:list(pool.map(run,[True,False]))
