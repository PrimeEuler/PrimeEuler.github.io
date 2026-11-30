import sympy as s
from sympy import sqrt, I, eye, zeros, kronecker_product as kron
for N in range(1,9):
 j=s.Rational(N,2); d=N+1
 Z=s.diag(*[j-k for k in range(d)]); P=zeros(d)
 for k in range(1,d):P[k-1,k]=sqrt(k*(N-k+1))
 X=(P+P.T)/2; Y=(P-P.T)/(2*I)
 J=[kron(M,eye(d)) for M in (X,Y,Z)]; K=[kron(eye(d),M) for M in (X,Y,Z)]
 H=sum((a*b for a,b in zip(J,K)),zeros(d*d)); Az=J[2]-K[2]
 g=zeros(d*d,1)
 for k in range(d):g[k*d+N-k]=(-1)**k/sqrt(d)
 E=-j*(j+1); v=Az*g; w=4*j*(j+1)/3
 assert (H*g-E*g).applyfunc(s.simplify)==zeros(d*d,1)
 assert (H*v-(E+1)*v).applyfunc(s.simplify)==zeros(d*d,1)
 assert s.simplify((v.T*v)[0]-w)==0
 assert s.simplify((g.T*v)[0])==0
 print('j=',j,'gap/lam=1','strength=',w,'susceptibility*lam=',2*w,flush=True)
print('PASS 8 exact singlet and triplet response tests')
