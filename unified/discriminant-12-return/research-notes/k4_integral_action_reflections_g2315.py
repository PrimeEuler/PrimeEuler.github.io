import sympy as s
import numpy as np
K=s.symbols('K', integer=True)
A=s.Matrix([[0,1],[1,0]])
B=s.Matrix([[-1,K],[0,1]])
C=B*A
assert A*A==B*B==s.eye(2)
assert A.det()==B.det()==-1 and C.det()==1 and s.trace(C)==K
Q=s.Matrix([[2,-K],[-K,2]])
assert A.T*Q*A==B.T*Q*B==Q
assert Q.det()==4-K*K
print('general doubled form',Q)
# actual archived bases, primitive polynomial Q(a,b)=A*a²+B*a*b+C*b²
for label,g,a,H in [('D5',s.Matrix([[2,1],[1,1]]),s.Matrix([[1,0],[-1,-1]]),s.Matrix([[1,-s.Rational(1,2)],[-s.Rational(1,2),-1]])),('D12',s.Matrix([[3,1],[2,1]]),s.Matrix([[1,0],[-2,-1]]),s.Matrix([[2,-1],[-1,-1]]))]:
 b=g*a
 assert a*a==b*b==s.eye(2) and a.det()==b.det()==-1 and b*a==g
 assert a.T*H*a==b.T*H*b==g.T*H*g==H
 disc=4*(H[0,1]**2-H[0,0]*H[1,1])
 assert disc==s.trace(g)**2-4
 print(label,'A',a,'B',b,'form',H,'disc',disc)
g=s.Matrix([[3,1],[2,1]])
assert s.trace(g*g)==14
# centered Cayley reciprocity on full return
Cay=(C-s.eye(2))*(C+s.eye(2)).inv(); H=C-K*s.eye(2)/2
assert (Cay*H-(K-2)*s.eye(2)/2).applyfunc(s.simplify)==s.zeros(2)
a=s.sqrt(3)+s.sqrt(2); h=(a+1)/(a-1)
assert s.simplify(h*h-2-s.sqrt(3))==0
print('selected alpha',a,'half',s.N(h,15),'full',s.N(h*h,15))
# fixed radius midpoint-grid velocity logarithm
for N in [2,4,11,101,1001,1000001]:
 q=(2*np.arange(N)+1)/N-1
 direct=np.mean(q*q/(1-q*q)); harmonic=np.sum(1/(2*np.arange(N)+1))-1
 assert abs(direct-harmonic)<1e-10
 asym=.5*np.log(N)+np.log(2)+.5*float(s.EulerGamma)-1+1/(48*N*N)
 print('velocity',N,direct,harmonic,asym,direct-asym)
print('ALL PASS')
