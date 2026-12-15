"""Integer-enclosed continuum initial W_x; independent finite sum at J=64.
mpmath interval arithmetic for 1D coefficients; exact integer summation.
"""
from fractions import Fraction as Fq
from math import factorial
import mpmath as mp
import sympy as s
from pathlib import Path
from hashlib import sha256
mp.iv.dps=45
J=64; S=10**18; x=s.symbols('x')
F=(1-x*x)**6; D=36*x*x*(1-x*x)**4

def coeff(poly,scale,div):
    deg=s.degree(poly,x); vals=[int(s.diff(poly,x,n).subs(x,1)) for n in range(deg+1)]
    integ=s.integrate(poly,(x,-1,1)); out=[]
    for j in range(J+1):
        if j==0: v=mp.iv.mpf(int(integ.p))/int(integ.q)
        else:
            a=mp.iv.mpf(j*scale)/2; si=mp.iv.sin(a); co=mp.iv.cos(a); cy=(si,co,-si,-co)
            v=sum(2*vals[n]*cy[n%4]/a**(n+1) for n in range(deg+1) if vals[n])
        v=v*scale/(4*mp.iv.pi*div)*S
        out.append((int(v.a)-1,int(v.b)+1))
    return out

def mul(a,b):
    v=[i*j for i in a for j in b]; return min(v),max(v)
def add(a,b): return a[0]+b[0],a[1]+b[1]
f,g,d,e=coeff(F,1,1),coeff(F,2,1),coeff(D,1,1),coeff(D,2,4)
lo=hi=0
for i in range(J+1):
    for j in range(J+1):
        q=add(mul(f[i],e[j]),mul(d[i],g[j]))
        for k in range(J+1):
            a,b=mul(q,f[k]); mult=(1 if i==0 else 2)*(1 if j==0 else 2)*(1 if k==0 else 2)
            num=3*mult*(2*i*i-j*j-k*k); den=400*(4+i*i+j*j+k*k)
            if num<0:a,b=b,a
            lo+=(a*num)//den; hi+=-((-b*num)//den)
# 1D Fourier tail: use pi>3, exact rational arithmetic, L1 via monomial bound.
def tail(poly,scale,div,p):
    integ=sum(abs(c)*s.Rational(2,i[0]+1) for i,c in s.Poly(s.diff(poly,x,p),x).terms())
    return Fq(int(integ.p),int(integ.q))*Fq(scale)**(1-p)*2**p/Fq(6*(p-1)*J**(p-1)*div)
tails=[tail(F,1,1,6),tail(F,2,1,6),tail(D,1,1,4),tail(D,2,4,4)]
totals=[Fq(sum((1 if j==0 else 2)*max(abs(a),abs(b)) for j,(a,b) in enumerate(c)),S)+t for c,t in zip([f,g,d,e],tails)]
def bound(ids):
    i,j,k=ids; return tails[i]*totals[j]*totals[k]+tails[j]*totals[i]*totals[k]+tails[k]*totals[i]*totals[j]
b=Fq(3,200)*(bound((0,3,0))+bound((2,1,0)))
partial_lo,partial_hi=Fq(lo,S**3),Fq(hi,S**3)
L,U=partial_lo-b,partial_hi+b
print('J',J,'partial enclosure',float(partial_lo),float(partial_hi),'tail bound',float(b),'total enclosure',float(L),float(U))
assert U<0
print('negative W_x certified by interval finite sum and rational tail bound (mpmath interval backend)')
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
