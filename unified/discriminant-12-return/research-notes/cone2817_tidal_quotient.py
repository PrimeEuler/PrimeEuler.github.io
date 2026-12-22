"""Exact tidal identifiability after flat alignment, source and clock nuisance."""
import sympy as S
from cone2816_tidal_relay import tidal,f,g,D,L
from cone2812_mirror_response import M
F=S.Rational
h,q=S.symbols('h q',positive=True)
A,B,C=S.symbols('A B C',real=True)
K=tidal(f,f)
t=(K[3,:]*S.Matrix([A,B,C]))[0]
even=S.Poly(S.cancel(((1+D**2)*(t+t.subs(D,-D))/2).subs(D**2,q)),q)
odd=S.Poly(S.cancel(((1+D**2)*(t-t.subs(D,-D))/(2*D)).expand().subs(D**2,q)),q)
e2,e3=even.nth(2),even.nth(3)
o2,o3=odd.nth(2),odd.nth(3)
assert S.simplify(C+(e2+e3)/(8*f*f*L))==0
assert S.simplify(A-4*C+3*e3/(4*f**3))==0
assert S.simplify(B-3*o3/(4*f**3))==0
assert S.simplify(o2+5*o3)==0
print('E coefficients q²,q³',S.factor(e2), S.factor(e3))
print('O coefficients q²,q³',S.factor(o2), S.factor(o3))
print('exact inversion with two even and one odd high-degree coefficients PASS')
# Verify any constant clock offset, clock rate at fixed nominal delay, launch
# steering, and 8 rigid/scale mirror changes have only degree <= 1 in E,O.
a=M[3,:].subs(g,f)
for col in a:
    E=S.cancel((col+col.subs(D,-D))*(1+D**2)/2)
    O=S.cancel((col-col.subs(D,-D))*(1+D**2)/(2*D))
    assert S.Poly(E,D).degree()<=2 and S.Poly(O,D).degree()<=2
print('all flat-space nuisances annihilated identically')
# Exact sample rank for full nuisance (10 mirror/input, + constant clock bias).
# timing bias column same as common focal scale timing; irrelevant otherwise.
def stacks(ds,ch,ff,gg,ll):
    n=[];k=[]
    for d in ds:
        m=M.subs({f:ff,g:gg,D:d})
        n.append(m.extract(ch,range(10)).row_join(S.Matrix([int(j==3) for j in ch])))
        k.append(tidal(ff,gg,d,ll).extract(ch,range(3)))
    return S.Matrix.vstack(*n),S.Matrix.vstack(*k)
for ff,gg in ((F(1,2),F(1,2)),(F(1,4),F(1,4)),(F(1,2),F(1,4))):
    for count in (1,2,3,4):
        ds=tuple(x for d in (F(3,2),F(2),F(5,2),F(3))[:count] for x in (d,-d))
        for ch in ((0,),(1,2),(3,),(1,2,3),(0,1,2,3)):
            n,k=stacks(ds,ch,ff,gg,F(5))
            rank=n.rank();delta=n.row_join(k).rank()-rank
            print(f'f,g={ff},{gg} heights={count} channels={ch} rankN={rank} extraT={delta}',flush=True)
            if count==4 and ch==(3,) and ff==gg:assert delta==3
# recover known exact injected A,B,C in presence of simultaneous all 10 nuisances and bias
hs=F(1,2);ds=(F(3,2),F(2),F(5,2),F(3));signed=[x for d in ds for x in (d,-d)]
n,k=stacks(signed,(3,),hs,hs,F(5))
inj=S.Matrix([F(1,7),-F(2,11),F(3,13)])
nu=S.Matrix([F(i-5,101) for i in range(11)])
y=n*nu+k*inj
Ep=S.interpolate([(d*d,(1+d*d)*(y[2*i]+y[2*i+1])/2) for i,d in enumerate(ds)],q)
Op=S.interpolate([(d*d,(1+d*d)*(y[2*i]-y[2*i+1])/(2*d)) for i,d in enumerate(ds)],q)
ee2,ee3=S.Poly(Ep,q).nth(2),S.Poly(Ep,q).nth(3)
oo2,oo3=S.Poly(Op,q).nth(2),S.Poly(Op,q).nth(3)
cc=-(ee2+ee3)/(8*hs**2*5);aa=4*cc-3*ee3/(4*hs**3);bb=3*oo3/(4*hs**3)
assert S.Matrix([aa,bb,cc])==inj and oo2==-5*oo3
print('exact injected tidal recovery, arbitrary nuisance and bias:',aa,bb,cc,flush=True)
