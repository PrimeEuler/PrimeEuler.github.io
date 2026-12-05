import sympy as s
import numpy as np
k,kc,M=s.symbols('k kc M',positive=True)
H=s.Matrix([[k+kc,-kc],[-kc,k+kc]])/M
assert s.simplify(H*s.Matrix([1,1])-k/M*s.Matrix([1,1]))==s.zeros(2,1)
assert s.simplify(H*s.Matrix([1,-1])-(k+2*kc)/M*s.Matrix([1,-1]))==s.zeros(2,1)
phi=s.symbols('phi',real=True)
# relative phase between the two antiparallel magnetic basis kets
z=s.Matrix([1,s.exp(s.I*phi)])/s.sqrt(2)
S2=s.Matrix([[1,1],[1,1]])
W2=3*s.eye(2)-S2
assert s.simplify((z.conjugate().T*S2*z)[0].expand(complex=True)-1-s.cos(phi))==0
assert s.simplify((z.conjugate().T*W2*z)[0].expand(complex=True)-2+s.cos(phi))==0
# equal and opposite STF weights on two independent unit axes
n=s.Matrix([0,0,1]); m=s.Matrix([s.sin(phi),0,s.cos(phi)])
Q=n*n.T-m*m.T
assert s.trigsimp(s.trace(Q))==0 and s.simplify(Q.det())==0
assert s.trigsimp(s.trace(Q*Q)-2*s.sin(phi)**2)==0
assert Q.subs(phi,s.pi)==s.zeros(3)
assert Q.subs(phi,s.pi/2)==s.diag(-1,0,1)
# general unequal weights: determinant of STF sum
A,B=s.symbols('A B',real=True)
D=A*(n*n.T-s.eye(3)/3)-B*(m*m.T-s.eye(3)/3)
assert s.trigsimp(s.expand(D.det()-(A-B)*(2*(A-B)**2+9*A*B*s.sin(phi)**2)/27))==0
# check signed phase response for two same-inclination precessing unit vectors
# antipodal full vectors cancel, same-tilt transverse antiphase leaves mixed xz
c=s.sqrt(s.Rational(1,3)); t=s.sqrt(s.Rational(2,3))
n=s.Matrix([t,0,c]); m=s.Matrix([-t,0,c]); Q=n*n.T-m*m.T
assert Q==s.Matrix([[0,0,2*s.sqrt(2)/3],[0,0,0],[2*s.sqrt(2)/3,0,0]])
assert s.simplify(n.dot(m)+s.Rational(1,3))==0
err=0
for p in np.linspace(0,2*np.pi,721):
 v=np.array([np.sqrt(2/3),0,1/np.sqrt(3)]); w=np.array([np.sqrt(2/3)*np.cos(p),np.sqrt(2/3)*np.sin(p),1/np.sqrt(3)])
 q=np.outer(v,v)-np.outer(w,w); val=np.linalg.eigvalsh(q); d=np.dot(v,w); r=np.linalg.norm(np.cross(v,w));err=max(err,np.max(abs(val-[-r,0,r])))
assert err<1e-12
print('exact normal modes, spin phase, STF invariants and magic antiphase checks PASS')
print('721 phase controls, max eigenvalue residual',err)
print('magic antiphase Q=',Q,'dot=',n.dot(m))
