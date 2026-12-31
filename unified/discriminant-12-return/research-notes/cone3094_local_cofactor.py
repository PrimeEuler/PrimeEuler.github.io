"""Local complex cofactor enclosure with signed interval low polynomial.
Only invoked when the cheaper anisotropic absolute-coefficient cap fails."""
from cone3088_weighted_remainder import *
class Local(Weighted):
    def __init__(self,d,anis=False):
        super().__init__(d,anis)
        self.low={k:{e:z for e,z in P.items() if sum(e)<=3} for k,P in self.base.C.items()}
    def local(self,r,rw,X,s,rho):
        assert rw<=1
        # u=s*rho*x, sign-fixed orthant. Magnitudes are monotone in each x_i.
        pw=[[I.raw(rat((a*rho)**k).a,rat((b*rho)**k).b) for k in range(4)] for a,b in X]
        mon={}
        for e in next(iter(self.low.values())):
            m=I(1)
            for j,k in enumerate(e):
                if k:m=m*pw[j][k]
            if sum(k for k,z in zip(e,s) if z<0)%2:m=-m
            mon[e]=m
        def norm(B):return sum(x*rw**k for k,x in enumerate(B))
        def hnorm(B):return sum(x*rw**(13+k) for k,x in enumerate(B))
        p={k:min(norm(b),sum(z*r**j for j,z in enumerate(self.base.P[k]))) for k,b in self.P.items()}
        q={}
        for k,b in self.Q.items():
            low=sum((z*mon[e] for e,z in self.low[k].items()),Z())
            tail=min(hnorm(self.Qh[k]),self.base.T[k]*r**13)
            hi=sum(b[j]*rw**j for j in range(4,13))+tail
            q[k]=min(norm(b)+tail,ab(low.r)+ab(low.i)+hi)
        E={k:min(e*r**9,self.Ea[k]*rw**9) if self.Ea is not None else e*r**9 for k,e in self.base.E.items()}
        linear=sum((1 if i==j else 2)*q[i,j]*E[i,j] for i,j in q)
        nonlinear=sum(prod(E[k] if j in s else p[k] for j,k in enumerate(ix)) for ix in self.base.perms for s in self.base.subs)
        poly=min(hnorm(self.Ph),self.base.data[-1]*r**13)
        return linear+nonlinear+poly
