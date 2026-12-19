"""Exact 4D Riemann splitting and angular cross-moment controls."""
import sympy as S
from itertools import product
from random import Random
rng=Random(2753)
eta=[-1,1,1,1];N=range(4);sp=range(1,4)
def stf(M):return M-S.eye(3)*S.trace(M)/3
def dot(A,B):return S.trace(A.T*B)
def curv(J):
    return {(a,b,c,d):S.Rational(J[b,c,a,d]+J[a,d,b,c]-J[b,d,a,c]-J[a,c,b,d],2) for a,b,c,d in product(N,repeat=4)}
def angular(A,B):
    total=0
    for v in product((-1,0,1),repeat=3):
        k=sum(x*x for x in v)
        if not k:continue
        w={1:S.Rational(1,21),2:S.Rational(4,105),3:S.Rational(9,280)}[k]
        v=S.Matrix(v)
        total+=w*(v.dot(A*v))*(v.dot(B*v))/k**2
    return S.simplify(total)
for _ in range(24):
    # independent integer symmetric metric Hessian jets (symmetric in both pairs)
    keys={(*sorted((a,b)),*sorted((c,d))) for a,b,c,d in product(N,repeat=4)}
    h={k:rng.randint(-5,5) for k in sorted(keys)}
    J={(a,b,c,d):h[(*sorted((a,b)),*sorted((c,d)))] for a,b,c,d in product(N,repeat=4)}
    R=curv(J)
    ric=S.Matrix(4,4,lambda b,d:sum(eta[a]*R[a,b,a,d] for a in N))
    P=stf(ric[1:,1:])
    B=stf(S.Matrix(3,3,lambda i,j:R[0,i+1,0,j+1]))
    W=B+P/2
    H=S.Matrix(3,3,lambda i,j:S.Rational(1,4)*sum(S.LeviCivita(i,k,l)*S.LeviCivita(j,m,n)*R[k+1,l+1,m+1,n+1] for k,l,m,n in product(range(3),repeat=4)))
    A=-stf(H)
    assert A==W+P/2 and B==W-P/2
    assert dot(A,B)==dot(W,W)-dot(P,P)/4
    assert angular(A,B)==S.Rational(2,15)*dot(A,B)
print('24 independent integer metric Hessian jets: exact electric/spatial double-dual split, signed product, 26-direction mixed moment PASS')
d,rho=S.symbols('D rho',real=True)
# Normalized Gram relation; no assumption of alignment of W and P.
assert S.expand((1+d*d+2*d*rho)*(1+d*d-2*d*rho))==S.expand((1+d*d)**2-4*d*d*rho*rho)
print('normalized cos(A,B) numerator 1-D^2; denominator sqrt((1+D^2)^2-4D^2 rho^2)')
