import sympy as s
X,Y,p,r,k=s.symbols('X Y p r k',positive=True)
profile=4*p*p+4*p*X
assert s.expand(X**2+profile-(X+2*p)**2)==0
assert s.expand(profile.subs(X,r-2*p)-4*p*(r-p))==0
B=s.simplify(1+s.diff(s.sqrt(4*p*(r-p)),r)**2)
assert s.simplify(B-r/(r-p))==0
F=1/B
assert s.simplify(r*s.diff(F,r)+F-1)==0
assert s.simplify(s.diff(F,r,2)/2+s.diff(F,r)/r)==0
assert s.simplify((r*r*s.diff(F,r,2)-2*r*s.diff(F,r)+2*(F-1))/(12*r*r)+p/(2*r**3))==0
print('6 symbolic assertions passed; B=',B,'F=',F)
