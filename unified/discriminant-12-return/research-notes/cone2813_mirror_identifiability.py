"""Exact rank, nullspace and parity controls for selected mirror rays."""
import sympy as S
from cone2812_mirror_response import M,params,f,g,D,outputs
F=S.Rational
# calibrated incoming offset and angle; 8 mirror parameters.
def matrix(ds,channels=(0,1,2,3),h=F(1,2),gg=None,unknown_input=False):
    idx=list(range(10 if unknown_input else 8));gg=h if gg is None else gg
    return S.Matrix.vstack(*[M.subs({f:h,g:gg,D:d}).extract(channels,idx) for d in ds])
def report(ds,channels,name,**kw):
    A=matrix(ds,channels,**kw)
    print(name,'D',list(map(str,ds)),'shape',A.shape,'rank',A.rank(),'nullspace',[list(x) for x in A.nullspace()],flush=True)
    return A
if __name__=='__main__':
    H=F(1,2);ds=(F(3,2),-F(3,2),F(2),-F(2));un=(F(1),-F(1))
    for vs in [(F(1),),(F(2),),un,ds[:2],ds]:
        for ch,name in [((0,),'focus'),((1,),'angle'),((1,2),'external angle/position'),((1,2,3),'external all'),((0,1,2,3),'all')]:
            report(vs,ch,name)
    # symmetric source rays parity separation.
    A=matrix(ds,(0,));assert A.rank()==3
    assert matrix(ds,(0,1)).rank()==6
    assert matrix(ds).rank()==8
    # Opposite weighted tilt blind in output angle and delay at every D.
    hidden=S.Matrix([0,0,1,0,0,0,-1,0])
    assert matrix(ds,(1,3))*hidden==S.zeros(2*len(ds),1)
    print('opposed tilt focus,angle,intercept,delay for D=2',list(matrix((F(2),))*hidden))
    # Find explicit one-ray full external null that has nonzero focal signal.
    E=matrix((F(2),),(1,2,3));G=matrix((F(2),),(0,))
    p=next(p for p in E.nullspace() if G.dot(p)!=0)
    p=p*S.ilcm(*[v.q for v in p]);assert E*p==S.zeros(3,1) and G.dot(p)!=0
    print('single D=2 all-external-null control',list(p),'focal signal',G.dot(p),flush=True)
    # Check whether all channels can infer uncalibrated incoming changes.
    for vs in (un,ds,ds+(F(3),-F(3))):
        report(vs,(0,1,2,3),'unknown input all',unknown_input=True)
    # Full rank for unequal scales and quarter-grid using same four nonunity signed heights.
    for h,gg in ((F(1,4),F(1,4)),(F(1,2),F(1,4)),(F(1,4),F(1,2))):
        assert matrix(ds,h=h,gg=gg).rank()==8
        print('full rank case',h,gg,flush=True)
