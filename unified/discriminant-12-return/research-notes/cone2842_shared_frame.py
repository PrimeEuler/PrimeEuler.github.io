"""Shared moving readout frame quotient. Exact first-order symbolic ranks.
Each station has z=b+k.X and local axial velocity bd+kd.X, independent
first jets at the common nominal focal/exit event times.
"""
import sympy as s
D,h,L=s.symbols('D h L',real=True,nonzero=True)
p=h*(D**2-1);r=h*(D**2+1);a=L-p
P=s.Matrix([p,2*h*D]);S=s.Matrix([L,2*h*D]);U=s.Matrix([-1,0]);V=-P/r
bf,be,kfx,kfy,kex,key,vf,ve,kdx,kdy=s.symbols('bf be kfx kfy kex key vf ve kdx kdy')
Kf=s.Matrix([kfx,kfy]);Ke=s.Matrix([kex,key]);Kd=s.Matrix([kdx,kdy])
# position projection and local measured direction (normal boost included):
offset=s.Matrix([-bf,-be+(Ke.dot(S)),-Ke.dot(U)-ve+Kd.dot(S),-Kf.dot(V)-vf])
W=s.Matrix([[-1,1,-a,-r]])
F=s.factor((W*offset)[0])
expect=bf-be+(Ke-Kf).dot(P)+a*(ve-Kd.dot(S))+r*vf
assert s.simplify(F-expect)==0
vars=[bf,be,kfx,kfy,kex,key,vf,ve,kdx,kdy]
M=s.Matrix(4,len(vars),lambda j,k:s.expand(F.diff(vars[k])).coeff(D,j))
assert M.rank()==4
assert s.expand(F).coeff(D,3)==2*h*h*kdy
print('common frame error C:',s.collect(s.expand(F),D))
print('polynomial rank',M.rank(),'coefficients D^0..D^3:',M)
# previous static response
A=(2*D**4*h**3-3*D**2*L**2*h+8*D**2*h**3+2*L**3+3*L**2*h-2*h**3)/3
B=2*D*h*(D**4*h**2-6*D**2*L*h-6*D**2*h**2+3*L**2+6*L*h+5*h**2)/3
read=[s.sqrt(q) for q in (2,3,4)]+[-s.sqrt(q) for q in (2,3,4)]
N=s.Matrix([[d**k for k in range(4)] for d in read])
Mcur=s.Matrix([[A.subs(D,d),B.subs(D,d)] for d in read])
qwt=s.Matrix([[1,-2,1]])
WA=3/(8*h**3)*qwt.row_join(qwt) # second difference after even
WB=3/(8*h**3)*s.Matrix([[qwt[j%3]/read[j] for j in range(6)]])
Q=WA.col_join(WB)
assert s.simplify(Q*N)==s.zeros(2,4)
assert s.simplify(Q*Mcur)==s.eye(2)
print('signed six-ray rank',N.rank(),'augmented',N.row_join(Mcur).rank())
print('exact static A/B estimators',Q)
# arbitrary polynomial reference sag b_e(x,y), and its independent time jet.
# At exit x=-L, z=-b_e, p=-U.grad b_e - bdot_e.
# C error = -b_e + a*(U.grad b_e + bdot_e) plus focal terms.
x,y=s.symbols('x y')
for degree in (1,2,3,4):
    coeff=[]
    for i in range(degree+1):
        for j in range(degree-i+1):
            g=x**i*y**j
            coeff.append((-g-a*s.diff(g,x)).subs({x:-L,y:-2*h*D}))
            coeff.append(a*g.subs({x:-L,y:-2*h*D}))
    # include focal shared contributions (b_f + r vf - P.grad b_f)
    coeff.extend([s.Integer(1),r,-P[0],-P[1]])
    T=s.Matrix(degree+3,len(coeff),lambda j,k:s.expand(coeff[k]).coeff(D,j))
    assert T.rank()==degree+3
    print('degree',degree,'dynamic reference nuisance spans D^0..D^'+str(degree+2),'rank',T.rank(),'static increments A/B',int(degree+2<4),int(degree+2<5))
