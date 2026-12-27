"""Exact exceptional static odd fiber and global finite-candidate theorem.
Proof of the quartic/cubic intersection bound is in the ledger.
"""
import sympy as s
from cone2899_static_quartic import u,v,D,a,b,static_reduced
def main():
    M=static_reduced()
    # b=0; odd outputs zero. Scaled a !=0, divide by it.
    L=[u+1,v,v-u-1,v+u+1];N=[u,v+1,u-v-1,u+v+1]
    assert s.expand(M[3,0]-s.prod(L))==0 # product v*(u+1)*(v-u-1)*(v+u+1) sign check below
    assert s.expand(M[5,0]+s.prod(N))==0
    P=set()
    for f in L:
        for g in N:
            if s.expand(f-g)==0:continue
            sol=s.solve([f,g],(u,v))
            if isinstance(sol,dict) and all(k in sol and sol[k].is_Rational for k in (u,v)) and sol[u]+sol[v]+1!=0:P.add((sol[u],sol[v]))
    assert len(P)==6
    rows=(0,2,4,6);F=M[list(rows),0].subs(v,-1-u).applyfunc(s.cancel)
    t=s.symbols('t');q=(26*t*t+19*t+2)/(2*(t+1)**2)
    assert s.cancel(F[3]-q.subs(t,u*u+u))==0
    assert s.cancel(s.diff(q,t)-3*(11*t+5)/(2*(t+1)**3))==0
    assert q.subs(t,-s.Rational(1,4))==-1
    r0=s.cancel((F[0]-F[0].subs(u,-1-u))/(2*u+1)*(u*u+u+1)**2)
    r2=s.cancel((F[1]-F[1].subs(u,-1-u))/(2*u+1)*(u*u+u+1)**2)
    assert s.expand(r0+(8*t*t+4*t-1).subs(t,u*u+u))==0
    assert s.expand(r2-(t*(t*t-7*t-5)).subs(t,u*u+u))==0
    assert s.gcd(8*t*t+4*t-1,t*(t*t-7*t-5))==1
    vals=[]
    for p in sorted(P):
        z=M[list(rows),0].subs(dict(zip((u,v),p))).applyfunc(s.cancel)
        vals.append(tuple(z));print('isolated odd-zero point',p,'even rows',tuple(z),flush=True)
        if z[3]<-1:continue
        # Exact gcd of numerators in u forbids every possible line match.
        gg=s.gcd_list([s.fraction(s.cancel(f-y))[0] for f,y in zip(F,z)])
        assert gg==1 or gg==-1,(p,gg)
    assert len(set(vals))==len(vals)
    print('exceptional b=0, both unpaired odd zero: six isolated points + shared line; full static even rows separate all')
    print('all other real odd fibers: at most 12 finite candidates by quartic/cubic coprimality; exact candidate argument in ledger')
if __name__=='__main__':main()
