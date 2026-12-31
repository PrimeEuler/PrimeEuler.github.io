"""Cofactor-preserving bound on analytic-entry determinant perturbation.
All arithmetic following the outward binary80 polynomial computation is exact."""
from cone3069_degree8_remainder import *
from itertools import combinations
def readcof():
    C={};T={};seen=set()
    for line in Path('cone3084_aligned_cofactors.txt').read_text().splitlines():
        i,j,k,*z=line.split();i,j,k=map(int,(i,j,k));key=i,j
        assert (i,j,k) not in seen;seen.add((i,j,k))
        if k<0:T[key]=F(sum(ri('0x0p+0',w).b for w in z),S)
        else:C.setdefault(key,{})[M12[k]]=Z(ri(*z[:2]),ri(*z[2:]))
    assert len(C)==len(T)==10 and all(len(P)==1820 for P in C.values())
    return C,T
def bins(P,maxd):
    return tuple(sum(ab(v.r)+ab(v.i) for e,v in P.items() if sum(e)==k) for k in range(maxd+1))
class Bound:
    def __init__(self,data):
        self.data=data
        H,t,*_=data
        C,T=readcof()
        self.C,self.T=C,T
        self.P={k:bins(v,8) for k,v in H.items() if k!=(4,4)}
        self.Q={k:bins(v,12) for k,v in C.items()}
        self.E={k:F(sum(t[k]),S) for k in self.P}
        self.perms=tuple(tuple(tuple(sorted((i,j))) for i,j in enumerate(p)) for p in permutations(range(4)))
        self.subs=[s for n in range(2,5) for s in combinations(range(4),n)]
    def terms(self,r):
        def norm(B):return sum(x*r**k for k,x in enumerate(B))
        p={ij:norm(b) for ij,b in self.P.items()}
        q={ij:norm(b)+self.T[ij]*r**13 for ij,b in self.Q.items()}
        # D det(P)[E] = sum_{i,j} cof(P)_ij E_ij.
        # Lower triangle conjugates the upper triangle, so count offdiagonals twice.
        linear=sum((1 if i==j else 2)*q[i,j]*self.E[i,j] for i,j in q)
        # Multilinearity: all remaining terms have >=2 E factors.
        nonlinear=F(0)
        for ix in self.perms:
            for s in self.subs:
                a=r**(9*(len(s)-1))
                for k,key in enumerate(ix):a*=self.E[key] if k in s else p[key]
                nonlinear+=a
        return linear,nonlinear
    def __call__(self,r):
        li,hi=self.terms(r)
        _,old,_=rem8(self.data,r)
        return min(old,li+hi)+self.data[-1]*r**4
if __name__=='__main__':
    d=extended8(True);b=Bound(d)
    for r in [F(1),F(31,32),F(7,8),F(13,16)]:
        _,old,extra=rem8(d,r);li,hi=b.terms(r)
        print('rho',float(r),'old entry cap',float(old),'cofactor linear',float(li),'higher',float(hi),'degree12 remainder cap',float(b(r)),'ratio new/old entry',float((li+hi)/old))
    print('cofactor contributions at rho=1')
    for (i,j),v in b.Q.items():
        print(i,j,'constant cofactor',float(v[0]),'total cofactor',float(sum(v)+b.T[i,j]),'entry tail',float(b.E[i,j]),'contribution',float((1 if i==j else 2)*(sum(v)+b.T[i,j])*b.E[i,j]))
