import sympy as s
from sympy.physics.wigner import clebsch_gordan
j=3
for L in range(1,7):
 p=sum(clebsch_gordan(j,j,L,L-b,b,L)**2*(b*b-4) for b in range(-j,j+1) if abs(L-b)<=j)
 beta=s.simplify(p/(L*L-s.Rational(L*(L+1),3)))
 print(L,beta, 'aligned Qzz',p)
 for M in range(-L,L+1):
  val=sum(clebsch_gordan(j,j,L,M-b,b,M)**2*(b*b-4) for b in range(-j,j+1) if abs(M-b)<=j)
  assert s.simplify(val-beta*(M*M-s.Rational(L*(L+1),3)))==0
 # compare analytic formula
 C=L*(L+1)
 assert beta==s.Rational(3*C-3-48,2*(4*C-3))
print('PASS 48 exact magnetic-state checks')
import numpy as np
C=12
for L in range(1,7):
 beta=s.Rational(3*L*(L+1)-3-4*C,2*(4*L*(L+1)-3))
 m=np.arange(-L,L+1); P=np.diag(np.sqrt(L*(L+1)-m[:-1]*(m[:-1]+1)),-1); X=(P+P.T)/2; Z=np.diag(m)
 upper=abs(float(beta))*max(np.linalg.eigvalsh(Z@Z-X@X))/2
 print('unconstrained upper',L,upper,'aligned',float(beta)*L*(2*L-1)/3)
# exact feasible L6 mixed state: mix stretched z and stretched x states equally? pure shear via z and y mix
# use stretched z (Q=(-5/2,-5/2,5)), and m=0 z (Q=(35/22,35/22,-35/11)? actual beta*14=35/11)
# alternatively stretched z and m=0 x, both axisymmetric; set Qyy=0
b=s.Rational(5,22); A=b*s.diag(-11,-11,22); B=b*s.diag(-14,7,7)*2 # m=0 x: (-14,7,7) times beta; remove factor 2
B=b*s.diag(-14,7,7)
w=s.solve(s.Symbol('w')*A[1,1]+(1-s.Symbol('w'))*B[1,1],s.Symbol('w'))[0]
M=s.simplify(w*A+(1-w)*B)
print('feasible aligned mixture',w,M)
assert M==s.diag(-s.Rational(35,12),0,s.Rational(35,12))
