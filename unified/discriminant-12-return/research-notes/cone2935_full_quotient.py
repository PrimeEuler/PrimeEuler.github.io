"""Exact full whitened, nuisance-projected first-moment bounds, no compression."""
from cone2932_direct_moment import *
from cone2933_moment_bernstein import prove
import numpy as np
def tracepoly(rows,W):
    # exact squared Frobenius TT operator norm over all ray quotient outputs:
    # trace(W R G R^T).
    # Sum projected coefficient cross-terms before spherical reduction.
    M=S.Matrix.vstack(*rows)
    N=M.T*W*M
    return reduce(sum(S.expand(N[i,j])*G[i,j] for i in range(5) for j in range(5)))
if __name__=='__main__':
    f0,f1=moments();f=f1-12*f0;n=f.degree(D);W=gram(n)
    rows=[row(S.Poly(f.as_expr(),D).coeff_monomial(D**j)) for j in range(n+1)]
    # only degrees >=4 survive W
    assert W[:4,:]==S.zeros(4,n+1) and W[:,:4]==S.zeros(n+1,4)
    vals=tracepoly(rows,W)
    ders=reduce(sum(tracepoly([angular(r,j) for r in rows],W).as_expr() for j in range(3)))
    rng=np.random.default_rng(2935);k=rng.normal(size=(100000,3));k/=np.linalg.norm(k,axis=1)[:,None]
    from math import sqrt,ceil
    for p in (vals,ders):
        fn=S.lambdify(ks,p.as_expr(),'numpy',cse=True);mx=float(np.max(fn(*k.T)))
        # proposal rounded in 0.1 increments then proven as exact rational.
        M=S.Rational(ceil(sqrt(mx)*11)+1,10)
        print('sample lower estimate',sqrt(mx),'proposed strict upper',M,flush=True)
        prove(p,M)
