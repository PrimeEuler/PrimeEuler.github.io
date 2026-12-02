import sympy as s
import numpy as np
from scipy.linalg import eigvals
R,X,m=s.symbols('R X m',positive=True,real=True)
T=(R*R+X*X+1)/(2*R); U=(R*R+X*X-1)/(2*R); V=X/R
assert s.simplify(T*T-U*U-V*V)==1
assert s.simplify((U+s.I*V)/(T+1)-(R+s.I*X-1)/(R+s.I*X+1))==0
assert s.simplify(1-(U*U+V*V)/(T+1)**2-4*R/((R+1)**2+X*X))==0
k,o,g,w=s.symbols('k o g w',positive=True)
# L=.5(Adot²-k² A²+Pdot²-o² P²)-g P Adot, c=1
M=s.Matrix([[k*k-w*w,s.I*g*w],[-s.I*g*w,o*o-w*w]])
assert s.expand(M.det()-((k*k-w*w)*(o*o-w*w)-g*g*w*w))==0
# first-order evolution A,P,Adot,Pdot
G=s.Matrix([[0,0,1,0],[0,0,0,1],[-k*k,0,0,g],[0,-o*o,-g,0]])
l=s.symbols('l'); assert s.expand(G.charpoly(l).as_expr()-((l*l+k*k)*(l*l+o*o)+g*g*l*l))==0
err=0; n=0
for kk in [.1,.5,1,2,5]:
 for oo in [.25,.5,1,2]:
  for gg in [0,.1,.5,2]:
   ss=kk*kk+oo*oo+gg*gg; hi=(ss+np.sqrt(ss*ss-4*kk*kk*oo*oo))/2; lo=kk*kk*oo*oo/hi
   ev=eigvals(np.array(G.subs({k:kk,o:oo,g:gg})).astype(float)); pred=np.sort([np.sqrt(lo),np.sqrt(lo),np.sqrt(hi),np.sqrt(hi)])
   err=max(err,np.max(abs(np.sort(abs(ev.imag))-pred))); assert np.max(abs(ev.real))<1e-10; n+=1
assert err<1e-10
print('PASS Smith Cayley map, hyperboloid norm, passive disk identity')
print('PASS oscillator dispersion and evolution determinant')
print('PASS',n,'independent polariton eigenvalue comparisons; max error',err)
for mu in [.25,.5]:
 for scale in [1,2]:
  print('shell',mu,'independent frequency',scale,'coupling',.3)
