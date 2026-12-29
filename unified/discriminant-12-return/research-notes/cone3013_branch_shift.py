"""First jet of exact curvature functional at the certified stationary root.
Fixedpoint interval AD; lambda held fixed since its tangent first jet vanishes there.
"""
import cone3012_root_frequency_curvature as C
from cone2988_stationary_krawczyk import I,S,evalall
from fractions import Fraction as F
from itertools import permutations
class J:
    def __init__(self,v=0,d=None):
        self.v=v if isinstance(v,I) else I(v);self.d=d if d is not None else [I() for _ in range(3)]
    @classmethod
    def raw(cls,a,b=None):return cls(I.raw(a,b))
    @classmethod
    def rat(cls,a,b):return cls(I.rat(a,b))
    def __add__(self,y):
        y=wrap(y);return J(self.v+y.v,[a+b for a,b in zip(self.d,y.d)])
    __radd__=__add__
    def __neg__(self):return J(-self.v,[-a for a in self.d])
    def __sub__(self,y):return self+-wrap(y)
    def __rsub__(self,y):return wrap(y)+-self
    def __mul__(self,y):
        y=wrap(y);return J(self.v*y.v,[a*y.v+self.v*b for a,b in zip(self.d,y.d)])
    __rmul__=__mul__
    def __truediv__(self,y):
        y=wrap(y);v=self.v/y.v;return J(v,[(a-v*b)/y.v for a,b in zip(self.d,y.d)])
def wrap(x):return x if isinstance(x,J) else J(x)
def dot(a,b):return sum((x*y for x,y in zip(a,b)),J())
def mv(A,v):return [dot(a,v) for a in A]
def matmul(A,B):return [[dot(a,b) for b in zip(*B)] for a in A]
def det(A):
    n=len(A);v=J()
    for p in permutations(range(n)):
        t=J((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
        for i in range(n):t*=A[i][p[i]]
        v+=t
    return v
def inv3(A):
    d=det(A);assert A[0][0].v.a>0 and det([r[:2] for r in A[:2]]).v.a>0 and d.v.a>0
    return [[det([[A[k][l] for l in range(3) if l!=i] for k in range(3) if k!=j])*((-1)**(i+j))/d for j in range(3)] for i in range(3)]
def main():
    q0=C.root();q=[J(x,[I(int(i==j)) for j in range(3)]) for i,x in enumerate(q0)]
    # Reuse scalar expressions with forward interval jets.
    C.I=J;C.dot=dot;C.mv=mv;C.matmul=matmul
    fs=C.load('cone3011_retarded_moments_n2.txt');m,d,n=C.tr(C.frame(q));Dmax=max(f.degree(fs[0].gens[0]) for f in fs);W=[[C.rat(x) for x in row] for row in C.gram(Dmax).tolist()]
    G=[[[[J() for j in range(4)] for i in range(4)] for j in range(3)] for k in range(3)]
    for R in C.rolls():
        M=[C.evalpair(f,mv(C.tr(R),m),mv(C.tr(R),d),mv(C.tr(R),n),Dmax) for f in fs]
        for i in range(3):
            for j in range(3):G[i][j]=C.add(G[i][j],C.fullgram(M[i],M[j],W))
    H=G[0][0];K=C.sub(G[1][0],G[0][1]);L=C.sub(G[1][1],C.sc(C.add(G[0][2],G[2][0]),J.rat(1,2)))
    la=q[3];A=[[H[i][j]-(la if i==j else 0) for j in range(1,4)] for i in range(1,4)]
    B=inv3(A);v=[J(1)]+mv(B,[-H[i][0] for i in range(1,4)]);n=dot(v,v);Kv=mv(K,v)
    c=(dot(v,mv(L,v))-dot(Kv[1:],mv(B,Kv[1:])))/n
    print('curvature coefficient interval',c.v.show())
    print('tangent gradient intervals',[a.show() for a in c.d])
    print('gradient endpoint integer numerators / 2^160',[(a.a,a.b) for a in c.d])
    from cone2988_stationary_krawczyk import inv3 as invI,mv as mvI
    _,jac,_,n0=evalall(q0)
    H0=[[jac[i][j]/n0 for j in range(3)] for i in range(3)]
    shift=mvI(invI(H0),[-a for a in c.d])
    print('branch q tangent shift coefficient per omega^2',[a.show() for a in shift])
    print('shift endpoint integers / 2^160',[(a.a,a.b) for a in shift])
    assert all(a.a*a.b>0 for a in shift)
if __name__=='__main__':main()
