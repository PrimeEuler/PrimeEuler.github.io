import sympy as s
import numpy as np
n,m,k,l=s.symbols('n m k l',real=True)
a,b,c,d=n+k,n-k,m+l,m-l
C=s.Matrix([a+b-c-d,a-b+c-d,a-b-c+d])
assert C==s.Matrix([2*n-2*m,2*k+2*l,2*k-2*l])
p,q,t=s.symbols('p q t',real=True)
H=s.Matrix([[0,t,q],[t,0,p],[q,p,0]])
assert s.expand(H.det()-2*p*q*t)==0
assert s.expand(s.trace(H*H)-2*(p*p+q*q+t*t))==0
assert s.factor(H.subs(p,0).charpoly().as_expr())==s.factor(s.Symbol('lambda')*(s.Symbol('lambda')**2-q*q-t*t))
assert s.expand((a*b-c*d).subs(m,n)-(l*l-k*k))==0
count=0
for N in range(1,65):
 for K in range(-N+1,N):
  for L in [0,K,-K]:
   vals=np.array([0,2*(K+L),2*(K-L)],float)
   p0,q0,t0=vals
   mat=np.array([[0,t0,q0],[t0,0,p0],[q0,p0,0]])/16
   e=np.linalg.eigvalsh(mat)
   assert abs(e[1])<1e-12 and abs(e[0]+e[2])<1e-12
   count+=1
v=np.array([2.,2.,3.]); p0,q0,t0=v
M=np.array([[0,t0,q0],[t0,0,p0],[q0,p0,0]])/16
print('UI contrasts',v,'eigenvalues',np.linalg.eigvalsh(M),'shape',3*np.sqrt(3)*np.prod(v)/np.linalg.norm(v)**3)
print('5 symbolic assertions;',count,'equal-shell controls')
