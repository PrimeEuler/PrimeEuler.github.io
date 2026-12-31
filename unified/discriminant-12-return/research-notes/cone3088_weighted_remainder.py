"""Anisotropic cofactor and high polynomial tail on a weighted polydisc.
No local analytic tail assumed unless independently evaluated on that polydisc."""
from cone3084_cofactor_bound import *
from functools import lru_cache
from math import prod
W=(F(1,4),F(1,4),F(1),F(1,4))
def weight(w,e):return prod(a**n for a,n in zip(w,e))
def wb(P,w,D):
    b=[F(0)]*(D+1)
    for e,z in P.items():b[sum(e)]+=(ab(z.r)+ab(z.i))*weight(w,e)
    return tuple(b)
def conv(a,b):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                if y:c[i+j]+=x*y
    return c
def high(P,rows,cols,D=12):
    b=[F(0)]*(8*len(rows)+1)
    for seq in permutations(cols):
        v=[F(1)]
        for i,j in zip(rows,seq):v=conv(v,P[min(i,j),max(i,j)])
        for k in range(len(v)):b[k]+=v[k]
    return tuple(b[k] for k in range(D+1,len(b)))
def readanis():
    H={};T={};seen=set()
    for line in Path('cone3087_aligned_taylor.txt').read_text().splitlines():
        i,j,k,*z=line.split();i,j,k=map(int,(i,j,k));key=i,j
        assert (i,j,k) not in seen;seen.add((i,j,k))
        if k<0:T[key]=F(sum(ri('0x0p+0',a).b for a in z),S)
        else:H.setdefault(key,{})[M8[k]]=Z(ri(*z[:2]),ri(*z[2:]))
    assert len(H)==len(T)==11 and all(len(v)==495 for v in H.values())
    return H,T
class Weighted:
    def __init__(self,data,anis=False,w=W):
        self.w=tuple(w);self.base=Bound(data)
        H,t,*_=data;C,T=self.base.C,self.base.T
        self.P={k:wb(v,w,8) for k,v in H.items() if k!=(4,4)}
        self.Q={k:wb(v,w,12) for k,v in C.items()}
        self.Qh={k:high(self.P,[a for a in range(4) if a!=k[0]],[a for a in range(4) if a!=k[1]]) for k in C}
        self.Ph=high(self.P,list(range(4)),list(range(4)))
        self.Ea=None
        if anis:
            assert self.w==W
            HH,TT=readanis();n=0
            # Same retained exact Taylor coefficients up to anisotropic scale.
            for k,P in H.items():
                for e,z in P.items():
                    inter_z(z*rat(weight(w,e)),HH[k][e]);n+=1
            assert n==5445
            self.Ea={k:TT[k] for k in self.P}
            print('anisotropic coefficient overlaps',n,'entry epsilon ratios',[(k,float(self.Ea[k]/self.base.E[k])) for k in self.P],flush=True)
        print('weighted high polynomial cap at 1',float(sum(self.Ph)),'unweighted original',float(data[-1]),flush=True)
    @lru_cache(maxsize=None)
    def actual(self,r,rw):
        """r=unweighted max radius; rw=weighted max, both in [0,1]."""
        if rw>1:return self.base(r)*r**9
        assert 0<=r<=rw<=1
        def norm(B):return sum(x*rw**k for k,x in enumerate(B))
        def hnorm(B):return sum(x*rw**(13+k) for k,x in enumerate(B))
        p={k:min(norm(b),sum(z*r**j for j,z in enumerate(self.base.P[k]))) for k,b in self.P.items()}
        q={k:min(norm(b)+min(hnorm(self.Qh[k]),self.base.T[k]*r**13),sum(z*r**j for j,z in enumerate(self.base.Q[k]))+self.base.T[k]*r**13) for k,b in self.Q.items()}
        E={k:min(e*r**9,self.Ea[k]*rw**9) if self.Ea is not None else e*r**9 for k,e in self.base.E.items()}
        linear=sum((1 if i==j else 2)*q[i,j]*E[i,j] for i,j in q)
        nonlinear=sum(prod(E[k] if j in s else p[k] for j,k in enumerate(ix)) for ix in self.base.perms for s in self.base.subs)
        poly=min(hnorm(self.Ph),self.base.data[-1]*r**13)
        return min(self.base(r)*r**9,linear+nonlinear+poly)
if __name__=='__main__':
    import sys
    d=extended8(True);m=Weighted(d,anis='--anis' in sys.argv)
    for r in [F(1),F(31,32),F(7,8)]:
        print('rho',float(r),'old cofactor error',float(m.base(r)*r**9),'weighted',float(m.actual(r,r)))
