"""SVD center diagnostics, plus guarded rational upper checks for possible counterexamples.
Point evidence never contributes to whole-cell volume."""
from cone3149_collar import *
import numpy as np,subprocess
p=Path('cone3147_resume_frontier.txt');assert sha(p)=='2facce146abeb2eed27985b55dd3ba0c9a45f419d454a4836cc6661b6eca7abe'
rows=p.read_text().splitlines();idx=list(map(int,Path('cone3149_bench_indices.txt').read_text().splitlines()))
assert Path('cone3149_bench_roots.txt').read_text().splitlines()==[rows[i] for i in idx]
centers=np.array([[float.fromhex(x) for x in rows[i].split()[2:6]] for i in idx])
ch=[int(rows[i].split()[0]) for i in idx]
inp=''.join(str(c)+' '+' '.join(format(x,'.17g') for x in u)+'\n' for c,u in zip(ch,centers))
a=np.fromstring(subprocess.run(['./cone3108_probe'],input=inp,text=True,capture_output=True,check=True).stdout,sep=' ').reshape(len(idx),2,32,4,4)
m=a[:,1,:,:,0]+1j*a[:,1,:,:,1]
_,sv,Vh=np.linalg.svd(m,full_matrices=False)
g=sv[:,-1];k=np.array([classify(rows[i])[0] for i in idx])
for t in ['I','X','E']:
    s=k==t
    if np.any(s):print(t,'count',sum(s),'sample gains min/max',min(g[s]),max(g[s]),'below target',sum(g[s]<.000377))
# For any center outside both closed collars with a numerical value below target,
# validate an upper bound via a proposed right singular vector and point intervals.
from math import isqrt
def sqrtup(x,S=1<<100):
    q=isqrt((x.numerator*S*S)//x.denominator)
    return F(q+int(F(q*q,S*S)<x),S)
checked=0
for j in np.argsort(g):
    if g[j]>=.000377:break
    u=centers[j];point=tuple(F(float(x)) for x in u)
    inside=ch[j]==2 and any(all(x<=z<=y for z,(x,y) in zip(point,C)) for C in collars)
    if inside:continue
    v=Vh[j,-1,:].conj();vr=[F(float(x.real)) for x in v];vi=[F(float(x.imag)) for x in v]
    norm2=sum(x*x+y*y for x,y in zip(vr,vi));assert norm2>0
    total=F(0)
    for R in a[j,1]:
        re=im=er=ei=F(0)
        for (valr,vali,rad_r,rad_i),x,y in zip(R,vr,vi):
            r,s,rr,ri=map(lambda z:F(float(z)),(valr,vali,rad_r,rad_i))
            re+=r*x-s*y;im+=r*y+s*x;er+=rr*abs(x)+ri*abs(y);ei+=rr*abs(y)+ri*abs(x)
        total+=(abs(re)+er)**2+(abs(im)+ei)**2
    upper=sqrtup(total/norm2)+F(12,10**10)
    checked+=1
    print('outside low center',idx[j],'point SVD',g[j],'cert upper',float(upper),'strict below',upper<F(377,10**6))
print('outside numerically subthreshold centers tested',checked)
