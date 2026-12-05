import sympy as s
from math import isqrt
A=s.Matrix([[2,3],[1,2]])
g=s.Matrix([[3,1],[2,1]])
P=s.Matrix([[1,1],[1,0]])
# find integral conjugacy
for a in range(-3,4):
 for b in range(-3,4):
  for c in range(-3,4):
   for d in range(-3,4):
    P=s.Matrix([[a,b],[c,d]])
    if abs(P.det())==1 and g*P==P*A: break
   else: continue
   break
  else: continue
  break
 else: continue
 break
assert g*P==P*A and abs(P.det())==1
x,y=s.symbols('x y',integer=True)
assert s.expand((2*x+3*y)**2-3*(x+2*y)**2-(x*x-3*y*y))==0
assert A.charpoly().as_expr()==g.charpoly().as_expr()
print('P=',P,'det=',P.det())
x,y=1,0
for i in range(1,9):
 x,y=2*x+3*y,x+2*y
 n=x-1
 assert x*x-3*y*y==1 and n>=y and (n-y)%2==0
 assert n*(n+2)==3*y*y
 print(i,x,y,str(s.Rational(n,2)),str(s.Rational(y,2)),str(s.Rational(y,4)))
expected=[]; x,y=1,0
while True:
 x,y=2*x+3*y,x+2*y
 if x-1>100000: break
 expected.append((x-1,y))
found=[]
for n in range(1,100001):
 z=n*(n+2)
 if z%3: continue
 k=isqrt(z//3)
 if 3*k*k==z: found.append((n,k))
assert found==expected
# Hopf patch transition in normalized angles (phi, chi)
T=s.Matrix([[1,0],[1,1]])
assert T.det()==1
assert T.inv()*T==s.eye(2)
print('scan n<=100000:',found)
print('patch T:',T,'trace',T.trace(),'inverse composition',T.inv()*T)
