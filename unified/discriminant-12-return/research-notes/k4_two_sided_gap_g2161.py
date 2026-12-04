import sympy as s
import numpy as np
from fractions import Fraction
h,T,U,Y=s.symbols('h T U Y',positive=True)
ri=s.sqrt(T*T-h*h); re=s.sqrt(T*T+h*h)
S=re-ri; A=2*T-ri-re
assert s.simplify(A*(2*T+ri+re)-S*S)==0
assert s.simplify(S*(re+ri)-2*h*h)==0
v=s.symbols('v',positive=True)
series=s.series((2-s.sqrt(1-v)-s.sqrt(1+v)),v,0,6)
assert series.removeO()==v*v/4+5*v**4/64
assert s.series(s.sqrt(1+v)-s.sqrt(1-v),v,0,5).removeO()==v+v**3/8
for mu in [h*h,-h*h,0]:
 V=(Y*Y+mu)/U
 assert s.simplify(U*V-Y*Y-mu)==0
err=0.; count=0
for H in [.25,.5,1.]:
 for q in range(1,1025):
  t=H*q; i=np.sqrt(t*t-H*H); e=np.sqrt(t*t+H*H)
  dm=H*H/(t+i); dp=H*H/(t+e); total=dm+dp
  asym=total*total/(2*t+i+e)
  err=max(err,abs((dm-dp)-asym)/total)
  assert asym>0 and dm>=dp
  count+=1
assert err<1e-12
for q in [1,2,4,8,16,64,256]:
 t=q/2; i=np.sqrt(t*t-.25); e=np.sqrt(t*t+.25); total=.5/(e+i); asym=total**2/(2*t+i+e)
 print(q,t,total,asym,asym/total**3,total**2*q*q,asym**2*q**6)
print('7 symbolic checks;',count,'numeric controls; max normalized residual',err)
