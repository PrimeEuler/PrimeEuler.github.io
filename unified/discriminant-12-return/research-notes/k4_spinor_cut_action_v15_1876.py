import sympy as s
from scipy.integrate import quad
import math
q,p,d,t=s.symbols('q p d t',real=True)
T=(q*q+p*p)/2; X=(q*q-p*p)/2; Y=q*p
assert s.expand(T*T-X*X-Y*Y)==0
assert s.det(s.Matrix([X,Y]).jacobian([q,p]))==q*q+p*p
H=T*s.cos(t)+Y*s.sin(t)
M=s.hessian(H,(q,p))
assert s.trigsimp(M.det())==s.cos(2*t)
assert s.simplify(M.trace()-2*s.cos(t))==0
# canonical linear flow J M, frequency squared = determinant
J=s.Matrix([[0,1],[-1,0]])
assert ((J*M)**2+s.cos(2*t)*s.eye(2)).applyfunc(s.trigsimp)==s.zeros(2)
for th in [0,.1,.2,.3,.4,.6]:
 for dd in [.25,.5,1]:
  C=math.cos(2*th)
  # polar spinor disk r² <= 2d/(cos theta+sin theta sin 2phi)
  action=quad(lambda phi:dd/(math.cos(th)+math.sin(th)*math.sin(2*phi)),0,2*math.pi,epsabs=1e-11)[0]/(2*math.pi)
  assert abs(action-dd/math.sqrt(C))<1e-10
print('PASS cone map, Jacobian, quadratic Hamiltonian determinant, frequency; 18 canonical action integrals')
# extremal RN target major a=1/sqrt3; conserved spinor action b=1/2
C=.75; dd=.5*math.sqrt(C)
print('extremal fixed spinor action:', 'd=',dd,'theta=',math.degrees(math.acos(C)/2),'action=',dd/math.sqrt(C),'major=',dd/C)
# radial action for small harmonic oscillations E_excess/omega; fixed amplitude action tends zero
# RN circular radial epicyclic ratio for extremal at r=4: zero; outside positive
r=s.symbols('r',positive=True); A=(1-1/r)**2; w=s.factor(r*s.diff(A,r)/(2*A)); S=s.factor(r*s.diff(w,r)+2*w*(1-w))
assert S.subs(r,4)==0
assert s.simplify(S-(r-4)/(r-1)**2)==0
print('PASS extremal RN stability function',S)
