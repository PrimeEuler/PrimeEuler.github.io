import sympy as s
P,C,J,m=s.symbols('P C J m', positive=True)
h=s.Function('h'); w=s.Function('w')
K=h(C-J/m)+w(C-J/m)*J
assert s.simplify(s.diff(K,J,2).subs(J,0)- (s.diff(h(C),C,2)/m**2-2*s.diff(w(C),C)/m))==0
# Exact compensation is a divided difference, not generally local linear feedback.
for degree in range(2,7):
    h0=P**degree
    we=s.cancel((C**degree-h0)/(m*(C-P)))
    assert s.simplify((h0+m*(C-P)*we)-C**degree)==0
    assert s.simplify(we.subs(P,C)-degree*C**(degree-1)/m)==0
    assert s.simplify(s.diff(we,P).subs(P,C)-degree*(degree-1)*C**(degree-2)/(2*m))==0
    # Linear tangent law leaves higher order residual for nonlinear rotor.
    wl=degree*C**(degree-1)/m+degree*(degree-1)*C**(degree-2)*(P-C)/(2*m)
    residual=s.factor((h0+m*(C-P)*wl-C**degree).subs({C:1,m:2}))
    print('degree',degree,'linear residual',residual,'exact omega at P=0,C=1,m=2',we.subs({P:0,C:1,m:2}))
# Actual geometric half-angle odds and normalized inverse slope have independent scale.
u,n,d=s.symbols('u n d',positive=True)
X=u*(n-d*d)/(2*d); Y=u*s.sqrt(n); T=u*(n+d*d)/(2*d)
assert s.simplify(T*T-X*X-Y*Y)==0
assert s.simplify(2*s.diff(X,n)/u-1/d)==0
# Same normalized geometry, independent clock speeds and energy curvatures.
for mm in [1,2,3,4,5]:
    print('resonance order',mm,'local feedback',s.Rational(1,2*mm))
print('PASS')
