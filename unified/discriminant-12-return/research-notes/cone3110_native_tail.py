"""Compute a second independent geometric bound before eliminating k_z^2."""
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from cone3109_amgm_tail import bounds,sqrtup,S
# Use same exact projection, but retain native monomials for tail bounds only.
src=Path('cone3097_projected_orders.py').read_text()
exec(src[:src.index('# coefficients for terms in z^2')])
rows=[]
# Imported S in projection is 2^160; conversion below must use that denominator.
S160=S;assert S160==1<<160;S=1<<60
for key,v in sorted(C.items()):
    if v.absup():rows.append((*key,v.a//(S160>>60),-((-v.b)//(S160>>60))))
with open('cone3110_native_orders.txt','w') as out:
    for x in rows:print(*x,file=out)
prev=[int(l.split()[1]) for l in Path('cone3109_amgm_tail_table.txt').read_text().splitlines()]
with open('cone3110_native_tail_table.txt','w') as out:
    for k in range(7):
        W=defaultdict(lambda:[0,0])
        for x,y,z,e,r,im,j,a,b in rows:
            if j>k:
                v=W[x,y,z,e,r,im];v[0]+=a;v[1]+=b
        D=defaultdict(F)
        for (x,y,z,e,r,im),(a,b) in W.items():
            m,g=bounds((x,y,z));v=F(max(abs(a),abs(b)),S)
            D[r,im,0]+=v*m;D[r,im,1]+=v*g
        z=int(sqrtup(8*sum(v*v for v in D.values()),S)*S)
        n=min(prev[k],z)
        print(k,n,float(F(n,S)),sum(row[6]<=k for row in rows),file=out)
        print('order',k,'native',float(F(z,S)),'reduced',float(F(prev[k],S)),'selected',float(F(n,S)))
