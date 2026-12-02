import sympy as s
r,g,z=s.symbols('r g z',positive=True)
A=s.Function('A')(r); w=r*s.diff(A,r)/(2*A)
J=r*r*w/(1-w)
assert s.simplify(s.diff(J,r)-r*(r*s.diff(w,r)+2*w*(1-w))/(1-w)**2)==0
for F in [1-2*g/r,1-2*g/r+z*g*g/r**2]:
 W=s.factor(r*s.diff(F,r)/(2*F)); S=s.factor(r*s.diff(W,r)+2*W*(1-W))
 print('w=',W,'stability=',S)
 if not F.has(z): assert s.simplify(S-W*(1-4*W))==0
 else:
  assert s.simplify(S-g*(r**3-6*g*r*r+9*z*g*g*r-4*z*z*g**3)/(r*r-2*g*r+z*g*g)**2)==0
  assert s.simplify(S.subs({z:1,r:4*g}))==0
  assert s.simplify(W.subs({z:1,r:4*g}))==s.Rational(1,3)
  assert s.simplify(F.subs({z:1,r:4*g}))==s.Rational(9,16)
  for Q in [0,.25,.5,.75,1]:
   roots=s.nroots(r**3-6*r*r+9*Q*r-4*Q*Q,maxsteps=200) if Q not in [0,1] else [6 if Q==0 else 4]
   R=max(float(s.re(x)) for x in roots if abs(float(s.im(x)))<1e-8)
   Wn=float(W.subs({g:1,r:R,z:Q})); print(Q,R,Wn,Wn**.5)
print('PASS general derivative, Schwarzschild factor, RN polynomial and extremal landmark')
