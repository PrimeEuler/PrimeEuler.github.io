"""Exact static weighted full-stack upper singular gain."""
import sympy as s
from cone2858_bernstein_gain import polycols,u,v,d,cover
from cone2859_frequency_certificate import gA,gB
if __name__=='__main__':
    for south in (False,True):
        a,b=polycols(south)
        R=s.Poly(d**8,u,v)/4-sum((gA if j%2==0 else gB)*(p*p+q*q) for j,(p,q) in enumerate(zip(a,b)))
        P=s.Poly(R,u,v).clear_denoms()[1]
        print('chart south',south,'Frobenius norm < 1/2 certificate',cover([P]),flush=True)
    print('uniform known-direction static weighted upper gain < 1/2')
