import sympy as s
M,h,c,G,L,p,q,t=s.symbols('M h c G L p q t',positive=True)
x=s.symbols('x',real=True)
rQ=h/(M*c); rG=G*M/c**2; mp=s.sqrt(h*c/G); lp=s.sqrt(h*G/c**3)
JQ=M*c*rQ/2; JG=M*c*rG/2
u=rG/L; v=rQ/L; R=s.sqrt(u*v)
T=(u+v)/2; X=(u-v)/2
checks=[rQ*rG-lp**2,JG/JQ-(M/mp)**2,R-lp/L,T**2-X**2-R**2,(T**2+X**2-R**2).subs(M,mp), (rG-rQ).subs(M,mp),JQ-h/2,JG.subs(M,mp)-h/2]
for z in checks: assert s.simplify(z)==0
# tangent curvature, independent of normalization
H=s.sqrt(R**2+x*x); C=s.sqrt(R**2-x*x)
assert s.simplify(s.diff(H,x,2).subs(x,0)-1/R)==0
assert s.simplify(s.diff(C,x,2).subs(x,0)+1/R)==0
# canonical squeeze preserves symplectic form and ellipse action
S=s.diag(t,1/t); O=s.Matrix([[0,1],[-1,0]])
assert S.T*O*S==O
assert s.simplify((t*q)*(p/t)/2-p*q/2)==0
# explicit free length scale at fixed h,c: G=c^3 L^2/h
assert s.simplify(lp.subs(G,c**3*L**2/h)-L)==0
assert s.simplify(mp.subs(G,c**3*L**2/h)-h/(c*L))==0
for z in [s.Rational(1,4),s.Rational(1,2),s.Integer(1),s.Integer(2),s.Integer(4)]:
 print('M/mP=',z,'Jg/Jq=',z*z,'balance=',2*z/(1+z*z))
print('PASS: 14 symbolic assertions; five exact mass nodes')
