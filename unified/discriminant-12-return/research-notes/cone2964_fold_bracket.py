"""Exact 2D Bernstein certificate for restricted strong-fold Rayleigh lower bound.
Domain r∈[.09,.10], positive branch t∈[.2,.5]. Away from det zero exclude box."""
from cone2961_fold_branch import *
from cone2858_bernstein_gain import bern,split,u as U,v as VV
# use unweighted polynomial cofactor vector (remove nonzero common factor)
D0=1+r*r;K=2*(r-1)**5*(r+1)/D0**6
V=[S.Poly(S.cancel(x/K),r,t,domain=S.QQ) for x in v]
assert all(S.cancel(x/K-z.as_expr())==0 for x,z in zip(v,V))
def P(x):return S.Poly(x,r,t,domain=S.QQ)
N=V[0]**2+V[1]**2+P(1+t*t)*(V[2]**2+V[3]**2)
R=[P(S.cancel(D0**4*sum(C[i,j]*V[j].as_expr() for j in range(4)))) for i in (0,1,6,7)]
wa=S.Rational(14648519,6953463036);wb=S.Rational(2357973,285047695)
f=sum((w*x*x for w,x in zip((wa,wb,wa/2,wb),R)),P(0))-S.Rational(9,100000)**2*P(D0**8)*N
# Strip factors irrelevant in r∈[.09,.10].
p=P(S.cancel(S.fraction(det)[0]/(2*(r-1)**5*(r+1))))
rl,rh=S.Rational(9,100),S.Rational(1,10);tl,th=S.Rational(1,5),S.Rational(1,2)
# confirm precisely one positive root inside t interval for every r in domain
for val in (0,tl,th):
    pp=S.Poly(p.as_expr().subs(t,val),r)
    assert pp.count_roots(rl,rh)==0
    print('branch boundary t',val,'sign',S.sign(pp.eval((rl+rh)/2)),flush=True)
a2=S.Poly(p.as_expr(),t).nth(2);pp=S.Poly(a2,r);assert pp.count_roots(rl,rh)==0
print('leading coefficient sign',S.sign(pp.eval((rl+rh)/2)),flush=True)
# at t=0 and tl same sign, th opposite, and leading same as th => one positive root
sg=[S.sign(p.as_expr().subs({r:(rl+rh)/2,t:x})) for x in (0,tl,th)]
assert sg[0]==sg[1] and sg[0]==-sg[2] and S.sign(pp.eval((rl+rh)/2))==sg[2]
# v_3 factor nonzero: r²-4r+1-(1-r²)t >= 1-.4-.5>0.
assert 1-4*rh-th>0
def affine(P0):
    q=S.Poly(P0.as_expr().subs({r:(rl+rh)/2+(rh-rl)/2*U,t:(tl+th)/2+(th-tl)/2*VV},simultaneous=True),U,VV,domain=S.QQ)
    return q.clear_denoms()[1]
B=bern(affine(p));A=bern(affine(f))
print('Bernstein degrees det/lower', (len(B)-1,len(B[0])-1),(len(A)-1,len(A[0])-1),flush=True)
todo=[(B,A,0)];ok=ex=sp=mx=0
while todo:
    B,A,depth=todo.pop();mx=max(mx,depth)
    if min(map(min,A))>0:ok+=1;continue
    if min(map(min,B))>0 or max(map(max,B))<0:ex+=1;continue
    assert depth<40,(depth,min(map(min,A)),min(map(min,B)),max(map(max,B)))
    j=depth%2;B0,B1=split(B,j);A0,A1=split(A,j)
    todo.append((B0,A0,depth+1));todo.append((B1,A1,depth+1));sp+=1
assert ok+ex==sp+1
print('exact restricted branch proof accepted',ok,'excluded',ex,'splits',sp,'maxdepth',mx,'unresolved',0,flush=True)
print('strong branch normalized Rayleigh gain > 9e-5 on full r=[.09,.10] positive branch')
