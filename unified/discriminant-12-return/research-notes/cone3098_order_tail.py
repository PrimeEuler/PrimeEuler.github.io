"""Uniform omitted projected-order bound on the physical chart.
Works on both canonical charts, all t in [-1,1], including s=0."""
from fractions import Fraction as F
from collections import defaultdict
from math import isqrt
from pathlib import Path
S=1<<60
rows=[list(map(int,l.split())) for l in Path('cone3097_projected_orders.txt').read_text().splitlines()]
for k in range(7):
    D=defaultdict(lambda:F(0))
    for x,y,z,e,r,im,j,a,b in rows:
        if j<=k:continue
        v=F(max(abs(a),abs(b)),S)
        D[r,im,0]+=v;D[r,im,1]+=v*(x+y+z+2)
    # 4 rolls, two tensor polarizations, real/imag separately; parity columns a,b.
    F2=8*sum(v*v for v in D.values())
    # ceil sqrt at fixedpoint scale
    a=isqrt((F2.numerator*S*S)//F2.denominator)
    while F(a*a,S*S)<F2:a+=1
    print(k,a,float(F(a,S)),len([x for x in rows if x[6]<=k]))
