"""Non-certifying sampled singular-value control; exact interval Frobenius
comparison for the sparse/full pointwise matrix difference."""
import numpy as np,subprocess
from pathlib import Path
from fractions import Fraction as F
pts=[]
for fn in ('cone3102_records.txt','cone3104_records.txt'):
    rows=[l.split() for l in Path(fn).read_text().splitlines() if l.split()[1]=='P']
    for k in range(32):
        q=rows[(2*k+1)*len(rows)//64];ch=int(q[2]);m=[F(float.fromhex(x)) for x in q[4:8]];w=[F(float.fromhex(x)) for x in q[8:12]]
        pts.append((ch,*m))
        pts.append((ch,*(a+b*((-1)**(k+j)) for j,(a,b) in enumerate(zip(m,w)))))
for c in (0,2):
    for t in (-1,1):pts.append((c,F(1,4),F(-1,2),F(3,4),F(t)))
inp=''.join(str(q[0])+' '+' '.join(str(float(x)) for x in q[1:])+'\n' for q in pts)
s=subprocess.run(['./cone3108_probe'],input=inp,text=True,capture_output=True,check=True).stdout
a=np.fromstring(s,sep=' ').reshape(len(pts),2,32,4,4)
# check upper bound for pointwise difference with exact Fraction interval radii.
u=F(868706653736001,1<<60);maximum=0;worst=1
for i in range(len(pts)):
    A,B=a[i]
    upper=F(0)
    for x,y in zip(A.reshape(-1,4),B.reshape(-1,4)):
        for j in (0,1):
            upper+=(abs(F(float(x[j]))-F(float(y[j])))+F(float(x[j+2]))+F(float(y[j+2])))**2
    assert upper<=u*u;maximum=max(maximum,float(upper)**.5)
    if i<128:
        sv=np.linalg.svd(B[:,:,0]+1j*B[:,:,1],compute_uv=False)[-1]
        worst=min(worst,float(sv));assert sv>.000377
print('points',len(pts),'exact interval difference bound maximum',maximum,'uniform analytic cap',float(u),'sampled minimum full order6 gain on passed cells',worst)
