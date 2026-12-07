import sympy as s
from sympy.physics.wigner import clebsch_gordan as cg
import numpy as np
Ls=[0,2,4,6]
for L in Ls:
 assert s.simplify(cg(L,L,0,0,0,0)*s.sqrt(2*L+1))==1
Q=s.Matrix([[s.simplify(sum(cg(3,3,K,a,-a,0)*cg(3,3,L,a,-a,0)*(2*a*a-8) for a in range(-3,4))) for L in Ls] for K in Ls])
assert Q==Q.T
assert [s.simplify(Q[i,i+1]**2) for i in range(3)]==[48,s.Rational(1056,49),s.Rational(600,121)]
assert Q.diagonal()==s.Matrix([[0,s.Rational(22,7),-s.Rational(60,77),-s.Rational(70,11)]])
E=s.diag(90,s.Rational(57,2),-45,s.Rational(75,2)); K=s.diag(*[L*(L+1) for L in Ls]); a=s.symbols('a',real=True)
for i in range(3): print('crossing',s.solve(E[i,i]+a*K[i,i]-E[i+1,i+1]-a*K[i+1,i+1],a))
assert s.solve(E[0,0]-E[3,3]-42*a,a)==[s.Rational(5,4)]
n=s.Matrix([s.sqrt(s.Rational(2,3)),0,1/s.sqrt(3)]); N=(3*n*n.T-s.eye(3))/2
assert N[2,2]==0 and N[0,2]==1/s.sqrt(2)
H=np.array(E+s.Rational(5,4)*K+Q,float); w,V=np.linalg.eigh(H); t=np.linspace(0,100,20001); psi=V@(V[0,:].conj()[:,None]*np.exp(-1j*w[:,None]*t)); prob=abs(psi)**2
assert np.max(abs(prob.sum(axis=0)-1))<1e-12
print(Q); print('sampled L6 peak',prob[3].max(),'norm residual',np.max(abs(prob.sum(axis=0)-1)))
print('PASS')
