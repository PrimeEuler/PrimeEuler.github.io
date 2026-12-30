"""Uniform strict minimizer inequalities on explicit collars across G3027 slab.
At fixed lambda equal to branch value, its Schur scalar is strictly convex
and zero stationary; aligned normal sign excludes inward points."""
from cone3037_wide_parametric import *
from pathlib import Path
import json
boxes=json.loads(Path('cone3037_wide_parametric_boxes.json').read_text())
def check(face,bits):
    T,K=loadT(face);r=S>>bits;name='aligned' if face else 'separated';B=boxes[name]
    W=I.raw(*boxes['common']);rad=B['radii'];q0=qcenter(face);dims=3 if face else 4
    # The entire parametric root box must lie inside geometry collar.
    assert all(t<r for t in rad[:dims])
    Q=[I.raw(a.a-r,a.a+r) for a in q0[:4]]
    if face:Q[3]=I.raw(S-r,S)
    Q+=[W];lam=I.raw(cen[7]-rad[-1],cen[7]+rad[-1])
    _,__,H,normal,slope,tail=branch(Q,lam,T,K,list(range(dims)))
    pd,e=cong(H);ok=pd and (not face or normal.b<0)
    print('face',face,'halfwidth bits',bits,'radius',float(F(r,S)),'Hessian congruence error',float(e),'normal lambda slope',normal.show(),'max parametric displacement bound',float(F(max(rad[:dims]),S)),'pass',ok,flush=True)
    return ok
if __name__=='__main__':
    # Separately optimize collar sizes, verify full common slab and root containment.
    def run(face):
        for bits in ([25,26,27] if face else [23,24,25,26,27]):
            if check(face,bits):
                print('certified full-slab collar',face,'2^-'+str(bits),flush=True);return bits
        raise RuntimeError('no full slab collar')
    with ThreadPoolExecutor(2) as pool:a,b=list(pool.map(run,[True,False]))
    print('local uniqueness theorem across the entire frozen frequency slab; two collars',a,b,'global exterior OPEN',flush=True)
