"""Exact tangent axis Gram: spectral (rather than trace) bound on angular first moment.
Each entry is Frobenius inner product between simultaneous rotation derivatives."""
import sympy as S
import numpy as np
from math import ceil,sqrt
from cone2932_direct_moment import *
from cone2935_full_quotient import tracepoly
from cone2933_moment_bernstein import prove,polynumer
from cone2858_bernstein_gain import cover
def upper_poly(p):
    r=S.Rational(1414213562373095,10**15);delta=S.Rational(1,10**14)
    assert (r-delta)**2<2<(r+delta)**2
    coeffs=p.coeffs()
    assert all(S.simplify(c-S.expand(c).coeff(S.sqrt(2))*S.sqrt(2)).is_Rational for c in coeffs)
    err=sum(abs(S.expand(c).coeff(S.sqrt(2)))*delta for c in coeffs)
    return S.Poly(S.expand(p.as_expr().subs(S.sqrt(2),r)),*ks)+S.Poly(err,*ks)
def positive_poly(p):
    # lower rational polynomial, strictly positive if Bernstein certificate passes
    return -upper_poly(-p)
if __name__=='__main__':
    f0,f1=moments();f=f1-12*f0;n=f.degree(D);W=gram(n)
    rows=[row(S.Poly(f.as_expr(),D).coeff_monomial(D**j)) for j in range(n+1)]
    Ls=[[angular(r,j) for r in rows] for j in range(3)]
    diag=[tracepoly(L,W) for L in Ls];local=S.zeros(3)
    for i in range(3):
        local[i,i]=diag[i].as_expr()
        for j in range(i+1,3):
            cross=(tracepoly([a+b for a,b in zip(Ls[i],Ls[j])],W)-diag[i]-diag[j])/2
            local[i,j]=local[j,i]=cross.as_expr() if isinstance(cross,S.Poly) else cross
    print('local derivative Gram complete',flush=True)
    h=S.sqrt(2)/2
    Rs=[S.eye(3)[:,[j,(j+1)%3,(j+2)%3]] for j in range(3)]+[S.Matrix([[1,0,0],[0,h,-h],[0,h,h]])]
    AA=sum((R*local.subs(dict(zip(ks,R.T*k)),simultaneous=True)*R.T for R in Rs),S.zeros(3))/3
    AA=AA.applyfunc(lambda f:reduce(f).as_expr())
    # Tangent restriction B=P AA P; rank<=2, real PSD. trace with projected axis.
    PP=S.eye(3)-k*k.T
    BB=(PP*AA*PP).applyfunc(lambda f:reduce(f).as_expr())
    print('stack tangent Gram complete',flush=True)
    rng=np.random.default_rng(2952);v=rng.normal(size=(30000,3));v/=np.linalg.norm(v,axis=1)[:,None]
    fn=S.lambdify(ks,BB,'numpy',cse=True)
    mats=np.moveaxis(np.asarray(fn(*v.T),float),-1,0)
    vals=np.linalg.eigvalsh(mats)[:,-1];m=float(np.max(vals));Dmax=S.Rational(ceil(sqrt(m)*21)+1,20)
    print('sample lower max tangent axis operator',sqrt(m),'proposed strict upper',Dmax,flush=True)
    # Trace / determinant condition for both tangent eigenvalues < Dmax².
    tr=reduce(S.trace(BB));pp=[]
    # use principal-minor sum, faster than expanding full tr(BB²).
    e2=reduce(sum(BB[i,i]*BB[j,j]-BB[i,j]**2 for i in range(3) for j in range(i+1,3)))
    L=Dmax**2
    pp=[positive_poly(S.Poly(2*L,*ks)-tr),positive_poly(S.Poly(L*L,*ks)-L*tr+e2)]
    for south in (False,True):
        ps=[polynumer(p,south)[0].clear_denoms()[1] for p in pp]
        print('axis Gram trace/det certificate',south,cover(ps),flush=True)
    print('uniform strict full-stack tangent axis Frobenius derivative operator bound',Dmax)
