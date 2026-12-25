"""Static direction plane: exact Plucker polynomials, no basis gauge."""
import sympy as s
from itertools import combinations
from cone2858_bernstein_gain import polycols,u,v,d
from cone2854_inverse_map import axis_design,stereo,sym_map
pairs=list(combinations(range(6),2))
def minors(south=False):
    a,b=polycols(south)
    return [a[i]*b[j]-a[j]*b[i] for i,j in pairs]
def evaluate(P,uv):return s.Matrix([p.eval(dict(zip((u,v),uv))) for p in P])
def exact_plane(M):
    return s.Matrix([M[i,0]*M[j,1]-M[i,1]*M[j,0] for i,j in pairs])
if __name__=='__main__':
    P=minors();print('15 oriented minors numerator degree',max(p.total_degree() for p in P),'denominator d^8')
    print('common polynomial factor',s.gcd_list([p.as_expr() for p in P]))
    for uv in [(0,0),(s.Rational(1,3),s.Rational(-2,5))]:
        k,e,f=stereo(*uv);M=sym_map(k,e).row_join(sym_map(k,f));assert evaluate(P,uv)==exact_plane(M)*(1+uv[0]**2+uv[1]**2)**8
    matrices=axis_design()
    for i,(name,M) in enumerate(matrices):
        for name2,N in matrices[i+1:]:
            assert exact_plane(M).row_join(exact_plane(N)).rank()==2
    print('all 15 distinct axis pairs have distinct projective Plucker vectors')
    # y=M(A+iB), where A,B real 2-vectors. determinant of quadratures factors.
    a,b,c,e=s.symbols('a b c e');Z=s.Matrix([[a,c],[b,e]])
    M=matrices[0][1]
    assert exact_plane(M*Z)==exact_plane(M)*Z.det()
    print('quadrature area factor',Z.det())
