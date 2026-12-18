"""Frozen K4 pole obstruction and exact 3+5 compact/noncompact Lie closure.
Uses analytic identities from v15.2543/2671/2684 and comparator v15.2598.
No alteration of frozen sources or parameters.
"""
import sympy as s
import numpy as np
from itertools import combinations
from math import sqrt
Q=s.Rational;I=s.eye(3)
a,b,c,d,e=s.symbols('a b c d e',real=True)
M=s.Matrix([[a,b,c],[b,d,e],[c,e,-a-d]])
x,y,z=s.symbols('x y z',real=True);q=s.Matrix([x,y,z]);L=q.dot(q)
stf=lambda T:T-s.trace(T)/3*I
D=stf(q*(M*q).T+(M*q)*q.T)
A=3*L*M-Q(3,2)*D
assert s.simplify(A*q-(Q(3,2)*L*I-q*q.T/2)*(M*q))==s.zeros(3,1)
print('exact divergence closure: C A = (3 L I/2 - qq^T/2) C')
# Trace-contracted scalar closed oscillator has same eigenvalue L.
assert s.simplify(q.dot(A*q)-L*q.dot(M*q))==0
print('exact scalar double-divergence eigenvalue L')
# Exact source-free transfer in conformal time xi=sqrt3*s.
# H_0(x)=1/(d0-x); H_ext has an extra zero and two poles when b>0.
w,d0,d1,o,g=s.symbols('w d0 d1 o g',real=True)
N=o-w;D0=(d0-w);D1=(d1-w)*(o-w)-g*w
num=s.expand(N*D0-D1)
assert s.factor(num-(d0-d1)*(o-w)-g*w)==0
print('equality numerator',s.factor(num),'coefficient equations (constant, linear)',[s.expand(num).coeff(w,k) for k in (0,1)])
assert s.solve([num.coeff(w,0),num.coeff(w,1)],(d1,g))=={d1:d0,g:0}
assert D1.subs(w,o)==-g*o
# For positive omega squared and g, determinant signs at x=0,Omega²,+inf give interlacing.
for lam,k2,o0 in [(Q(1,3),1,Q(1,3)),(Q(1,2),4,Q(1,3)),(Q(1,3),9,1),(Q(1,2),1,4)]:
    d_=Q(1,3)+lam*k2;g_=(1-lam)*k2
    pol=s.expand(D1.subs({d1:d_,o:o0,g:g_}))
    assert s.gcd(pol,o0-w)==1
    roots=sorted(map(float,s.solve(pol,w)));r0,r1=roots
    assert 0<r0<float(o0)<r1
    residue=[(float(o0)-r0)/(r1-r0),(r1-float(o0))/(r1-r0)]
    assert min(residue)>0 and abs(sum(residue)-1)<1e-14
    print('pole example lambda,k²,Omega²',lam,k2,o0,'frozen omega²',float(d_),'extended omega²',roots,'positive residues',residue)
# Native compact dual sl(3,R)=A+S and su(3)=A+iS.
E=lambda i,j:s.eye(3)[:,i]*s.eye(3)[j,:]
skews=[E(i,j)-E(j,i) for i,j in [(0,1),(0,2),(1,2)]]
syms=[s.diag(1,-1,0),s.diag(1,1,-2)]+[E(i,j)+E(j,i) for i,j in [(0,1),(0,2),(1,2)]]
B=skews+[s.I*T for T in syms]
Breal=skews+syms
flat=lambda T:s.Matrix(list(T))
emb=s.Matrix.hstack(*(flat(T) for T in B))
emr=s.Matrix.hstack(*(flat(T) for T in Breal))
assert emb.rank()==emr.rank()==8
for T in B:assert T.H==-T and s.trace(T)==0
def comm(X,Y):return X*Y-Y*X
cols=[];noncompact_cols=[]
for i,X in enumerate(B):
    adX=[];adR=[]
    for j,Y in enumerate(B):
        u=emb.gauss_jordan_solve(flat(comm(X,Y)))[0]
        v=emr.gauss_jordan_solve(flat(comm(Breal[i],Breal[j])))[0]
        assert all(z.is_real for z in u)
        if i<3 and j<3: assert all(z==0 for z in u[3:])
        elif i>=3 and j>=3:assert all(z==0 for z in u[3:]) and u==-v
        else:assert all(z==0 for z in u[:3]) and u==v
        adX.append(u);adR.append(v)
    cols.append(s.Matrix.hstack(*adX));noncompact_cols.append(s.Matrix.hstack(*adR))
assert s.Matrix.hstack(*cols).rank()==8
print('exact su3/sl3 compact dual: 64 brackets checked, all 8 independent, commutators span 8')
# Positive invariant inner product -tr(XY), and no invariant STF/vector grading.
metric=s.Matrix(8,8,lambda i,j:-s.trace(B[i]*B[j]))
assert metric==s.diag(2,2,2,2,6,2,2,2)
for G in cols:assert G.T*metric+metric*G==s.zeros(8)
Pi=s.diag(0,0,0,1,1,1,1,1)
ranks=[(Pi*G-G*Pi).rank() for G in cols]
assert ranks[:3]==[0]*3 and min(ranks[3:])>0
print('invariant metric; principal STF/vector grading commutator ranks',ranks)
# Lie algebra intertwiners of full adjoint action must be scalar, directly solve.
dvars=s.symbols('d0:64');A0=s.Matrix(8,8,dvars)
eqs=list(sum((list(A0*G-G*A0) for G in cols),[]))
lin=s.linear_eq_to_matrix(eqs,dvars)[0]
assert lin.rank()==63
print('adjoint centralizer dimension',64-lin.rank())
# Pole count frozen vs complementary for arbitrary nonzero q, using actual shifted frozen gap.
basis=[np.diag([1.,-1.,0.])/sqrt(2),np.diag([1.,1.,-2.])/sqrt(6)]
for i,j in [(0,1),(0,2),(1,2)]:
    T=np.zeros((3,3));T[i,j]=T[j,i]=1/sqrt(2);basis.append(T)
basis=np.array(basis);rng=np.random.default_rng(2706);e=0.
for it in range(100):
    qv=rng.normal(size=3);k=qv@qv;C=(basis@qv).T
    K=k*np.eye(5)-C.T@C+np.eye(5)/3
    G=C # g=c0 at saturation, chosen Omega²=1/3
    O=1/3
    full=np.block([[K+G.T@G,-sqrt(O)*G.T],[-sqrt(O)*G,O*np.eye(3)]])
    eig=np.linalg.eigvalsh(full);expected=[1/3+k]*2
    for lam,mult in [(1/3,1),(1/2,2)]:
        d_=1/3+lam*k;b_=(1-lam)*k
        r=d_+O+b_;di=sqrt(r*r-4*d_*O)
        a_=2*d_*O/(r+di);bhi=(r+di)/2
        expected.extend([a_,bhi]*mult)
    e=max(e,max(abs(eig-np.sort(expected))))
    assert min(eig)>0
assert e<1e-11
print('100 shifted frozen-gap comparator 8D eigencontrols max',e)
