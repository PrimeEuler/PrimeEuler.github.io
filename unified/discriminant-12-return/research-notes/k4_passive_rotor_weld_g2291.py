import sympy as s
import numpy as np
D,w,j,I,P,g=s.symbols('D w j I P g', positive=True)
# passive opposed carriers: gaps +D,-D, magnetic states -j,+j
C=lambda gap,m: -m/(gap**2-w**2)*s.Matrix([[gap,-s.I*w],[s.I*w,gap]])
U=s.eye(2).row_join(s.eye(2)).col_join(s.eye(2).row_join(-s.eye(2)))/s.sqrt(2)
B=(U*s.diag(C(D,-j),C(-D,j))*U.T).applyfunc(s.simplify)
A=j*D/(D**2-w**2)*s.eye(2)
T=j*w/(D**2-w**2)*s.Matrix([[0,-s.I],[s.I,0]])
assert (B-A.row_join(T).col_join(T.row_join(A))).applyfunc(s.simplify)==s.zeros(4)
assert (A-T*A.inv()*T-j/D*s.eye(2)).applyfunc(s.simplify)==s.zeros(2)
# rotor exchange, raising spin consumes one rotor unit
assert s.simplify((P-1)**2/(2*I)-P**2/(2*I)+D-(D-P/I+1/(2*I)))==0
# pair creation consumes one rotor unit too; exact resonance with two response quanta
# independent 2x2 rotor-spin crossing numerical checks, j=1/2
for inertia in [2.,5.,20.]:
 for gap in [.5,1.,2.]:
  p=inertia*gap+.5
  H=np.array([[p*p/(2*inertia)-gap/2,.03], [.03,(p-1)**2/(2*inertia)+gap/2]])
  assert abs(H[0,0]-H[1,1])<1e-12
  assert abs(np.diff(np.linalg.eigvalsh(H))[0]-.06)<1e-12
print('passive pair block:',B)
print('half-frequency relative cross magnitude:',s.simplify((T[1,0]/A[0,0]).subs(w,D/2)))
print('9 rotor recoil crossings PASS (continuous momentum/twisted rotor or classical parameter)')
print('all symbolic assertions PASS')
