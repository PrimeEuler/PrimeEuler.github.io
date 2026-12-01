import sympy as s
from itertools import combinations
E=s.eye(3)
def outer(v): return v*v.T
def shape(A):
    Q=A-s.trace(A)*E/3
    return s.simplify(s.trace(Q*Q)/s.trace(A)**2)
a,b,c=s.symbols('a b c',real=True)
n=s.Matrix([a,b,c]); assert outer(n)==outer(-n)
for w in range(1,21):
    A=s.diag(w,21-w,0)
    assert shape(A)>=s.Rational(1,6)
assert shape(s.diag(1,1,0))==s.Rational(1,6)
V=[s.Matrix(v) for v in [(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]]
A=sum((outer(v)/3 for v in V),s.zeros(3))/4
assert A==E/3
edges=[V[i]-V[j] for i,j in combinations(range(4),2)]
B=sum((outer(v)/8 for v in edges),s.zeros(3))/6
assert B==E/3
count=0
for dirs,den in [(V,3),(edges,8)]:
    L=len(dirs)
    for i,v in enumerate(dirs):
        for t in map(s.Rational,['0','1/5','1/2','1','2']):
            co=(1-t*t)/(1+t*t); si=2*t/(1+t*t)
            R=s.Matrix([[co,-si,0],[si,co,0],[0,0,1]])
            u=R*v
            C=E/3+(outer(u)-outer(v))/(den*L)
            dot=(u.dot(v))/den
            assert s.simplify(shape(C)-2*(1-dot**2)/L**2)==0
            count+=1
print('PASS antipodal invariance, 20 planar cases, tetrahedral 4-axis and K4 6-edge isotropy')
print('PASS',count,'exact one-axis tilt tests')
