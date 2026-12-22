"""Exact first variation of two selected confocal reflective surfaces.
2D geometric optics: translations, focus-pivot rotations, focal-scale changes,
incoming line intercept and angle. Reference planes x=X; all coordinates normalized.
"""
import sympy as S
from itertools import product
f,g,D,X=S.symbols('f g D X',real=True)
a,b,th,df,A,B,TH,dg,z,al=S.symbols('a b th df A B TH dg z al',real=True)
params=(a,b,th,df,A,B,TH,dg,z,al)
P=S.Matrix([f*(D**2-1),2*f*D]);Q=-g/f*P
r=f*(1+D**2);R=g*(1+D**2)
chi=(D**2-1)/(1+D**2);eta=2*D/(1+D**2)
v=S.Matrix([-chi,-eta]);u=S.Matrix([-1,0]);J=S.Matrix([[0,-1],[1,0]])
n=S.Matrix([1,-D]);w=J*v
# first surface and incoming line
py=z+P[0]*al
pnormal=a-D*b-f*D*(1+D**2)*th-(1+D**2)*df
p=S.Matrix([S.expand(D*py+pnormal),py])
psi=th-(py-b-th*P[0]-2*D*df)/(2*r)
om=S.factor(2*psi-al)
miss=S.factor(w.dot(p)+r*om)
assert S.simplify(miss-(eta*a-chi*b+r*(th-al)))==0
# second surface & incident chord
qnormal=A-D*B+g*D*(1+D**2)*TH+(1+D**2)*dg
qy=S.factor(miss+R*om-eta*qnormal)
q=S.Matrix([S.factor(D*qy+qnormal),qy])
assert S.simplify(w.dot(q-p)-(r+R)*om)==0
psi2=TH+(qy-B-TH*Q[0]+2*D*dg)/(2*R)
out=S.factor(2*psi2-om)
assert S.simplify(out-(TH+(miss-eta*A+chi*B)/R))==0
intercept=S.factor(qy-Q[0]*out)
screen=S.factor(intercept+X*out)
delay=S.factor((u-v).dot(p-q))
expect=2*(df+dg)+2*D*(f*th+g*TH)-2*(a-A-D*(b-B))/(1+D**2)
assert S.simplify(delay-expect)==0
# Fermat derivatives, reflection differential verified against direct vector derivative.
def d_reflect(n,v,dn,dv):
    return S.simplify(dv-2*((dn.dot(v)+n.dot(dv))*n/n.dot(n)+n.dot(v)*dn/n.dot(n)-2*n.dot(v)*n*n.dot(dn)/n.dot(n)**2))
assert all(S.simplify(z)==0 for z in d_reflect(n,u,psi*J*n,al*J*u)-om*J*v)
assert all(S.simplify(z)==0 for z in d_reflect(n,v,psi2*J*n,om*J*v)-out*J*u)
outputs=(miss,out,intercept,delay)
M=S.Matrix(outputs).jacobian(params).applyfunc(S.factor)
if __name__=='__main__':
    print('all exact implicit intersection, vector reflection and Fermat derivative controls PASS')
    for name,x in zip(('focal_miss','output_angle','output_intercept_x0','path_excess'),outputs):
        print(name, S.factor(x))
    print('response rows for',params)
    for row in M.tolist():print(row)
    # translation/rotation co-motion checks: if detector reference frame follows,
    # common rigid motion produces only coordinate changes.
    C={a:A,b:B,th:TH,df:0,dg:0,al:TH,z:B}
    assert S.simplify(miss.subs(C,simultaneous=True)-(eta*A-chi*B))==0
    assert S.simplify(out.subs(C,simultaneous=True)-TH)==0
    # angle steering for focus-pivot tilt of first only, and local normal rotation factor.
    assert S.simplify(S.diff(miss,th)-r)==0
    # D is signed; at exact unity, chosen face derivatives only (physical cusp).
    print('unity + response rows at f=g=h (h=1/2):')
    print(M.subs({D:1,f:S.Rational(1,2),g:S.Rational(1,2)}))
