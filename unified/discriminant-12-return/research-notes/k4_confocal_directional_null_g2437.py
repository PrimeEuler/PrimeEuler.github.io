import sympy as s
g,f=s.symbols('g f',positive=True); y=s.symbols('y',real=True)
x1=g-y*y/(4*g); y2=-f*y/g; x2=-f+y2*y2/(4*f)
r1=g+y*y/(4*g); r2=f+y2*y2/(4*f)
assert s.simplify(x2+f*x1/g)==0
assert s.simplify(x1*x1+y*y-r1*r1)==0
assert s.simplify(x2*x2+y2*y2-r2*r2)==0
assert s.simplify(x1+r1+r2-x2-2*(f+g))==0
assert s.simplify(-g/f*y2-y)==0
for L in range(1,45):
 assert (-1)**(L+2)==(-1)**L
print('PASS: five symbolic identities, 44 parity checks')
