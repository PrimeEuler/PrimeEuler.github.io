"""Exact lower scalar determinant in sign orthants, adaptive tensor Bernstein.
All monomial coefficient choices are lower endpoints on the given sign orthant.
Integer lower Bernstein coefficients are restricted by directed-floor de Casteljau.
An old moving collar covers the center. No matrix positivity off the physical ray.
"""
from cone3069_degree8_remainder import *
from math import comb,lcm
from cone3094_local_cofactor import Local, W
import sys
from functools import lru_cache
from itertools import product
import numpy as np
DEG=12;DEN=1<<240
LC=lcm(*(comb(DEG,i) for i in range(DEG+1)))
BS=DEN*LC**4
def floor(f):return f.numerator//f.denominator
def ceil(f):return -floor(-f)
def power_to_bernstein(p,r,signs,growth):
    # x in [0,1]^4, physical normalized u_i=sign_i*r*x_i.
    # Include a small quadratic growth requirement before conversion.
    A=np.zeros((DEG+1,)*4,dtype=object)
    for e,v in p.items():
        sg=prod_sign(signs,e)
        low=F(v.a if sg==1 else -v.b,S)*r**sum(e)
        A[e]=floor(low*DEN)
    for j in range(4):
        e=tuple(2 if i==j else 0 for i in range(4))
        A[e]+=floor(-growth*R8**2*r**2*DEN)
    # Exact positive integer univariate Bernstein conversion; each axis
    # introduces LC into the common denominator.
    for j in range(4):
        X=np.moveaxis(A,j,0);Y=np.empty_like(X)
        for k in range(DEG+1):
            Y[k]=sum((X[a]*(LC*comb(k,a)//comb(DEG,a)) for a in range(k+1)),np.zeros_like(X[0]))
        A=np.moveaxis(Y,0,j)
    return A
def prod_sign(s,e):return (-1)**sum(n for n,q in zip(e,s) if q<0)
def split(A,j):
    # Directed lower de Casteljau subdivision at midpoint (integer floor).
    X=np.moveaxis(A,j,0).copy();L=np.empty_like(X);U=np.empty_like(X)
    L[0]=X[0];U[DEG]=X[DEG]
    for k in range(1,DEG+1):
        X=(X[:-1]+X[1:])//2
        L[k]=X[0];U[DEG-k]=X[-1]
    return np.moveaxis(L,0,j),np.moveaxis(U,0,j)
def proof(data,face,r,oldr,old_growth,limit=30000):
    H,t,p,*_=data;B=corner8(H,t,r)
    if B<=0:return
    bound=Local(data,anis="--anis" in sys.argv);tau=bound.base(r);growth=old_growth/16
    assert 0<oldr<r
    signs=[s+(-1,) for s in product((-1,1),repeat=3)] if face else list(product((-1,1),repeat=4))
    counts=[];min_gap=None
    for s in signs:
        A=power_to_bernstein(p,r,s,growth)
        stack=[(A,tuple((F(0),F(1)) for _ in range(4)),0)]
        n=ok=inner=dep=0
        while stack:
            A,X,d=stack.pop();n+=1;dep=max(dep,d)
            rl=r*max(h for l,h in X)
            if rl<=oldr:inner+=1;continue
            # True determinant tail starts at degree 9. Use scalar local
            # radius rather than a surrogate matrix norm.
            rw=r*max(h/w for (l,h),w in zip(X,W))
            tail=ceil(bound.actual(rl,rw)*BS)
            gap=int(A.min())-tail
            if gap<=0 and rw<=1:
                gap=max(gap,int(A.min())-ceil(bound.local(rl,rw,X,s,r)*BS))
            if gap>0:
                ok+=1;min_gap=gap if min_gap is None else min(min_gap,gap);continue
            if n>=limit or d>=48:
                print('FAIL Bernstein',s,'rho',float(r),'nodes',n,'accepted',ok,'inner',inner,'depth',d,'pending',len(stack),'gap',float(F(gap,BS)),'box',[[float(l),float(h)] for l,h in X],flush=True)
                return
            widths=[h-l for l,h in X];wmax=max(widths)
            # Numerical proposal not involved; exact variation of lower
            # coefficients along each eligible direction.
            j=max((j for j in range(4) if widths[j]>=wmax/8),key=lambda j:int(abs(np.diff(A,axis=j)).max()))
            L,U=split(A,j);l,h=X[j];m=(l+h)/2;XL=list(X);XR=list(X);XL[j]=(l,m);XR[j]=(m,h)
            stack.append((U,tuple(XR),d+1));stack.append((L,tuple(XL),d+1))
        assert n==2*(ok+inner)-1
        print('PASS Bernstein',s,'rho',float(r),'nodes',n,'accepted',ok,'inner',inner,'maxdepth',dep,flush=True)
        counts.append({'signs':list(s),'nodes':n,'accepted':ok,'inner':inner,'depth':dep})
    print('FULL PASS Bernstein','rho',float(r),'nodes',sum(z['nodes'] for z in counts),'growth',float(growth),'minimum margin',float(F(min_gap,BS)),flush=True)
    return {'rho':[r.numerator,r.denominator],'model_scale':[R8.numerator,R8.denominator],
            'anisotropic': '--anis' in sys.argv,'old_radius':[oldr.numerator,oldr.denominator],'old_growth':[old_growth.numerator,old_growth.denominator],
            'B_lower':[B.numerator,B.denominator],'det_growth':[growth.numerator,growth.denominator],
            'remainder':[tau.numerator,tau.denominator],'orthants':counts,'min_margin':[min_gap,BS]}
if __name__=='__main__':
    from itertools import product
    data=extended8(True); H,t,p,old,high,ptail=data
    for line in Path('cone3069_aligned_det.txt').read_text().splitlines():
        i,j,k,*z=line.split();k=int(k)
        if k>=0 and sum(M12[k])>8:p[M12[k]]=ri(*z[:2])
    C=json.loads(Path('cone3089_aligned_certificate.json').read_text())
    old=F(*C['rho']);g=F(*C['det_growth'])
    for r in [F(1),F(31,32),F(123,128)]:
        print('trial scalar Bernstein',float(r),flush=True)
        z=proof(data,True,r,old,g,limit=3000)
        if z:
            Path('cone3094_aligned_certificate.json').write_text(json.dumps(z,indent=2)+'\n');break
