"""Independent numerical Gram/first-jet comparison at aligned and separated points.
Not part of the interval proof; independent Gauss implementation in G3014."""
import numpy as np
import cone3014_retarded_branch as R
import cone3025_quad_crossing as C
from cone2988_stationary_krawczyk import I,S
from fractions import Fraction as F
def ji(x):
    f=F(str(x))*S
    return I.raw(f.__floor__(),f.__ceil__())
def mid(z):return complex(float(z.r.mid()),float(z.i.mid()))
def mat(g):return np.array([[mid(z) for z in row] for row in g])
def ref(p):
    a=R.compact(2,p[:4],p[4]);return a.conj().T @ a
R.setup(24)
C.EXEC='./cone3022_retarded_interval'
for p in (np.array([.0799,-.0769,-.9002,1.,.007]),np.array([.12950,-.04329,-1.08425,.91171,.00689])):
    g,d,dd,tail=C.gram([ji(x) for x in p])
    err=np.max(abs(mat(g)-ref(p)))
    diffs=[]
    for j in range(5):
        h=1e-5;dx=np.eye(5)[j]*h
        if j==3 and p[3]==1:continue # one-sided derivative is not the central diagnostic
        diffs.append(float(np.max(abs(mat(d[j])-(ref(p+dx)-ref(p-dx))/(2*h)))))
    print('point',*p,'Gram discrepancy',err,'first derivative discrepancies',diffs,'sigma',R.sig(2,p[:4],p[4]),tail,flush=True)
    assert err<1e-13 and max(diffs)<1e-7
