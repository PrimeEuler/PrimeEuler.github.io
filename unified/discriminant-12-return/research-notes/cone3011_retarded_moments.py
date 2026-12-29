"""Exact shifted retarded Taylor moments, no quadrature.
f_n = coefficient of (-i omega)^n/n!, after removing common phase exp(-12i omega).
"""
from cone2873_first_moment import *
from pathlib import Path
import sys
def build(nmax):
    pieces=[]
    K=r+k.dot(P);X=-l*P;u=6+r*l-k.dot(X)-12
    alpha=2*K*z*X.dot(E*P)-K*K*(E*X)[2];beta=-K*K*z*X.dot(E*X)/2
    pieces.append((1-l,alpha,beta,u))
    X=-P+a*l*U;u=6+r+a*l-k.dot(X)-12;sig=1-k.dot(U)
    alpha=-2*sig*z*X.dot(E*U)-sig*sig*(E*X)[2];beta=-sig*sig*z*X.dot(E*X)/2
    pieces.append((-a*a*l,alpha,beta,u))
    fs=[]
    for n in range(nmax+1):
        p=s.Poly(s.expand(sum(w*(a0*u**n+(n*b0*u**(n-1) if n else 0)) for w,a0,b0,u in pieces)),l,D,x,y,z,*e)
        d={}
        for q,v in p.terms():d[q[1:]]=d.get(q[1:],0)+v/(q[0]+1)
        fs.append(s.Poly.from_dict(d,(D,x,y,z,*e)))
    return fs
def save(fs,path):
    with open(path,'w') as out:
        for n,f in enumerate(fs):
            for ex,c in f.terms():print(n,*ex,c.p,c.q,file=out)
def load(path):
    fs={}
    for ln in Path(path).read_text().splitlines():
        n,*ex,a,b=map(int,ln.split());fs.setdefault(n,{})[tuple(ex)]=s.Rational(a,b)
    return [s.Poly.from_dict(fs[n],(D,x,y,z,*e)) for n in sorted(fs)]
if __name__=='__main__':
    nmax=int(sys.argv[1]) if len(sys.argv)>1 else 2
    fs=build(nmax);g0,g1=moments()
    assert fs[0]==g0 and fs[1]==g1-12*g0
    for n,f in enumerate(fs):
        print('moment',n,'degree in D',f.degree(D),'terms',len(f.terms()),flush=True)
    save(fs,f'cone3011_retarded_moments_n{nmax}.txt')
