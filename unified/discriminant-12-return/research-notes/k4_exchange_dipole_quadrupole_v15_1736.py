import sympy as s
from sympy import sqrt, I, eye, zeros, kronecker_product as kron
for N in range(1,9):
 j=s.Rational(N,2); d=N+1; n=d
 Z=s.diag(*[j-k for k in range(d)]); P=zeros(d)
 for k in range(1,d): P[k-1,k]=sqrt(k*(N-k+1))
 X=(P+P.T)/2; Y=(P-P.T)/(2*I)
 J=[kron(M,eye(d)) for M in (X,Y,Z)]; K=[kron(eye(d),M) for M in (X,Y,Z)]
 H=sum((a*b for a,b in zip(J,K)),zeros(d*d)); A=[a-b for a,b in zip(J,K)]
 g=zeros(d*d,1)
 for k in range(d):g[k*d+N-k]=(-1)**k/sqrt(d)
 E=-j*(j+1); v=A[2]*g; Q=A[2]**2-sum((a*a for a in A),zeros(d*d))/3; w=Q*g
 W1=s.Rational(n*n-1,3); W2=s.Rational(4*(n*n-1)*(n*n-4),45)
 for vec,gap,strength in [(v,1,W1),(w,3,W2)]:
  assert (H*vec-(E+gap)*vec).applyfunc(s.simplify)==zeros(d*d,1)
  assert s.simplify((vec.conjugate().T*vec)[0]-strength)==0
  assert s.simplify((g.T*vec)[0])==0
 assert s.simplify((v.conjugate().T*w)[0])==0
 print(f'n={n} W1={W1} W2={W2} chiQ/chiD={W2/(3*W1)}',flush=True)
print('PASS 8 exact tensor spin representations, rank selection, strengths, orthogonality')
