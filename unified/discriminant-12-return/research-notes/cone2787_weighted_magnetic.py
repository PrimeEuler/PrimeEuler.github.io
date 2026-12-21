"""Conformally normalized outward rays, positive kernel moments, magnetic-only shear.
The antisymmetric M Ricci part drops exactly; diagonal target pseudoinverse is contractive.
"""
from fractions import Fraction as F
from cone2776_mixed_modulus import axis,pair_moments
from cone2770_screen_modulus import moments
from cone2713_pair_tail import FAC,product,upp
from cone2771_even_envelope import cap
from cone2781_fermi_sign import spatial
from functools import lru_cache
from math import floor,ceil
import sympy as S
@lru_cache(None)
def magnetic(r):
    M,Mw,_=pair_moments();D=Dw=F(0)
    for a in FAC:
        z=[moments(*i) for i in a]
        for i in range(3):
            d=axis(*a[i],0,r)
            D+=product(d if j==i else v[0] for j,v in enumerate(z))/10
            for k in range(3):
                Dw+=product(axis(*a[i],1,r) if j==i==k else d if j==i else v[1] if j==k else v[0] for j,v in enumerate(z))/10
    return 2*(F('8.3')*M*D+F('1.56')*(M*Dw+Mw*D))
# independent symbolic screen algebra; antisymmetric M cancels in STF screen.
m=S.Matrix(3,3,S.symbols('m0:9'))
def stf(X):return X-S.eye(X.rows)*S.trace(X)/X.rows
for i in range(3):
    j,k=(i+1)%3,(i+2)%3
    def R(a,b,c):return sum(S.LeviCivita(l,b,c)*m[a,l] for l in range(3))
    C=S.Matrix(2,2,lambda a,b:-R((j,k)[a],(j,k)[b],i)-R((j,k)[b],(j,k)[a],i))
    sy=(m+m.T)/2
    assert S.simplify(stf(C)-stf(C.subs(dict(zip(m,sy)),simultaneous=True)))==S.zeros(2)
    # squared norm of STF mixed block = 2[(m_jk+m_kj)^2+(m_jj-m_kk)^2]
    assert S.expand(S.trace(stf(C)**2)-2*((m[j,k]+m[k,j])**2+(m[j,j]-m[k,k])**2))==0
# constants justified by squared inequalities.
assert F('8.3')**2 >= F(9,8)*F('7.8')**2
assert F('1.56')**2 >= F(3,4)*F('1.8')**2
# center-time slabs G2785, rounded upwards.
rates={'1.06':(F('.722060'),F('.522573')),'1.064':(F('.753368'),F('.544010')),'1.08':(F('.883649'),F('.635338')),'1.085':(F('.926326'),F('.666519'))}
from cone2772_spacetime_tube import rows
rows=dict(rows)
rows['1.08']=('0.01650919458','0.02394619007','0.04827948919','0.04827948920')
def optical(t,H):
    w0,w1,p0,p1=map(F,rows[t])
    ws,bs=rates[t]
    # exp(2H)<=1/(1-2H), E[u]=H/2, E[|x|^2]=.9 H^2.
    drift=(F('38.371645')*H*H+cap(H)+(ws+2*w1)*H/2)/(1-2*H)
    # phase envelope concave in radius (use exact mean sqrt(3)*H/2 <=.867 H).
    mix=magnetic(F('.867')*H)
    # per-screen <=2*(drift+mix), reconstruction diagonal least-squares <=1/sqrt2 <=.708
    return F('1.416')*(drift+mix)
def clock(t,L,k):
    ws,bs=rates[t]
    R=F('.633') if k==1 else F('1.05')
    return bs*(k*L+L*L/(1-L*L))+F(7,4)*spatial(R*L)
def sign(t,H,L,k):
    ew=optical(t,H);eb=clock(t,L,k);ea=2*ew+eb
    wl,wu,pl,pu=map(F,rows[t])
    err=(ea+eb)*(wu+pu/2)+ea*eb
    return ew,eb,wl*wl-pu*pu/4-err,wu*wu-pl*pl/4+err
if __name__=='__main__':
    print('exact STF mixed projection and coefficient controls PASS')
    for H in map(F,('0.0000001','0.0000003','0.000001','0.000002','0.000003','0.000005','0.00001','0.00002')):
        for t in ('1.06','1.085'):
            ew,eb,lo,hi=sign(t,H,F('.0003'),F(1,2))
            print(t,'H',float(H),'L',.0003,'W error',upp(ew),'B error',upp(eb),'S interval',floor(lo*10**12)/10**12,ceil(hi*10**12)/10**12,flush=True)
    for H,L in [(F('.0000001'),F('.00004')),(F('.0000003'),F('.00004')),(F('.000001'),F('.00004'))]:
        for t in ('1.064','1.08'):
            ew,eb,lo,hi=sign(t,H,L,F(1,2))
            print('root-local',t,'H',float(H),'L',float(L),'W error',upp(ew),'B error',upp(eb),'S interval',floor(lo*10**12)/10**12,ceil(hi*10**12)/10**12,flush=True)
