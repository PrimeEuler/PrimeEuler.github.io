"""Sharper exact full-stack first-moment bounds: use tangent-axis rotations only."""
import sympy as S
import numpy as np
from math import sqrt,ceil
from cone2932_direct_moment import *
from cone2935_full_quotient import tracepoly
from cone2933_moment_bernstein import prove
def stack(p):
    # same cyclic and x-rolled planes, full quotient /sqrt3.
    rr=S.sqrt(2)/2
    R=[S.eye(3)[:,[i,(i+1)%3,(i+2)%3]] for i in range(3)]+[S.Matrix([[1,0,0],[0,rr,-rr],[0,rr,rr]])]
    out=S.expand(sum(p.as_expr().subs(dict(zip(ks,Ri.T*k)),simultaneous=True) for Ri in R)/3)
    pp=reduce(out);r=S.Rational(1414213562373095,10**15);delta=S.Rational(1,10**14)
    assert (r-delta)**2<2<(r+delta)**2
    q=S.Poly(S.expand(pp.as_expr().subs(S.sqrt(2),r)),*ks)
    # Each monomial <=1 on sphere, so rational upper polynomial with uniform coefficient slack.
    err=sum(abs(S.expand(c).coeff(S.sqrt(2)))*delta for c in pp.coeffs())
    assert all(S.simplify(c-S.expand(c).coeff(S.sqrt(2))*S.sqrt(2)).is_Rational for c in pp.coeffs())
    print('sqrt2 replacement uniform slack',float(err),flush=True)
    return q+S.Poly(err,*ks)
if __name__=='__main__':
    f0,f1=moments();f=f1-12*f0;n=f.degree(D);W=gram(n)
    rows=[row(S.Poly(f.as_expr(),D).coeff_monomial(D**j)) for j in range(n+1)]
    val=tracepoly(rows,W);Ls=[[angular(r,j) for r in rows] for j in range(3)]
    allrot=reduce(sum(tracepoly(L,W).as_expr() for L in Ls))
    axial=tracepoly([sum((ks[j]*Ls[j][i] for j in range(3)),S.zeros(1,5)) for i in range(n+1)],W)
    # Rotation about k changes TT plus/cross basis by twice angle, exactly.
    assert axial==4*val
    tang=allrot-axial
    rng=np.random.default_rng(2940);kv=rng.normal(size=(100000,3));kv/=np.linalg.norm(kv,axis=1)[:,None]
    for p in (stack(val),stack(tang)):
        fn=S.lambdify(ks,p.as_expr(),'numpy',cse=True);mx=float(np.max(fn(*kv.T)))
        M=S.Rational(ceil(sqrt(mx)*21)+1,20)
        print('sample lower estimate of max',sqrt(mx),'proposed upper',M,flush=True);prove(p,M)
