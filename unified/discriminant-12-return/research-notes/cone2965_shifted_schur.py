"""Exact weighted Schur complement at the G2950 dyadic weak witness."""
import sympy as S
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from math import sqrt
# Read exact integer chart table.
data=[list(map(int,z.split())) for z in Path('cone2919_chart_coeffs.txt').read_text().splitlines()[1:]]
v=[F(1127383,16777216),-F(791479,8388608),-F(11979235,16777216),F(1)]
powers=[[q**j for j in range(9)] for q in v]
D=1+sum(q*q for q in v[:3]);vals=[F(0)]*32
for line in data:
 i,j,k,l=line[:4];m=powers[0][i]*powers[1][j]*powers[2][k]*powers[3][l]
 for z,n in enumerate(line[36:68]):
    if n:vals[z]+=n*m
C=S.Matrix(8,4,[S.Rational(x/(64*D**4)) for x in vals])
a=S.Rational(14648519,6953463036);b=S.Rational(2357973,285047695)
W=S.diag(a,b,a,b,a,b,a/2,b)
G=C.T*W*C
A=G[:2,:2];B=G[:2,2:];D=G[2:,2:]
def pd2(M):return M[0,0]>0 and M.det()>0
def shifted(lam):
    AA=A-lam*S.eye(2);assert pd2(AA)
    return D-lam*S.eye(2)-B.T*AA.inv()*B
L=S.Rational(91607,10**9);U=S.Rational(91609,10**9)
assert pd2(shifted(L*L))
assert shifted(U*U).det()<0
print('exact singular bracket at dyadic point',float(L),float(U))
X=A.inv()*B;R=D-B.T*X
assert pd2(A) and pd2(R)
# exact Gram positive tests for residual singular gain
rl=S.Rational(476,10**6);rh=S.Rational(477,10**6)
assert pd2(R-rl*rl*S.eye(2)) and (R-rh*rh*S.eye(2)).det()<0
print('exact transverse residual singular bracket',float(rl),float(rh))
# make amplitude compensation exact for the G2950 approximate direction vector
bb=S.Matrix([-S.Rational(34123707,536870912),S.Rational(195010595,1073741824)])
aa=-X*bb;norm=(aa.T*aa+bb.T*bb)[0];q=(bb.T*R*bb)[0]/norm
assert q<U*U
print('optimized amplitude for fixed direction: ratio',sqrt(float(q)))
print('direction and amplitude norm² fractions',float((bb.T*bb)[0]/norm),float((aa.T*aa)[0]/norm))
# general inequality proof: ||[a;b]|| <= sqrt(s^-2+(1+||X||²)/r²)||weighted C[a;b]||.
# exact numerical proposal to bracket operator norm of X; then exact PSD check.
sn=np.linalg.svd(np.array(A,float),compute_uv=False)
slo=S.Rational(47,1000);print("static amplitude gain estimate",sqrt(sn[-1]));assert pd2(A-slo*slo*S.eye(2))
Tupper=S.Rational(53,10);print("transport norm estimate",np.linalg.norm(np.array(X,float),2));assert pd2(Tupper*Tupper*S.eye(2)-X.T*X)
lower2=1/(1/slo**2+(1+Tupper*Tupper)/rl**2)
print('simple local Schur lower bound',sqrt(float(lower2)),'shifted exact sharper point bound',float(L))
print('point-only certificate, not full chart lower improvement')
