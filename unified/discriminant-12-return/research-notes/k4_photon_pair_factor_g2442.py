import sympy as s
u,v,E=s.symbols('u v E',positive=True)
X=(u-v)/2; T=(u+v)/2; Y=s.sqrt(u*v)
assert s.simplify(X**2+Y**2-T**2)==0
assert s.simplify((u*u-Y*Y)/(2*u)-X)==0
p1=s.Matrix([-X/T,-Y/T]); p2=s.Matrix([-X/T,Y/T])
assert s.simplify(p1.dot(p1)-1)==0
assert s.simplify(p2.dot(p2)-1)==0
assert s.simplify(4*E**2-E**2*(p1+p2).dot(p1+p2)-16*E**2*u*v/(u+v)**2)==0
assert s.simplify(X+T-u)==0
assert s.simplify((X/T)**2+(Y/T)**2-1)==0
for b in [s.Rational(1,4),s.Rational(1,2),s.Rational(63,200),0]:
 print(b,s.sqrt(1-b*b),s.simplify(1-2*(1-b*b)))
print('PASS')
