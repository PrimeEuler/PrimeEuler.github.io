"""Group both polarizations by symmetric tensor Frobenius norm.
Works on the interpolation ball between endpoints; odd divided differences
remain continuous at s=0. All bounds are rational or upward dyadic."""
from cone3109_amgm_tail import monsq,sqrtup,rows,S
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
old=[int(l.split()[1]) for l in Path('cone3109_amgm_tail_table.txt').read_text().splitlines()]
with open('cone3115_tensor_tail_table.txt','w') as out:
    for k in range(7):
        C=defaultdict(lambda:[0,0])
        for x,y,z,e,r,im,j,a,b in rows:
            if j>k:
                v=C[x,y,z,r,im,e];v[0]+=a;v[1]+=b
        D=defaultdict(F)
        for (x,y,z,r,im,e),(a,b) in C.items():
            v=F(max(abs(a),abs(b)),S)
            # e=(xx,xy,yy,xz,yz); off-diagonal matrix entries v/2.
            D[x,y,z,r,im]+=v*v*(1 if e in (0,2) else F(1,2))
        R=defaultdict(F)
        for (x,y,z,r,im),csq in D.items():
            e=(x,y,z)
            m=sqrtup(monsq(e))
            g=sqrtup(sum(a*a*monsq(tuple(b-int(j==i) for j,b in enumerate(e))) for i,a in enumerate(e) if a))
            f=sqrtup(csq);f2=sqrtup(2*csq)
            R[r,im,0]+=m*f2
            R[r,im,1]+=g*f2+2*m*f
        # Polarizations already jointly bounded; four rolls.
        n=int(sqrtup(4*sum(v*v for v in R.values()),S)*S)
        chosen=min(n,old[k])
        print(k,chosen,float(F(chosen,S)),sum(row[6]<=k for row in rows),file=out)
        print('order',k,'tensor',float(F(n,S)),'scalar',float(F(old[k],S)),'selected',float(F(chosen,S)))
