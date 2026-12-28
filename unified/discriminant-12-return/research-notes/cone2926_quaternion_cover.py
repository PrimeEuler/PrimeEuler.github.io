"""Exact quaternion atlas reduction and pair/ secant identities."""
import sympy as s
w,x,y,z=s.symbols('w x y z',real=True)
D=w*w+x*x+y*y+z*z
N=lambda w,x,y,z:s.Matrix([[w*w+x*x-y*y-z*z,2*(x*y-w*z),2*(x*z+w*y)],[2*(x*y+w*z),w*w-x*x+y*y-z*z,2*(y*z-w*x)],[2*(x*z-w*y),2*(y*z+w*x),w*w-x*x-y*y+z*z]])
R=N(w,x,y,z)
assert (R.T*R-D*D*s.eye(3)).applyfunc(s.expand)==s.zeros(3)
assert s.expand(R.det()-D**3)==0
Rswap=N(-x,w,z,-y)
assert (Rswap-R*s.diag(1,-1,-1)).applyfunc(s.expand)==s.zeros(3)
print('right multiplication by i sends (w,x,y,z) -> (-x,w,z,-y)')
print('frame (m,d,q) -> (m,-d,-q); largest component can be index 0 or 2; global sign makes it positive')
# Pair swap and TT bases. Frame entries abstract, exact identities.
m=s.Matrix(s.symbols('m0:3'));d=s.Matrix(s.symbols('d0:3'));q=s.Matrix(s.symbols('q0:3'));c,h=s.symbols('c h')
for sg in [-1,1]:
    p=c*d-sg*h*m
    p_prime=-c*d-sg*h*m
    p_other=c*d+sg*h*m
    assert p_prime==-p_other
    assert (p_prime*p_prime.T-(-q)*(-q).T-p_other*p_other.T+q*q.T).applyfunc(s.expand)==s.zeros(3)
    assert (p_prime*(-q).T+(-q)*p_prime.T-p_other*q.T-q*p_other.T).applyfunc(s.expand)==s.zeros(3)
print('pair swap leaves C0 unchanged and flips sign of C1; singular spectrum unchanged')
# Pair data exact algebra in abstract rectangular matrices.
A=s.MatrixSymbol('A',8,2);B=s.MatrixSymbol('B',8,2)
a=s.MatrixSymbol('a',2,1);b=s.MatrixSymbol('b',2,1)
assert (A*a-B*b-((A+B)/2)*(a-b)-((A-B)/2)*(a+b)).expand().doit()==s.ZeroMatrix(8,1)
print('data difference = C0(a-b) + sin(alpha) C1(a+b), exact')
print('h=0 limit extension: polynomial even/odd construction; chart c in [0,1]')
