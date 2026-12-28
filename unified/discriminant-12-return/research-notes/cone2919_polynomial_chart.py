"""Exact common-denominator polynomial chart for compact secants, generate coefficient table."""
import sympy as s
import numpy as np
from cone2916_compact_secant import build_symbolic,frame,evalC
args,C=build_symbolic()
x,y,z,t=s.symbols('x y z t')
T=(x,y,z,t);D=s.Poly(1+x*x+y*y+z*z,*T,domain=s.QQ)
cols=s.lambdify(args,C,'numpy',cse=True)
# index on 3-variable total-degree<=8 simplex and t degree<=4
I=[(i,j,k,l) for i in range(9) for j in range(9-i) for k in range(9-i-j) for l in range(5)]
index={v:i for i,v in enumerate(I)}
out=[];maxdiff=0.
for chart in [0,2]:
 Q=list(T[:3]);Q.insert(chart,s.Integer(1));w,a,b,c=Q
 R=s.Matrix([[w*w+a*a-b*b-c*c,2*(a*b-w*c),2*(a*c+w*b)],[2*(a*b+w*c),w*w-a*a+b*b-c*c,2*(b*c-w*a)],[2*(a*c-w*b),2*(b*c+w*a),w*w-a*a-b*b+c*c]])
 Ns=[s.Poly(v,*T,domain=s.QQ) for v in list(R.T)]
 Cc=s.Poly((1+t)/2,*T,domain=s.QQ)
 # Memo products, power factors and degree clearing.
 import functools as ft
 @ft.lru_cache(None)
 def prod(e):
    if sum(e)==0:return s.Poly(1,*T,domain=s.QQ)
    j=next(i for i,k in enumerate(e) if k);red=list(e);red[j]-=1
    return prod(tuple(red))*(Ns[j] if j<9 else Cc)
 mat=np.zeros((len(I),32),dtype=np.int64)
 for i,f in enumerate(C):
    ans=s.Poly(0,*T,domain=s.QQ)
    for e,coef in s.Poly(f,*args,domain=s.QQ).terms():
        deg=sum(e[:9]);assert deg<=4
        ans+=coef*prod(e)*D**(4-deg)
    for e,coef in ans.terms():
        a=coef*64;assert a.q==1 and abs(a)<2**53
        mat[index[e],i]=int(a)
 out.append(mat)
 print('chart',chart,'nonzero coefficients',np.count_nonzero(mat),'max integer',abs(mat).max(),flush=True)
 rng=np.random.default_rng(2919+chart)
 for v in rng.uniform(-1,1,(100,4)):
    mon=np.prod(v**np.array(I),axis=1)
    X=(mon@mat).reshape(8,4)/(64*(1+np.dot(v[:3],v[:3]))**4)
    ref=evalC(cols,chart,np.r_[v[:3],(1+v[3])/2])
    maxdiff=max(maxdiff,np.max(abs(X-ref)))
print('200 chart checks max discrepancy',maxdiff)
# sparse coefficient file; every integer exact in binary64.
with open('cone2919_chart_coeffs.txt','w') as f:
 f.write(f'{len(I)} 32\n')
 for e,*entries in zip(I,*out):
    f.write(' '.join(map(str,[*e,*entries[0],*entries[1]]))+'\n')
print('coefficient table entries',2*len(I)*32,'denominator 64 D^4')
