import sympy as s
import numpy as np
r=s.sqrt(3); lp=2+r; lm=2-r
G=s.Matrix([[3,1],[2,1]])
assert G.charpoly().as_expr()==s.Symbol('lambda')**2-4*s.Symbol('lambda')+1
p=[lp/6,s.Rational(1,3),lm/6]
assert s.simplify(sum(p)-1)==0
assert s.simplify(p[0]*p[2]-s.Rational(1,36))==0
assert s.simplify(p[0]/p[2]-lp**2)==0
assert s.simplify((p[0]-p[2])/2-1/s.sqrt(12))==0
# diagonal STF basis: signed difference and balanced middle
f=s.Matrix([1,0,-1])/s.sqrt(2); g=s.Matrix([-1,2,-1])/s.sqrt(6)
E=f.row_join(g); D=s.diag(1,0,-1); K=s.simplify(E.T*D*E)
assert K==s.Matrix([[0,-1/r],[-1/r,0]])
assert s.simplify((K*K)-s.eye(2)/3)==s.zeros(2)
# normalized real Pell boost in this basis is not unitary
B=s.Matrix([[2,r],[r,2]])
assert s.simplify(B-(2*s.eye(2)-3*K))==s.zeros(2)
assert B.det()==1 and B.T*B!=s.eye(2)
# shear phase family, reciprocal contrast energy
err=0.
for phi in np.linspace(0,2*np.pi,721):
 v=np.array([np.exp(1j*phi),1])/np.sqrt(2)
 k=np.array(K,float)
 err=max(err,abs(np.vdot(v,k@v)+np.cos(phi)/np.sqrt(3)))
assert err<1e-12
print('9 exact assertions; 721 phase checks; max residual',err)
print('population spectrum',p,'compressed contrast',K,'Pell boost',B)
