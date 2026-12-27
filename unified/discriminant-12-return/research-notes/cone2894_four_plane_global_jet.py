"""Exact polynomial exclusions for four-plane (static + first odd phase jet).
Original three planes + one 45-deg roll of x-axis plane, see G2893.
Every Groebner basis below must be [1] over QQ; no floating tests.
"""
import sympy as s
from cone2854_inverse_map import sym_map
x,y,z,Y,Z,t=s.symbols('x y z Y Z t')
sphere=x*x+y*y+z*z-1;d=1+x
def red(v):return s.rem(s.expand(v),sphere,z)
def scaled_M():
    k=s.Matrix([x,y,z]);P=s.Matrix([-y*d,d-y*y,-y*z]);Q=s.Matrix([-z*d,-y*z,d-z*z])
    return s.Matrix.hstack(*[sym_map(k,e) for e in (P*P.T-Q*Q.T,P*Q.T+Q*P.T)]).applyfunc(red)
def minors(rows,reduce):
    return [reduce(a[0]*b[1]-a[1]*b[0]) for i,a in enumerate(rows) for b in rows[i+1:]]
def unit(eqs,gens,label):
    G=s.groebner(eqs,*gens,order='grevlex',domain=s.QQ)
    assert list(G)==[1],(label,G)
    print(label,'Groebner basis [1]',flush=True)
def rows_both_zero(M,N):
    return [list((M-N)[i,:]) for i in (0,2,4)]+[list(M[i,:]) for i in (3,5)]+[list(N[i,:]) for i in (3,5)]
def run():
    M=scaled_M()
    # One unpaired odd channel nonzero: its direction coordinate fixed; other must reflect.
    for flip,row in ((z,5),(y,3)):
        N=M.subs(flip,-flip)
        rows=[list((M-N)[i,:]) for i in range(6)]+[list(M[row,:]),list(N[row,:])]
        unit([sphere,1-t*flip*d,*minors(rows,red)],(t,z,y,x),f'only possible {flip}-reflection')
    # Both B_y,B_z=0 with x=0. Keep both circle points, distinct by saturated squared distance.
    A=M.subs(x,0);N=A.subs({y:Y,z:Z},simultaneous=True)
    eqs=(y*y+z*z-1,Y*Y+Z*Z-1)
    def r2(v):return s.rem(s.rem(s.expand(v),eqs[0],z),eqs[1],Z)
    unit([*eqs,1-t*((y-Y)**2+(z-Z)**2),*minors(rows_both_zero(A,N),r2)],
         (t,Z,Y,z,y),'both unpaired zero, x=0')
    # Both B_y,B_z=0 and x!=0: y+z=-1+a*x, a=-1,0,1, from G2893.
    for a in (-1,0,1):
        for b in range(a,2):
            v=-1+a*x;w=-1+b*x
            A=M.subs(z,v-y)
            N=M.subs(z,w-y).subs(y,Y)
            if a==b:
                # Same sum and sum squares; distinct iff swap is nontrivial.
                N=N.subs(Y,v-y)
                eqs=[x*x+y*y+(v-y)**2-1];gens=(t,y,x)
                sat=x*d*(2*y-v)
            else:
                eqs=[x*x+y*y+(v-y)**2-1,x*x+Y*Y+(w-Y)**2-1];gens=(t,Y,y,x)
                sat=x*d
            G=s.groebner(eqs,*gens[1:],order='grevlex',domain=s.QQ)
            r=lambda v:G.reduce(s.expand(v))[1]
            rows=[[r(v) for v in row] for row in rows_both_zero(A,N)]
            unit([*eqs,1-t*sat,*minors(rows,r)],gens,f'both unpaired zero, branches {a},{b}')
if __name__=='__main__':run()
