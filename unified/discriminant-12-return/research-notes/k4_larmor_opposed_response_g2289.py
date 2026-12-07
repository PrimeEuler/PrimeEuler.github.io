import sympy as s
w,D,m=s.symbols('w D m', real=True, nonzero=True)
C=-m/(D*D-w*w)*s.Matrix([[D,-s.I*w],[s.I*w,D]])
assert s.simplify(C[0,1]/C[0,0]+s.I*w/D)==0
assert s.simplify(C[0,0]-C[0,1]*C[1,0]/C[1,1]+m/D)==0
for v,e in [(s.Matrix([1,s.I]),-m/(D-w)),(s.Matrix([1,-s.I]),-m/(D+w))]:
    assert (C*v-e*v).applyfunc(s.simplify)==s.zeros(2,1)
# Two independent equal-gap opposite-m carriers, normalized common/relative forces.
I=s.eye(2); U=I.row_join(I).col_join(I.row_join(-I))/s.sqrt(2)
B=U*s.diag(C,-C)*U.T
assert (B-s.zeros(2).row_join(C).col_join(C.row_join(s.zeros(2)))).applyfunc(s.simplify)==s.zeros(4)
# Constrained response with y output zero differs from setting y force zero.
print('half-frequency response:',C.subs(w,D/2))
print('Schur complement:',s.simplify(C[0,0]-C[0,1]*C[1,0]/C[1,1]))
print('opposed-carrier block:',B.applyfunc(s.simplify))
print('PASS')
