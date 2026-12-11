import sympy as s
x,y,z,C,e=s.symbols('x y z C e', positive=True)
W=C*(x*y*z)**s.Rational(1,3)*(1+e*((x*x+y*y+z*z)/(x+y+z)**2-s.Rational(1,3)))
P=[2*v*s.diff(W,v)-W for v in (x,y,z)]
assert s.simplify(W+sum(P))==0
for p in P: assert s.simplify(p.subs({y:x,z:x})+C*x/3)==0
r=s.symbols('r',positive=True); F=s.Function('F')(r); N=s.Function('N')(r)
D=s.expand(F*s.diff(N,r,2)+(2*F/r+s.diff(F,r)/2)*s.diff(N,r))
assert s.simplify(D-s.sqrt(F)/r**2*s.diff(r*r*s.sqrt(F)*s.diff(N,r),r))==0
b,p=s.symbols('b p',real=True); A=1-b*b; f=A**(2-p); n=s.sqrt(A)
res=s.expand((f*s.diff(n,b,2)+(2*f/b+s.diff(f,b)/2)*s.diff(n,b))/n)
B=s.symbols("B",positive=True)
assert s.simplify(s.expand(res.subs(A,B)*B**p)-((4-p)*b*b-3)).subs(B,A).simplify()==0
res=A**(-p)*((4-p)*b*b-3)
assert s.limit(res,b,0)==-3
for pp in (0,1,2): print(pp,[s.simplify(res.subs({p:pp,b:v})) for v in (s.Rational(1,4),s.Rational(1,2))])
print('PASS')
