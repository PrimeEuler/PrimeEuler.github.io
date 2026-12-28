"""Planar diagonal compact rank geometry (k_z=0), exact rational chart."""
import sympy as S
from itertools import combinations
from cone2854_inverse_map import high
r,t,e=S.symbols('r t e',real=True)
den=1+r*r
k=S.Matrix([(r*r-1)/den,-2*r/den,0])
p=S.Matrix([-k[1],k[0],0]);q=S.Matrix([0,0,1])
Ep=p*p.T-q*q.T;Ec=p*q.T+q*p.T
d=t*p+q # unnormalized, nonzero; actual normalized derivative /sqrt(1+t²).
h=S.sqrt(2)/2
Rs=[S.eye(3)[:,[i,(i+1)%3,(i+2)%3]] for i in range(3)]+[S.Matrix([[1,0,0],[0,h,-h],[0,h,h]])]
def raw(k0,E):
    rr=[]
    for i,R in enumerate(Rs):
        v=high(R.T*k0,R.T*E*R)
        rr.extend([S.sqrt(2)*v[0] if i==3 else v[0],v[1]])
    return S.Matrix(rr)
def planar():
    cols=[]
    for E in [Ep,Ec]:
        Ed=-(k*(E*d).T+(E*d)*k.T)
        cols.append((raw(k,E).applyfunc(S.cancel),raw(k+e*d,E+e*Ed).diff(e).subs(e,0).applyfunc(S.cancel)))
    C=S.Matrix.hstack(cols[0][0],cols[1][0],cols[0][1],cols[1][1])
    return C
if __name__=='__main__':
    C=planar()
    print('planar C, d=t p+q [unscaled]:')
    for i in range(8):print(i,[S.factor(v) for v in C[i,:]])
    print('six cyclic rank minors factored:')
    polys=[]
    for ij in combinations(range(6),4):
        v=S.factor(C[list(ij),:].det(method='domain-ge'))
        if v!=0:polys.append(S.fraction(v)[0]);print(ij,v,flush=True)
    g=S.gcd_list(polys);print('common minor gcd',S.factor(g))
    # nontrivial rank drop ideal after generic scalar factors removed; isolate t².
    p0=[S.Poly(S.cancel(x/g),t,r) for x in polys]
    print('saturated-by-common-gcd ideal basis',S.groebner([x.as_expr() for x in p0],t,r,order='lex'))
