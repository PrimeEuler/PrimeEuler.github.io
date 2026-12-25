"""Exact quadratic homogeneous invariant-ratio identities recovering k_x.
Modular pivots select independent products only; all inverse identities are exact.
Cyclic symmetry yields formulas for k_y,k_z. No denominator coverage claim here."""
import sympy as s
import numpy as np
from itertools import combinations_with_replacement
from sympy.polys.matrices import DomainMatrix
from cone2866_direction_polynomial import plucker,reduce,x,y,z
def matrix(P):
    mon=sorted(set().union(*(p.monoms() for p in P)))
    ds=[p.as_dict() for p in P]
    return s.Matrix([[d.get(m,0) for d in ds] for m in mon])
def piv(A,p=65521):
    A=np.array(A.tolist(),dtype=np.int64)%p
    m,n=A.shape;i=0;inds=[]
    for j in range(n):
        ix=np.flatnonzero(A[i:,j])
        if not len(ix):continue
        k=i+ix[0];A[[i,k]]=A[[k,i]];A[i]=(A[i]*pow(int(A[i,j]),-1,p))%p
        A[i+1:]=(A[i+1:]-A[i+1:,j,None]*A[i,None,:])%p
        inds.append(j);i+=1
        if i==m:break
    return inds
def inverse_x():
    ps=plucker();pairs=list(combinations_with_replacement(range(15),2))
    prod=[reduce(ps[i]*ps[j]) for i,j in pairs]
    ix=piv(matrix(prod));prod=[prod[i] for i in ix];pairs=[pairs[i] for i in ix]
    A=matrix(prod+[reduce(p*s.Poly(x,x,y,z)) for p in prod])
    N=DomainMatrix.from_Matrix(A).nullspace().to_Matrix()
    assert A*N.T==s.zeros(A.rows,N.rows)
    assert len(prod)==105 and N.rows==8
    den=[];num=[];ratios=[]
    for i in range(N.rows):
        a=list(-N[i,:len(prod)]);b=list(N[i,len(prod):])
        Q=sum((c*f for c,f in zip(b,prod)),s.Poly(0,x,y,z))
        R=sum((c*f for c,f in zip(a,prod)),s.Poly(0,x,y,z))
        assert not Q.is_zero and reduce(x*Q)==R
        g,Q=Q.primitive();den.append(Q);num.append(R.exquo(s.Poly(g,x,y,z)))
        ratios.append(([s.Rational(c,g) for c in a],[s.Rational(c,g) for c in b]))
    # LLL change of basis in denominator coefficient space.
    mon=sorted(set().union(*(p.monoms() for p in den)))
    D=s.Matrix([[p.as_dict().get(m,0) for m in mon] for p in den])
    B,U=D.lll_transform(delta=s.Rational(3,4))
    assert B==U*D and abs(U.det())==1
    out=[];reduced_ratios=[]
    A0=s.Matrix([a for a,b in ratios]);B0=s.Matrix([b for a,b in ratios])
    A1=U*A0;B1=U*B0
    for i,row in enumerate(B.tolist()):
        p=s.Poly.from_dict(dict(zip(mon,row)),(x,y,z));assert not p.is_zero
        g,q=p.primitive();out.append(q)
        ar=[v/g for v in A1[i,:]];br=[v/g for v in B1[i,:]]
        R=sum((c*f for c,f in zip(ar,prod)),s.Poly(0,x,y,z))
        Q=sum((c*f for c,f in zip(br,prod)),s.Poly(0,x,y,z))
        assert (Q-q).is_zero and (reduce(x*Q)-R).is_zero
        reduced_ratios.append((ar,br))
    print('selected products',len(prod),'exact null identities',N.rows,'reduced denominator degrees',[p.total_degree() for p in out],flush=True)
    return pairs,reduced_ratios,out
if __name__=='__main__':
    pairs,ratios,den=inverse_x()
    # All denominators are exact combinations of degree-two invariant products.
    print('max coefficient digits',max(len(str(abs(v))) for p in den for v in p.coeffs()))
    print('all eight exact rational k_x identities verified modulo sphere')
