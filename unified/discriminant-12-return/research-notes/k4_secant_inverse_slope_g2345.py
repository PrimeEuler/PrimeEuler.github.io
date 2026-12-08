from fractions import Fraction as F
from math import isqrt
N=1000
D=[[] for _ in range(N+1)]
for d in range(1,N+1):
    for n in range(d,N+1,d): D[n].append(d)
def chi(d): return {1:1,5:-1,7:-1,11:1}.get(d%12,0)
count=0
for n in range(1,N+1):
    odds=[]; weights=[]; probs=[]
    for d in D[n]:
        X=F(n-d*d,2*d); T=F(n+d*d,2*d)
        # slopes multiplied by Y=sqrt(n)
        parab=F(d); circle=-X
        assert parab-circle==T
        inverse_normalized=1/parab
        assert inverse_normalized==F(1,d)
        odds.append(F(d*d,n)); weights.append(inverse_normalized)
        probs.append(F(d*d,n+d*d)) # corrected half angle probability below
        probs[-1]=F(d*d,n+d*d)
        # odds d^2/n, normalized probability d²/(n+d²)
        assert probs[-1]+F((n//d)**2,n+(n//d)**2)==1
        count+=1
    assert sum(odds)==F(sum(d*d for d in D[n]),n)
    assert sum(probs)==F(len(D[n]),2)
    assert sum(weights)==F(sum(D[n]),n)
    # Work for constant Y²=n and stiffness k=1/d on an outward and reverse traversal.
    path=weights+weights[-2::-1]
    assert sum(F(n,2)*(b-a) for a,b in zip(path,path[1:]))==0
    if n in [5,7,11,12,35,49,77,121]:
        print(n,len(D[n]),sum(weights),sum(odds),sum(probs),sum(chi(d)*w for d,w in zip(D[n],weights)))
print('PASS',N,count)
