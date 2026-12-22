"""Exact two-ray determinant and four-reflection inverse-scale cascade.
All selected-branch geometric optics; no physical sensor or curvature model.
"""
import sympy as S
from cone2812_mirror_response import M,f,g,D
F=S.Rational
A=M[:,:8]
P=A.col_join(A.subs(D,-D))
# parity reduction avoids unnecessary symbolic determinant expansion
E=(A+A.subs(D,-D))/2
O=(A-A.subs(D,-D))/2
print("computing signed-ray determinant",flush=True)
det=S.factor(E.col_join(O).det(method='domain-ge')*16)
expected=-4096*D**10*(f+g)**2/(f*g*(1+D**2)**6)
assert S.simplify(det-expected)==0
print("signed-ray determinant:",det,flush=True)
# Relay 2 center is at global x=-L, with scale swapped and nominal D reversed.
# First exit intercept is extrapolated at center 1; transport it to center 2.
L=S.symbols('L',real=True)
B=M.subs({f:g,g:f,D:-D},simultaneous=True)
Z=S.Matrix.vstack(A[2,:]-L*A[1,:],A[1,:])
C2=(B[:,8:]*Z).row_join(B[:,:8])
C1=A.row_join(S.zeros(4,8))
C=S.Matrix.vstack(C1[0,:],C2[0,:],C2[1,:],C2[2,:],C1[3,:]+C2[3,:]).applyfunc(S.factor)
# each relay has its own external-invisible longitudinal translation
v1=S.zeros(16,1);v1[0]=v1[4]=1
v2=S.zeros(16,1);v2[8]=v2[12]=1
for vi,ex in [(v1,S.Matrix([2*D/(1+D**2),0,0,0,0])),(v2,S.Matrix([0,-2*D/(1+D**2),0,0,0]))]:
    assert (C*vi-ex).applyfunc(S.simplify)==S.zeros(5,1)
print("independent axial translations of either pair: exact external nulls; focal responses +/-2D/(1+D^2)",flush=True)
def mat(ds,channels,ff,gg,l=10):
    return S.Matrix.vstack(*[C.subs({D:di,f:ff,g:gg,L:l}).extract(channels,range(16)) for di in ds])
for ff,gg in [(F(1,2),F(1,2)),(F(1,2),F(1,4)),(F(1,4),F(1,4))]:
    for ds in [(F(3,2),-F(3,2)),(F(3,2),-F(3,2),F(2),-F(2)),(F(3,2),-F(3,2),F(2),-F(2),F(3),-F(3)),(F(3,2),-F(3,2),F(2),-F(2),F(3),-F(3),F(5,2),-F(5,2))]:
        ext=mat(ds,(2,3,4),ff,gg);all_=mat(ds,range(5),ff,gg)
        print("f,g",ff,gg,"D",list(map(str,ds)),"external rank",ext.rank(),"all rank",all_.rank(),flush=True)
        if len(ds)==8:
            print("external null", [list(v) for v in ext.nullspace()],flush=True)
            print("all null", [list(v) for v in all_.nullspace()],flush=True)
            # Certify these sampled nullspaces vanish identically as a function of D.
            Cs=C.subs({f:ff,g:gg,L:10})
            for sampled,channels in ((ext,(2,3,4)),(all_,range(5))):
                for mode in sampled.nullspace():
                    assert (Cs.extract(channels,range(16))*mode).applyfunc(S.factor)==S.zeros(len(channels),1)
            print("global-in-D nullspaces certified; upper and lower rank bounds agree",flush=True)
            mid=C1.extract((2,3),range(16)).subs({f:ff,g:gg})
            E=S.Matrix.vstack(*[mid.subs(D,d) for d in ds])
            print("add intermediate intercept/path: rank",all_.col_join(E).rank(),flush=True)
            assert all_.col_join(E).rank()==16
