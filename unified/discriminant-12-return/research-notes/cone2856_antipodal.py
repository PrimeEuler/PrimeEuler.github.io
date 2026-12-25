"""Exact all-frequency antipodal axial ambiguity on coordinate axes,
and explicit rotated fourth-plane remedy for these specific pairs."""
import sympy as s
import numpy as np
from cone2854_inverse_map import Rs,axis_design,high,weights
from cone2848_oblique_transfer import oblique
from cone2843_frame_frequency import ds,noise,projector
# rational proper rotation from unit quaternion (1,2,3,4)/sqrt(30)
R=s.Matrix([[-s.Rational(2,3),s.Rational(2,15),s.Rational(11,15)],
            [s.Rational(2,3),-s.Rational(1,3),s.Rational(2,3)],
            [s.Rational(1,3),s.Rational(14,15),s.Rational(2,15)]])
assert R.T*R==s.eye(3) and R.det()==1
print('fourth plane rotation',R)
def extra(j,sg):
    k=sg*s.eye(3)[:,j];p=s.eye(3)[:,(j+1)%3];q=sg*s.eye(3)[:,(j+2)%3]
    E=[p*p.T-q*q.T,p*q.T+q*p.T]
    return s.Matrix.hstack(*[s.Matrix(high(R.T*k,R.T*e*R)) for e in E])
for j in range(3):
    a=axis_design()[2*j][1];b=axis_design()[2*j+1][1]
    M=a.col_join(extra(j,1));N=b.col_join(extra(j,-1))
    defect=M.row_join(-N).rank()
    print('axis',j,'augmented opposite-direction pair matrix rank',defect,
          'fourth plus mismatch',extra(j,1)[:,0]+extra(j,-1)[:,0])
    assert defect==4
# Numerical dynamic test: E(+k)=diagonal aligned on transverse axes,
# E(-k)=-E(+k); normal plane has E sign canceled by k_z direction,
# the other two planes have alpha_z=0 (k_z=0,E_zX=0).
Q=projector(3)
for j in range(3):
    k=np.eye(3)[:,j];p=np.eye(3)[:,(j+1)%3];q=np.eye(3)[:,(j+2)%3]
    E=np.outer(p,p)-np.outer(q,q)
    for w in (0.,.002,.1,.4,1.):
        def calc(k,E,R):
            return np.array([oblique(d,w,R.T@k,R.T@E@R) for d in ds])
        raw=max(np.max(abs(calc(k,E,R0)-calc(-k,-E,R0))) for R0 in Rs)
        print('axis',j,'omega',w,'max unprojected 3-plane difference',raw)
        assert raw<1e-12
