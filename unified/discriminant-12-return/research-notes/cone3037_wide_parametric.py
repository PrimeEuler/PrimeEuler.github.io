"""Parametric contraction around the already certified joint root.
Use mean-value bound from exact root bracket, not a new point residual."""
from cone3036_conditioned_schur import *
from cone2988_stationary_krawczyk import I,S,matmul,mv
from cone3030_parametric_branches import point,midpoint
import mpmath as mp
from fractions import Fraction as F
from decimal import Decimal
import json
def ratpoint(s):f=F(Decimal(s));return I.rat(f.numerator,f.denominator)
def loadT(face):
    path=Path('cone3036_transform_'+('aligned' if face else 'separated')+'.txt')
    T=[]
    for ln in path.read_text().splitlines():
        a,b,c,d=ln.split();x,y=ratpoint(a),ratpoint(c);assert a==b and c==d and x.a==x.b and y.a==y.b
        T.append(Z(x,y))
    T=[T[i:i+4] for i in range(0,16,4)];K=zmul(zadj(T),T)
    for k in range(1,5):
        a=detZ([r[:k] for r in K[:k]]);assert a.r.a>0 and a.i.a<=0<=a.i.b
    return T,K
def ev(q,w,face,T,K):
    n=len(q)-1;coords=q[:n]
    a=coords+[I(1),w] if face else coords+[w]
    F0,J,H,normal,slope,tail=branch(a,q[-1],T,K,list(range(n)))
    return F0,[r[:n]+[r[5]] for r in J],[r[4] for r in J],H,normal,slope
def getW(bits):
    if bits==0:
        c=F('0.00688403902631572');r=F(1,10**10)
        a,b=c-r,c+r
        return I.raw(I.rat(a.numerator,a.denominator).a,I.rat(b.numerator,b.denominator).b)
    r=S>>bits;return I.raw(cen[8]-r,cen[8]+r)
def solve(face):
    T,K=loadT(face);idx=[0,1,2,7] if face else [3,4,5,6,7];x=[cen[i] for i in idx];errs=[joint_err[i] for i in idx];w=cen[8]
    _,J,Jw,H,normal,slope=ev([I.raw(a) for a in x],I.raw(w),face,T,K)
    R0=mp.inverse(midpoint(J));R=[[point(R0[i,j]) for j in range(len(x))] for i in range(len(x))]
    v=mv(R,Jw)
    print('face',face,'coordinate frequency derivatives',*[-float(a.mid()) for a in v],flush=True)
    for bits in (0,34,36,38,40,42,44):
        W=getW(bits);wr=max(w-W.a,W.b-w);assert W.a<w-joint_err[8] and w+joint_err[8]<W.b
        for mult in (F(2),F(3),F(3,2)):
            rad=[max(4*e,(mult*max(z.absup(),(S//10**7 if i==len(x)-1 else S//10000))*wr/S).__ceil__()) for i,(z,e) in enumerate(zip(v,errs))]
            assert all(r>=e for r,e in zip(rad,errs))
            q=[I.raw(a-r,a+r) for a,r in zip(x,rad)]
            try:
                _,Jb,Jwb,Hb,nb,sb=ev(q,W,face,T,K)
                M=matmul(R,Jb);E=[[I(int(i==j))-z for j,z in enumerate(row)] for i,row in enumerate(M)]
                con=max(sum(F(E[i][j].absup()*rad[j],S*rad[i]) for j in range(len(x))) for i in range(len(x)))
                # F=0 at exact bracketed joint root. For each w, move root to fixed x0
                # and parameter to w; full rectangle contains the line segment. Thus
                # RF(x0,w) bounded by M times exact root error + R Jw times frequency offset.
                vv=mv(R,Jwb)
                disp=max(F(sum(M[i][j].absup()*errs[j] for j in range(len(x)))+vv[i].absup()*(wr+joint_err[8]),S*rad[i]) for i in range(len(x)))
                pd,pe=cong(Hb)
                ok=con+disp<1 and pd and (not face or nb.b<0)
                print('face',face,'slab bits',bits,'mult',float(mult),'radii',*[float(F(r,S)) for r in rad],'con',float(con),'disp',float(disp),'PD residual',float(pe),'normal',nb.show(),'slope',sb.show(),'pass',ok,flush=True)
                if ok:
                    return {'face':face,'bits':bits,'radii':rad,'frequency':[W.a,W.b],'slope':[sb.a,sb.b],'normal':[nb.a,nb.b]}
            except AssertionError:print('face',face,'slab bits',bits,'mult',float(mult),'inverse/positivity fail',flush=True)
    raise RuntimeError('no certificate')
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:a,b=list(pool.map(solve,[True,False]))
    lo=max(a['frequency'][0],b['frequency'][0]);hi=min(a['frequency'][1],b['frequency'][1]);assert lo<cen[8]-joint_err[8] and hi>cen[8]+joint_err[8]
    diff=I.raw(*a['slope'])-I.raw(*b['slope']);assert diff.a>0
    print('common frequency interval numerators / 2^160',lo,hi,'width',float(F(hi-lo,S)),'slope difference',diff.show(),flush=True)
    Path('cone3037_wide_parametric_boxes.json').write_text(json.dumps({'aligned':a,'separated':b,'common':[lo,hi]},indent=2)+'\n')
