"""Exact full second centered moment Frobenius and rotation bound."""
from cone3011_retarded_moments import load
from cone2940_tangent_moment import stack
from cone2932_direct_moment import *
from cone2935_full_quotient import tracepoly
from cone2933_moment_bernstein import prove
from math import ceil,sqrt
import numpy as np
if __name__=='__main__':
    f=load('cone3011_retarded_moments_n2.txt')[2];n=f.degree(D);W=gram(n)
    rows=[row(S.Poly(f.as_expr(),D).coeff_monomial(D**j)) for j in range(n+1)]
    val=tracepoly(rows,W);Ls=[[angular(r,j) for r in rows] for j in range(3)]
    allrot=reduce(sum(tracepoly(L,W).as_expr() for L in Ls))
    axial=tracepoly([sum((ks[j]*Ls[j][i] for j in range(3)),S.zeros(1,5)) for i in range(n+1)],W)
    assert axial==4*val
    tang=allrot-axial
    rng=np.random.default_rng(3016);kv=rng.normal(size=(30000,3));kv/=np.linalg.norm(kv,axis=1)[:,None]
    bounds=[]
    for p in (stack(val),stack(tang)):
        fn=S.lambdify(ks,p.as_expr(),'numpy',cse=True);mx=float(np.max(fn(*kv.T)))
        M=S.Integer(ceil(sqrt(mx)*1.10)+1);bounds.append(M)
        print('sample lower maximum',sqrt(mx),'proposed upper',M,flush=True);prove(p,M)
    print('certified second moment endpoint/rotation bounds',*bounds)
