"""An exact first-phase direction marker in the odd ray channel."""
import sympy as s
from cone2873_first_moment import moments,D,x,y,z,k,E,e
from cone2854_inverse_map import high
from cone2866_direction_polynomial import reduce
def identity():
    f0,f1=moments();H4,H5=high(k,E)
    assert s.expand(s.Poly(f0.as_expr(),D).coeff_monomial(D**5)-H5/12)==0
    assert s.expand(96*s.Poly(f1.as_expr(),D).coeff_monomial(D**7)-(1+x)*H5)==0
    P=s.eye(3)-k*k.T;idx=[(0,0),(0,1),(1,1),(0,2),(1,2)]
    Cov=s.Matrix(5,5,lambda a,b:P[idx[a][0],idx[b][0]]*P[idx[a][1],idx[b][1]]+P[idx[a][0],idx[b][1]]*P[idx[a][1],idx[b][0]]-P[idx[a][0],idx[a][1]]*P[idx[b][0],idx[b][1]])
    R=s.Matrix([[s.diff(H5,t) for t in e]])
    g=reduce((R*Cov*R.T)[0]);assert (g-reduce((1+x)**4)).is_zero
    print('static D5 coefficient H5/12; first retarded moment D7 coefficient (1+x)H5/96')
    print('odd polarization row squared norm',s.factor(g.as_expr()))
    return f0,f1
if __name__=='__main__':
    identity()
    # Odd q-channel extraction on q=2..7, LS cubic in q, weighted by q.
    q=list(range(2,8));W=s.diag(*[s.Rational(2*d,2+(11-d)**2+(d+1)**2) for d in q])
    V=s.Matrix([[d**j for j in range(4)] for d in q])
    R=(V.T*W*V).inv()*V.T*W
    assert R*V==s.eye(4)
    print('exact q^2 coefficient weights',list(R[2,:]))
    print('exact q^3 coefficient weights',list(R[3,:]))
