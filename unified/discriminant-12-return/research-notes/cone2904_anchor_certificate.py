"""Sharpen G2903 anchored certificate by exact low-degree ideal membership.
Numerics only choose sparse multipliers; exact rational C X=B verifies them.
"""
import sympy as s
from sympy.polys.matrices import DomainMatrix
import numpy as np
from scipy.optimize import linprog
from fractions import Fraction as F
from cone2899_static_quartic import u,v,D,static_reduced
radius=F(2)
def norm(poly):
    return sum(abs(F(c))*radius**sum(m) for m,c in s.Poly(poly,u,v,domain=s.QQ).terms())
def solve(C,B,inds=None):
    if inds is None:inds=list(range(C.cols))
    U=C[:,inds];T,piv=DomainMatrix.from_Matrix(U.row_join(B)).rref()
    if any(i>=U.cols for i in piv):return None
    T=T.to_Matrix();X=s.zeros(C.cols,B.cols)
    for i,j in enumerate(piv):X[inds[j],:]=T[i,-B.cols:]
    assert C*X==B
    return X
def best(C,B,weights,base):
    c=np.asarray(C.tolist(),float);b=np.asarray(B.tolist(),float)[:,0];w=np.asarray([float(v) for v in weights])
    c=c/w[None,:];row=np.maximum(np.max(np.abs(c),axis=1),np.abs(b));row[row==0]=1
    c/=row[:,None];b/=row
    opt=linprog(np.ones(2*C.cols),A_eq=np.c_[c,-c],b_eq=b,bounds=(0,None),method='highs')
    if not opt.success:return base
    z=np.abs(opt.x[:C.cols]-opt.x[C.cols:]);ix=list(np.argsort(-z));k=max(1,int((z>1e-8).sum()))
    for n in (k,min(C.cols,k+6),C.cols):
        X=solve(C,B,ix[:n])
        if X is not None:
            cost=lambda x:sum(w*abs(F(a)) for w,a in zip(weights,x))
            return X if cost(X)<cost(base) else base
    return base
def main():
    M=static_reduced();u0=s.Rational(2,7);v0=-s.Rational(1,3);A0=s.Matrix([2,3]);Y=(M*A0).subs({u:u0,v:v0}).applyfunc(s.cancel)
    weights2=[s.Rational(14648519,6953463036),s.Rational(2357973,285047695)]
    assert sum(t*t*weights2[j%2] for j,t in enumerate(Y[:6]))<s.Rational(2,5)**2
    assert (F(2,5)+F(1,64))/F(3,125)<18
    assert (F(3,2)**2+F(5,2)**2)>F(16,5**4)*18**2/2
    assert 2*(F(2,5)*64+1)/F(3,125)<2300
    rows=[(M[3,:],Y[3],1),(M[5,:]-M[3,:],Y[5]-Y[3],2)]
    rows += [((D**2*M[i,:]).applyfunc(s.cancel),D**2*Y[i],D**2) for i in (0,2,4,6)]
    fs=[];cs=[]
    for R,y,m in rows:
        fs.append(s.Poly(s.cancel((R*A0)[0]-y),u,v,domain=s.QQ))
        cs.append(32*(norm(m)+sum(norm(z) for z in R)))
    globalbest=None
    for d in range(5,11):
        mons=[(i,j) for i in range(d+1) for j in range(d+1-i)];ind={m:i for i,m in enumerate(mons)}
        cols=[(n,i,j) for n,P in enumerate(fs) for i in range(d-P.total_degree()+1) for j in range(d-P.total_degree()+1-i)]
        C=s.zeros(len(mons),len(cols))
        for k,(n,i,j) in enumerate(cols):
            for (a,b),c in fs[n].terms():C[ind[(a+i,b+j)],k]=c
        B=s.zeros(len(mons),2);B[ind[(1,0)],0]=1;B[ind[(0,0)],0]=-u0;B[ind[(0,1)],1]=1;B[ind[(0,0)],1]=-v0
        X=solve(C,B)
        if X is None:print('degree',d,'unresolved',flush=True);continue
        weights=[cs[n]*radius**(i+j) for n,i,j in cols]
        Z=s.Matrix.hstack(*[best(C,B[:,j],weights,X[:,j]) for j in range(2)])
        assert C*Z==B
        bounds=[sum(w*abs(F(a)) for w,a in zip(weights,Z[:,j])) for j in range(2)]
        print('degree',d,'equations/columns',C.shape,'multipliers coordinate bounds',list(map(float,bounds)),flush=True)
        if globalbest is None or sum(bounds)<sum(globalbest):globalbest=bounds
        if d>=8:break # stop once short certificate available
    assert globalbest is not None
    Kd=max(F(2300),36*sum(globalbest));Ke=42+289*Kd
    A=2*(F(5059,250)*Ke+F(45109,1000)*Kd);B=2*(7776*Ke+24624*Kd)
    j=0
    while A*F(1,10**j)+B*F(1,10**(2*j))>=F(1,2):j+=1
    print('exact checked anchor md/eps upper',float(Kd),'e/eps upper',float(Ke))
    print('anchored halfwidth 1e-'+str(j),'contraction',float(A*F(1,10**j)+B*F(1,10**(2*j))))
if __name__=='__main__':main()
