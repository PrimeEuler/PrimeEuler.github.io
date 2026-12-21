"""Independent exact algebraic Riemann tensors, screens and tomography."""
import sympy as S
from itertools import product
from random import Random
rng=Random(2765)
def stf(M): return M-S.eye(M.rows)*S.trace(M)/M.rows
def norm2(M): return S.trace(M.T*M)
def v(x): return S.Matrix([0,*x])
def reconstruct(U):
    # U_i=2 STF2 W_[j,k], cyclic axes.
    W=S.zeros(3)
    dif=[U[i][0,0] for i in range(3)]
    assert sum(dif)==0
    W[0,0]=(dif[2]-dif[1])/3
    W[1,1]=(dif[0]-dif[2])/3
    W[2,2]=(dif[1]-dif[0])/3
    for i in range(3):
        j,k=(i+1)%3,(i+2)%3
        W[j,k]=W[k,j]=U[i][0,1]/2
    return W
N=range(4);sp=range(3);axis=[S.eye(3)[:,i] for i in sp]
# rational proper rotation, plus coordinate-aligned screens
rot=S.Matrix([[S.Rational(3,5),-S.Rational(4,5),0],[S.Rational(4,5),S.Rational(3,5),0],[0,0,1]])*S.Matrix([[1,0,0],[0,S.Rational(5,13),-S.Rational(12,13)],[0,S.Rational(12,13),S.Rational(5,13)]])
assert rot.T*rot==S.eye(3)
e0=S.Matrix([1,0,0,0])
mix=0
for it in range(24):
    keys=sorted({(*sorted((a,b)),*sorted((c,d))) for a,b,c,d in product(N,repeat=4)})
    h={k:rng.randint(-7,7) for k in keys}
    def J(a,b,c,d):return h[(*sorted((a,b)),*sorted((c,d)))]
    R={(a,b,c,d):S.Rational(J(b,c,a,d)+J(a,d,b,c)-J(b,d,a,c)-J(a,c,b,d),2) for a,b,c,d in product(N,repeat=4)}
    def r(a,b,c,d):
        return sum(x*y*z*w*R[i,j,k,l] for i,x in enumerate(a) if x for j,y in enumerate(b) if y for k,z in enumerate(c) if z for l,w in enumerate(d) if w)
    E=S.Matrix(3,3,lambda i,j:R[0,i+1,0,j+1])
    H=S.Matrix(3,3,lambda i,j:sum(S.LeviCivita(i,k,l)*S.LeviCivita(j,m,n)*R[k+1,l+1,m+1,n+1] for k,l,m,n in product(sp,repeat=4))/4)
    B=stf(E);A=-stf(H);W=(A+B)/2
    # independent Ricci contraction
    Ric=S.Matrix(3,3,lambda i,j:sum(s*R[a,i+1,a,j+1] for a,s in enumerate([-1,1,1,1])))
    assert stf(Ric)==A-B
    for O in (S.eye(3),rot):
        Us=[]
        for i in sp:
            n=O[:,i];screen=[O[:,(i+1)%3],O[:,(i+2)%3]]
            T=[S.Matrix(2,2,lambda a,b:r(v(screen[a]),e0+sgn*v(n),v(screen[b]),e0+sgn*v(n))) for sgn in (-1,1)]
            even=(T[0]+T[1])/2
            if T[0]!=T[1]:mix+=1
            Q=S.Matrix.hstack(*screen)
            Hp=Q.T*H*Q
            assert even==Q.T*E*Q+S.eye(2)*S.trace(Hp)-Hp
            U=stf(even)
            assert U==2*stf(Q.T*W*Q)
            Us.append(U)
        assert reconstruct(Us)==O.T*W*O
        assert sum(norm2(U) for U in Us)==6*sum((O.T*W*O)[i,i]**2 for i in sp)+8*sum((O.T*W*O)[i,j]**2 for i in sp for j in range(i+1,3))
print('24 independent exact Hessian jets, 144 bidirectional screen pairs (72 axial, 72 rotated): PASS')
print('nonzero odd mixed channels:',mix,'/144')
print('all STF Weyl reconstructions, Ricci split and squared singular values {4,6}: PASS')
