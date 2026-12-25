"""Oriented Plucker minors independent of any stereographic frame.
Polynomial identity in physical direction coordinates on the sphere."""
import sympy as s
from itertools import combinations
from cone2854_inverse_map import stereo,sym_map,axis_design
x,y,z=s.symbols('x y z');k=s.Matrix([x,y,z]);sphere=x*x+y*y+z*z-1
pairs=list(combinations(range(6),2))
def reduce(p):
    # fast exact reduction mod z^2 = 1-x^2-y^2
    from math import comb
    p=s.Poly(p,x,y,z);D={}
    for (i,j,l),c in p.terms():
        q=l//2
        for a in range(q+1):
            for b in range(q-a+1):
                m=(i+2*a,j+2*b,l%2)
                D[m]=D.get(m,0)+c*comb(q,a)*comb(q-a,b)*(-1)**(a+b)
    return s.Poly.from_dict(D,(x,y,z))
def plucker():
    C=s.Matrix([[0,-z,y],[z,0,-x],[-y,x,0]])
    P=s.eye(3)-k*k.T
    ij=[(0,0),(0,1),(1,1),(0,2),(1,2)]
    # TT polarization sum E+_ij E+_kl+Ex_ij Ex_kl = P_ik P_jl+P_il P_jk-P_ij P_kl.
    # C E+ = Ex, C Ex = -E+ in an oriented frame p x q = k.
    W=s.Matrix(5,5,lambda a,b:sum(C[ij[b][0],l]*(P[ij[a][0],l]*P[ij[a][1],ij[b][1]]+P[ij[a][0],ij[b][1]]*P[ij[a][1],l]-P[ij[a][0],ij[a][1]]*P[l,ij[b][1]]) for l in range(3)))
    W=W.applyfunc(lambda f:reduce(f).as_expr())
    assert W.T==-W
    e=s.symbols('e:5');E=s.Matrix([[e[0],e[1],e[3]],[e[1],e[2],e[4]],[e[3],e[4],-e[0]-e[2]]])
    L=sym_map(k,E).jacobian(e);V=L*W*L.T
    return [reduce(V[i,j]) for i,j in pairs]
if __name__=='__main__':
    ps=plucker()
    print('physical polynomial oriented minor degrees',[(p.total_degree(),len(p.terms())) for p in ps])
    for a,b in ((0,0),(s.Rational(1,3),s.Rational(1,4)),(s.Rational(-2,5),s.Rational(1,2)),(s.Rational(2),s.Rational(-1,2))):
        kk,ep,ec=stereo(a,b);M=sym_map(kk,ep).row_join(sym_map(kk,ec))
        assert all(p.eval(dict(zip(k,kk)))==M[i,0]*M[j,1]-M[i,1]*M[j,0] for p,(i,j) in zip(ps,pairs))
    # exact rational chart polynomial identity, independent earlier construction.
    from cone2860_plucker import minors,u,v,d
    from cone2858_bernstein_gain import kn
    U,V=s.symbols('u v')
    dpoly=s.Poly(d,u,v);knp=[s.Poly(a,u,v) for a in kn]
    for p,m in zip(ps,minors()):
        a=s.Poly(0,u,v)
        for powers,c in p.terms():
            f=s.Poly(c,u,v)*dpoly**(7-sum(powers))
            for i,e in enumerate(powers):f*=knp[i]**e
            a+=f
        assert a*dpoly==m
    print('exact identity with every G2860 stereographic minor d^8 p')
