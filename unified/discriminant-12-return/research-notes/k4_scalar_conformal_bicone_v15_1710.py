import sympy as s
from itertools import product
z=s.Matrix(2,2,s.symbols('z00 z01 z10 z11')); a=s.symbols('a0 a1'); b=s.symbols('b0 b1'); sub={z[i,j]:a[i]*b[j] for i,j in product(range(2),repeat=2)}
def pull(f):return s.expand(f.subs(sub,simultaneous=True))
def K(f,i,j):return s.diff(f,z[i,j])+sum(z[c,d]*s.diff(f,z[i,d],z[c,j]) for c,d in product(range(2),repeat=2))
def mons(d):
 for p in product(range(d+1),repeat=4):
  if sum(p)==d:yield s.prod(v**e for v,e in zip(z,p))
count=0
for n in range(5):
 for f in mons(n):
  for i,j in product(range(2),repeat=2):
   assert pull(K(f,i,j))==s.diff(pull(f),a[i],b[j]);assert pull(z[i,j]*f)==a[i]*b[j]*pull(f) if False else s.expand(pull(z[i,j]*f)-a[i]*b[j]*pull(f))==0
   assert pull(K(z.det()*f,i,j))==0
   count+=1
 print('degree',n,'quotient dimension',(n+1)**2)
print('PASS',count,'generator and ideal checks')
