from fractions import Fraction as F
from itertools import combinations
V=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
E=list(combinations(range(4),2))
def weights(N,p,q):
    z=[p,N-p,q,N-q]
    return [2*z[i]*z[j]+z[i]+z[j]+int(i<2<=j) for i,j in E]
def tensor(w):
    return [[sum(F(t*(V[i][a]-V[j][a])*(V[i][b]-V[j][b]),8) for t,(i,j) in zip(w,E)) for b in range(3)] for a in range(3)]
def residual(w):
    A=tensor(w); S=sum(w)
    return sum((A[i][j]-F(S,3)*int(i==j))**2 for i in range(3) for j in range(3))/S**2
count=0
for N in range(41):
    Smax=3*N*N+6*N+4
    lo=F(2,3*Smax*Smax)
    for p in range(N+1):
        for q in range(N+1):
            w=weights(N,p,q); A=tensor(w); S=sum(w)
            U=w[0]+w[-1]; C=sum(w[1:-1])
            assert C==2*N*N+4*N+4
            assert C-2*U==4+((2*p-N)**2+(2*q-N)**2)
            assert A[0][0]-F(S,3)==F(C-2*U,6)
            assert residual(w)>=lo>0
            count+=1
    if N%2==0: assert residual(weights(N,N//2,N//2))==lo
    else:
        ws=[weights(N,p,q) for p in [N//2,N//2+1] for q in [N//2,N//2+1]]
        w=[sum(F(a[i],4) for a in ws) for i in range(6)]
        assert residual(w)==F(3,2*(Smax-1)**2)
print('PASS',count,'occupation states; even balanced equality, odd symmetric mixtures, N=0..40')
