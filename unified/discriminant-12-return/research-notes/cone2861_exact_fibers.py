"""Exact fibers of the real static direction plane at rational target directions.
The stereographic numerator ideal is saturated by d=1+u²+v².
Use target annihilator, not noisy Plucker ratios."""
import sympy as s
from cone2858_bernstein_gain import polycols,u,v,d
from cone2854_inverse_map import stereo,sym_map,axis_design
from cone2860_plucker import exact_plane
def mat(uv,south=False):
    k,e,f=stereo(*uv)
    S=s.diag(1,-1,-1) if south else s.eye(3)
    return sym_map(S*k,S*e*S.T).row_join(sym_map(S*k,S*f*S.T))
def fiber(uv,south=False):
    a,b=polycols(south);T=s.Matrix.hstack(s.Matrix([p.as_expr() for p in a]),s.Matrix([p.as_expr() for p in b]))
    M=mat(uv,south)
    L=s.Matrix.hstack(*M.T.nullspace()).T
    polynomials=[s.Poly(f,u,v).clear_denoms()[1].primitive()[1].as_expr() for f in L*T]
    t=s.Symbol('t')
    G=s.groebner(polynomials+[t*d-1],t,u,v,order='grevlex',domain=s.QQ)
    assert G.is_zero_dimensional
    H=G.fglm('lex')
    expected=s.groebner([t-1/(1+uv[0]**2+uv[1]**2),u-uv[0],v-uv[1]],t,u,v,order='lex',domain=s.QQ)
    assert list(H)==list(expected),(H,expected)
    pole=dict(axis_design())['1z' if south else '-1z']
    assert M.row_join(pole).rank()>2
    S=s.diag(1,-1,-1) if south else s.eye(3)
    print('south chart',south,'target',uv,'k',list(S*stereo(*uv)[0]),'saturated lex basis',list(H),'omitted pole excluded',flush=True)
if __name__=='__main__':
    for uv in [(s.Rational(0),s.Rational(0)),(s.Rational(1,3),s.Rational(1,4)),(s.Rational(-2,3),s.Rational(1,2)),(s.Rational(2),s.Rational(-1,2)),(s.Rational(1),s.Rational(1))]:
        fiber(uv)
    fiber((s.Rational(0),s.Rational(0)),True)
