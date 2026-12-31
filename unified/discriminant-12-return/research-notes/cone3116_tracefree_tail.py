"""Use trace-free projection at the physical endpoints k^2=p^2=q^2=1.
Polynomial extension off endpoint still has the same parity components."""
from cone3109_amgm_tail import monsq,sqrtup,rows,S
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
from pathlib import Path
old=[int(l.split()[1]) for l in Path('cone3115_tensor_tail_table.txt').read_text().splitlines()]
with open('cone3116_tracefree_tail_table.txt','w') as out:
    for k in range(7):
        C=defaultdict(lambda:[[0,0] for i in range(5)])
        for x,y,z,e,r,im,j,a,b in rows:
            if j>k:
                v=C[x,y,z,r,im][e];v[0]+=a;v[1]+=b
        R=defaultdict(F)
        for (x,y,z,r,im),v in C.items():
            # ||C-tr(C)I/3||_F^2; convex quadratic maximum on corners.
            diag=max(F(2*(a*a+b*b-a*b),3*S*S) for a,b in product(v[0],v[2]))
            off=sum(F(max(abs(a),abs(b))**2,2*S*S) for a,b in (v[i] for i in (1,3,4)))
            f=sqrtup(diag+off);f2=sqrtup(2*(diag+off))
            e=(x,y,z);m=sqrtup(monsq(e))
            g=sqrtup(sum(a*a*monsq(tuple(b-int(j==i) for j,b in enumerate(e))) for i,a in enumerate(e) if a))
            R[r,im,0]+=m*f2;R[r,im,1]+=g*f2+2*m*f
        n=int(sqrtup(4*sum(v*v for v in R.values()),S)*S)
        chosen=min(n,old[k])
        print(k,chosen,float(F(chosen,S)),sum(row[6]<=k for row in rows),file=out)
        print('order',k,'tracefree',float(F(n,S)),'tensor',float(F(old[k],S)),'selected',float(F(chosen,S)))
