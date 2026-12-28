"""Exact planar full weighted singular floor via shifted Gram Sylvester polynomials."""
import sympy as S
from itertools import permutations
from cone2959_planar_weak_mode import planar,r,t
from cone2858_bernstein_gain import bern,split,u as U,v as V
from fractions import Fraction as F
import sys
def P(x):return S.Poly(x,r,t,domain=S.QQ)
def det(M):
 n=len(M);out=P(0)
 for p in permutations(range(n)):
  sign=(-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))
  z=P(sign)
  for i in range(n):z*=M[i][p[i]]
  out+=z
 return out
def main(gamma):
 C=planar();D=1+r*r
 Q=[[P(S.cancel(D**4*C[i,j])) for j in range(4)] for i in range(8)]
 a=S.Rational(14648519,6953463036);b=S.Rational(2357973,285047695)
 W=[a,b,a,b,a,b,a/2,b];lam=S.Rational(gamma)**2
 H=[[sum((W[k]*Q[k][i]*Q[k][j] for k in range(8)),P(0))-(lam*P(D**8*(1 if i<2 else 1+t*t)) if i==j else P(0)) for j in range(4)] for i in range(4)]
 # P > 0 iff normalized C^T W C - gamma² I positive definite, via diagonal congruence.
 minors=[det([row[:n] for row in H[:n]]) for n in range(1,5)]
 print('shifted Gram principal minor degrees',[(p.degree(r),p.degree(t)) for p in minors],flush=True)
 rl,rh=S.Rational(9,100),S.Rational(1,10);tl,th=S.Rational(1,5),S.Rational(1,2)
 def affine(p):
    q=S.Poly(p.as_expr().subs({r:(rl+rh)/2+(rh-rl)/2*U,t:(tl+th)/2+(th-tl)/2*V},simultaneous=True),U,V,domain=S.QQ)
    return q.clear_denoms()[1]
 B=[bern(affine(p)) for p in minors]
 todo=[(B,0)];ok=sp=md=0
 while todo:
    B,depth=todo.pop();md=max(md,depth)
    if all(min(map(min,x))>0 for x in B):ok+=1;continue
    if depth>=34:
        print('UNRESOLVED at depth',depth,'accepted',ok,'splits',sp,flush=True);return
    # split along alternating axes; exact dyadic boxes
    j=depth%2
    X=[split(x,j) for x in B]
    todo.append(([x[0] for x in X],depth+1));todo.append(([x[1] for x in X],depth+1));sp+=1
 assert ok==sp+1
 print('FULL planar rectangle sigma >',gamma,'accepted',ok,'splits',sp,'maxdepth',md, 'unresolved',0,flush=True)
if __name__=='__main__':main(sys.argv[1] if len(sys.argv)>1 else '0.00009')
