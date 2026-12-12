import numpy as np
from scipy.linalg import expm
from math import sinh
x,y,z=np.eye(3)

def screen(n):
    return np.column_stack((np.cross(z,n),z))

def boost(n,a):
    K=np.zeros((4,4)); K[0,1:]=n; K[1:,0]=n
    return expm(-a*K)

def mirror(n,m):
    v=(n-m)/np.linalg.norm(n-m)
    R=np.eye(3)-2*np.outer(v,v)
    assert np.allclose(R@n,m)
    return -R

Mxy=mirror(x,y); Myx=mirror(y,x)
Jxy=screen(y).T@Mxy@screen(x)
Jyx=screen(x).T@Myx@screen(y)
assert np.allclose(Jxy,np.diag([1,-1]))
assert np.allclose(Jyx,Jxy)
# Receiver mirrors both send output into +z; common detector axes x,y.
D=np.column_stack((x,y))
RA=D.T@mirror(y,z)@screen(y)
RB=D.T@mirror(x,z)@screen(x)
JA=RA@Jxy; JB=RB@Jyx
C=JB.T@JA # flat apparatus comparison
assert np.allclose(C.T@C,np.eye(2))
count=0; err=0.; maxhol=0.
for a in (.01,.1,.25,.5,1,2,3):
 for b in (.01,.1,.25,.5,1,2,3):
    def prop(n,t):
        E=np.vstack((np.zeros((1,2)),screen(n)))
        F=boost(n,t)@E
        assert np.allclose(F,E,atol=1e-12)
        return E.T@F
    A=RA@prop(y,b)@Jxy@prop(x,a)
    B=RB@prop(x,a)@Jyx@prop(y,b)
    err=max(err,np.max(np.abs(B.T@A-C)))
    assert np.allclose(B.T@A,C,atol=1e-12)
    assert np.allclose(C.T@B.T@A,np.eye(2),atol=1e-12)
    W=np.linalg.solve(boost(x,a)@boost(y,b),boost(y,b)@boost(x,a))
    deficit=2*sinh(a/2)**2*sinh(b/2)**2
    assert np.isclose(np.trace(W),(2-2*deficit)**2,atol=1e-7)
    maxhol=max(maxhol,deficit); count+=1
print('PASS',count,'path pairs; max screen residual',err,'max spin deficit',maxhol)
print('JA',JA,'JB',JB,'relative apparatus',C,sep='\n')
