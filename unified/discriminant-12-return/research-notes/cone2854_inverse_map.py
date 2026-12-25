"""Static normalized six-coefficient inverse map, polynomial and numeric basis."""
import sympy as s
import numpy as np
from cone2848_oblique_transfer import basis
from cone2843_frame_frequency import ds,noise,projector
Rs=[np.roll(np.eye(3,dtype=int),i,axis=0) for i in range(3)]
def high(k,E):
    x,y,z=k;xx,xy,yy,xz,yz=E[0,0],E[0,1],E[1,1],E[0,2],E[1,2]
    return [-xx*z-4*xy*y*z+xz*x+xz*y*y+xz-2*yy*x*z-2*yy*z+2*yz*x*y+2*yz*y,
                    -xx*y*z+xy*x*z+xy*z+xz*x*y+xz*y-yz*x*x-2*yz*x-yz]
def lab(k,E):
    return np.array([val for R in Rs for val in high(R.T@k,R.T@E@R)])
def design(theta,phi):
    k,Es=basis(theta,phi)
    return np.column_stack([lab(k,E) for E in Es])
# noise-weighted compact equivalent of static 12-ray projection/plane:
# even and odd columns orthogonal, norm after 2h³/3 scaling.
W0=projector(3)@(np.column_stack([ds**4,ds**5])/noise[:,None])*(2*.5**3/3)
weights=np.tile(np.linalg.norm(W0,axis=0),3)/np.sqrt(3)
def weighted(theta,phi):
    return weights[:,None]*design(theta,phi)
def sym_map(k,E):
    ans=[]
    for R in Rs:
        R=s.Matrix(R)
        ans+=high(R.T*k,R.T*E*R)
    return s.Matrix(ans)
def stereo(u,v):
    d=1+u*u+v*v
    k=s.Matrix([2*u,2*v,1-u*u-v*v])/d
    p=s.Matrix([1-u*u+v*v,-2*u*v,-2*u])/d
    q=s.Matrix([-2*u*v,1+u*u-v*v,-2*v])/d
    return k,p*p.T-q*q.T,p*q.T+q*p.T
def axis_design():
    mats=[]
    for j in range(3):
        for sg in (1,-1):
            k=s.eye(3)[:,j]*sg
            p=s.eye(3)[:,(j+1)%3]
            q=sg*s.eye(3)[:,(j+2)%3]
            mats.append((str(sg)+'xyz'[j],s.Matrix.hstack(sym_map(k,p*p.T-q*q.T),sym_map(k,p*q.T+q*p.T))))
    return mats
if __name__=='__main__':
    u,v,A,B=s.symbols('u v A B',real=True)
    k,Ep,Ec=stereo(u,v);C=sym_map(k,A*Ep+B*Ec)
    J=C.jacobian([u,v,A,B])
    for vals in [(0,0,1,0),(0,0,0,1),(s.Rational(1,3),s.Rational(1,4),2,3)]:
        j=J.subs(dict(zip((u,v,A,B),vals)))
        print('exact Jacobian at',vals,'rank',j.rank())
        from itertools import combinations
        for rows in combinations(range(6),4):
            det=s.factor(j[list(rows),:].det())
            if det!=0:
                print('nonzero minor rows',rows,'det',det);break
    assert j.rank()==4
    mats=axis_design()
    for name,M in mats:print('axis',name,'matrix',list(map(list,M.tolist())))
    for i,(a,M) in enumerate(mats):
        for b,N in mats[i+1:]:
            G=M.row_join(-N)
            if G.rank()<4:
                print('EXACT axis ambiguity',a,b,'intersection basis',G.nullspace())
                for tmp in G.nullspace():assert M*tmp[:2,0]==N*tmp[2:,0] and M*tmp[:2,0]!=s.zeros(6,1)
