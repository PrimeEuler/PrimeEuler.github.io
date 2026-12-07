import sympy as s
h=s.symbols('h', positive=True)
u,w=s.symbols('u w',real=True)
A=s.Matrix([[0,1/h],[h,0]])
B=s.Matrix([[0,h],[1/h,0]])
assert A*A==B*B==s.eye(2)
assert A.det()==B.det()==-1
assert B*A==s.diag(h**2,h**-2)
for M in [A,B,B*A]:
 z=M*s.Matrix([u,w]); assert s.simplify(z[0]*z[1]-u*w)==0
phi=(1+s.sqrt(5))/2
pell=2+s.sqrt(3)
F=s.Matrix([[1,1],[1,0]])
G=s.Matrix([[3,1],[2,1]])
assert F**2==s.Matrix([[2,1],[1,1]])
for H,expected in [(phi,3),(pell,14),(s.sqrt(pell),4)]:
 assert s.simplify(H**2+H**-2-expected)==0
 alpha=s.simplify((H+1)/(H-1))
 print('h, alpha, full trace:',H,alpha,expected, float(alpha))
# canonical integer representative for each trace
for k in range(3,101):
 C=s.Matrix([[k,-1],[1,0]])
 assert C.det()==1 and C.trace()==k
# reconstruct slope from full trace: (alpha²+1)/(alpha²-1)=sqrt(k+2)/2
k=s.symbols('k', positive=True)
a2=(s.sqrt(k+2)+2)/(s.sqrt(k+2)-2)
assert s.simplify(4*(a2+1)**2/(a2-1)**2-2-k)==0
# slider state comparison
alpha=3.07; H=(alpha+1)/(alpha-1)
print('alpha=3.07',H,H**2,H**2+H**-2)
print('PASS')
