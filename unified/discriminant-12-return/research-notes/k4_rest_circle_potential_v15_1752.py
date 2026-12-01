import sympy as s
R,b=s.symbols('R b',positive=True)
x,y,e=s.symbols('x y eta',real=True)
P=(y*y-b*b)/(2*b)
r2=s.factor(P*P+y*y)
assert s.simplify(r2-(y*y+b*b)**2/(4*b*b))==0
assert s.factor(s.diff(r2,y))==y*(b*b+y*y)/b**2
assert s.simplify(s.diff(P,y,2)-1/b)==0
H=s.sqrt(R*R+x*x); C=s.sqrt(R*R-x*x)
assert s.diff(H,x,2).subs(x,0)==1/R
assert s.diff(C,x,2).subs(x,0)==-1/R
V=R*(s.cosh(e)-1)
assert s.simplify(s.diff(V,e)-R*s.sinh(e))==0
assert s.simplify(s.diff(V,e,2)-R*s.cosh(e))==0
assert s.simplify((R*s.sinh(e))**2-V*(V+2*R))==0
assert s.simplify((s.diff(R*s.sinh(e),e))**2-(s.diff(R*s.cosh(e),e))**2-R**2)==0
# exact potential counterfamily with same rest Hessian and terminal value
z,Z,c=s.symbols('z Z c',real=True)
W=z+c*z*z*(z-Z)**2
assert W.subs(z,0)==0 and W.subs(z,Z)==Z and s.diff(W,z).subs(z,0)==1
for k in range(1,33):
    n=s.Integer(k*k); r=s.sqrt(n); t=(n+1)/2; xx=(n-1)/2
    assert s.simplify(t-r-(r-1)**2/2)==0
    assert s.simplify(xx**2-(t-r)*(t+r))==0
    if k>1: assert 2/(t+r)<1/r
print('PASS confocal tangency, signed contact curvatures, rapidity potential, invariant metric, nonuniqueness, 32 exact terminal checks')
