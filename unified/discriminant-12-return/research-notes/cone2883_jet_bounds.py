"""Exact rational odd contrast norms and first corrections of scaled jet.
B=12 cubic-fit q^2 (or quadratic fit for smaller dual norm),
J=96 i/omega cubic-fit q^3. At omega=0, B=H5,J=(1+x)H5."""
import sympy as s
from fractions import Fraction as F
from cone2881_phase_moments import moment,segment_polys,D,x,y,z,e
from cone2873_first_moment import ceil_sqrt
def contrast(degree,order):
    q=list(range(2,8));W=s.diag(*[s.Rational(2*d,2+(11-d)**2+(d+1)**2) for d in q])
    V=s.Matrix([[d**j for j in range(degree+1)] for d in q])
    a=((V.T*W*V).inv()*V.T*W)[order,:]
    assert a*V==s.eye(degree+1)[order,:]
    return q,W,a
def apply(poly,q,a):
    dmap={j:sum(c*s.Integer(t)**j for c,t in zip(a,q)) for j in range((poly.degree(D)+1)//2)}
    dic={}
    for (j,*m),c in poly.terms():
        if j%2:
            m=tuple(m);dic[m]=dic.get(m,0)+c*dmap[(j-1)//2]
    return s.Poly.from_dict(dic,(x,y,z,*e))
def bounds(poly):
    blocks={}
    for m,c in poly.terms():
        k=m[:3];ee=m[3:];assert sum(ee)==1
        blocks.setdefault(k,[0]*5)[ee.index(1)]+=c
    le=lk=0
    for m,v in blocks.items():
        r=ceil_sqrt(sum(t*t for t in v));le+=r;lk+=sum(m)*r
    # sqrt3 stack of unweighted 3 cyclic planes; upper bound sqrt3<2.
    return 2*le,2*lk
def calculate():
    seg=segment_polys();f0=moment(0,seg);f1=moment(1,seg);f2=moment(2,seg)
    _,_,aB=contrast(2,2);q,W,aJ=contrast(3,3)
    b0=12*apply(f0,q,aB);j0=96*apply(f1,q,aJ)
    assert (j0-b0*s.Poly(1+x,x,y,z,*e)).is_zero
    b1=12*apply(f1,q,aB);j1=48*apply(f2,q,aJ)
    be,bk=bounds(b1);je,jk=bounds(j1)
    re,rk=bounds(j1-b1*s.Poly(1+x,x,y,z,*e))
    print("direct marker first residual E,k",re,rk,flush=True)
    # dual norm from sqrt3 stacking convention of full weighted transfer.
    bn=ceil_sqrt(3*12**2*(aB*W.inv()*aB.T)[0],1)
    jn=ceil_sqrt(3*96**2*(aJ*W.inv()*aJ.T)[0],1)
    # B remainder after first order: centered G2876 RE=7776,RK=24624.
    # J remainder after second order /omega: re3=48*6^3/6+72*6^2/2,
    # rk3=60*6^3/6+48*6^2/2*6+144*6^2/2+72*6*6.
    re3=3024;rk3=12528
    assert re3==48*6**3//6+72*6**2//2
    assert rk3==60*6**3//6+48*6**2//2*6+144*6**2//2+72*6*6
    print('B first moment Lipschitz E,k',be,bk,'J first correction E,k',je,jk,flush=True)
    print('dual operator upper B,J*omega',bn,jn,flush=True)
    print('B quadratic remainder E,k',bn*7776,bn*24624,'J quadratic remainder E,k',jn*6*re3,jn*6*rk3,flush=True)
    return tuple(map(F,(be,bk,je,jk,bn*7776,bn*24624,jn*6*re3,jn*6*rk3,re,rk)))
if __name__=='__main__':calculate()
