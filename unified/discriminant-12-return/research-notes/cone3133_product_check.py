"""Independent exact Fraction convolution and full-polynomial residual check."""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import random,subprocess
rng=random.Random(3133)
exps=[(0,0,0,0)]+[tuple(int(k==i) for k in range(4)) for i in range(4)]+[tuple(int(k==i)+int(k==j) for k in range(4)) for i in range(4) for j in range(i,4)]
assert len(exps)==15
samples=[]
for i in range(320):
    # exact dyadic signs and scales; sparse and strongly cancellation-prone.
    x=[rng.choice([-1,0,1])*rng.randrange(0,1<<15)*2.**rng.randrange(-44,-3) for j in range(15)]
    y=[rng.choice([-1,0,1])*rng.randrange(0,1<<15)*2.**rng.randrange(-44,-3) for j in range(15)]
    if i%4==0:y=[(-1 if j in (0,5,7,9) else 1)*v for j,v in enumerate(x)]
    if i%7==0:x[0]=1.;y[0]=1.
    x+=[rng.randrange(0,128)*2.**rng.randrange(-50,-12)]
    y+=[rng.randrange(0,128)*2.**rng.randrange(-50,-12)]
    for mode in range(4):samples.append((mode,x,y))
inp=''.join(str(mode)+' '+' '.join(format(v,'.17g') for v in x+y)+'\n' for mode,x,y in samples)
res=subprocess.run(['./cone3133_product_probe'],input=inp,text=True,capture_output=True,check=True).stdout.splitlines()
assert len(res)==len(samples)
worst=[0.]*4;benefit=[0.]*4
for (mode,x,y),out in zip(samples,res):
    x=list(map(F,x));y=list(map(F,y));z=[F(float(t)) for t in out.split()]
    P=defaultdict(F)
    for a,u in zip(exps,x[:15]):
        for b,v in zip(exps,y[:15]):P[tuple(i+j for i,j in zip(a,b))]+=u*v
    for e,v in zip(exps,z[:15]):P[e]-=v
    r=F(0);const=P.pop((0,0,0,0))
    for e,v in P.items():
        if sum(e)==4 and all(k%2==0 for k in e):
            const+=v/2;r+=abs(v)/2
        else:r+=abs(v)
    bound=abs(const)+r+x[-1]*sum(map(abs,y[:15]))+y[-1]*sum(map(abs,x[:15]))+x[-1]*y[-1]
    assert bound<=z[-1],(mode,float(bound),float(z[-1]))
    worst[mode]=max(worst[mode],float(bound/z[-1]))
print('exact full-polynomial residual tests',len(samples),'max certified fraction of output radius by mode',worst)
