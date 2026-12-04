import sympy as s
import numpy as np
from itertools import permutations
u,v=s.symbols('u v',positive=True)
V=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/s.sqrt(3)
assert V.T*V==4*s.eye(3)/3
assert V.T*s.ones(4,1)==s.zeros(3,1)
a,b,c,d=s.symbols('a b c d',positive=True)
H=3*V.T*s.diag(a,b,c,d)*V/16
Q=H-s.trace(H)*s.eye(3)/3
assert Q==s.Matrix([[0,a-b-c+d,a-b+c-d],[a-b-c+d,0,a+b-c-d],[a-b+c-d,a+b-c-d,0]])/16
q=Q.subs({a:u,b:v,c:u,d:v})
assert s.factor(q.charpoly().as_expr())==s.factor(s.Symbol('lambda')*(s.Symbol('lambda')**2-(u-v)**2/64))
q=Q.subs({a:u,b:v,c:v,d:v})
assert s.factor(q.charpoly().as_expr())==s.factor((s.Symbol('lambda')-(u-v)/8)*(s.Symbol('lambda')+(u-v)/16)**2)
# spin-2 quadrupole contraction with arbitrary rotated shape tensor
l=2; ms=np.arange(-l,l+1); Jp=np.zeros((5,5),complex)
for i,m in enumerate(ms[:-1]): Jp[i+1,i]=np.sqrt((l-m)*(l+m+1))
J=[(Jp+Jp.T)/2,(Jp-Jp.T)/(2j),np.diag(ms)]
Qspin=np.array([[(j@k+k@j)/2-(l*(l+1)/3)*np.eye(5)*(i==a) for a,k in enumerate(J)] for i,j in enumerate(J)])
contract=lambda M:np.einsum('ij,ijab->ab',M,Qspin)
axis=contract(np.diag([-1,-1,2])); shear=contract(np.diag([1,-1,0]))
assert np.allclose(axis,np.diag(3*ms**2-6))
assert np.allclose(shear,(Jp@Jp+Jp.T@Jp.T)/2)
# The quarter interlay label is scalar under tetrahedral permutations; no nonzero invariant STF tensor.
W=np.array(V,float); avg=np.zeros((3,3)); A=np.array(Q.subs({a:4,b:1,c:2,d:3}),float)
for p in permutations(range(4)):
 R=.75*W.T@W[list(p)]; assert np.allclose(R.T@R,np.eye(3)); avg+=R.T@A@R/24
assert np.max(abs(avg))<1e-14
print('five exact tetrahedral assertions; 24 permutation controls; two spin-2 contraction checks')
print('axis spectrum',np.linalg.eigvalsh(axis)); print('shear spectrum',np.linalg.eigvalsh(shear));print('group averaged STF residual',np.max(abs(avg)))
