"""Use G3059's reduced tail in G3052 exact allocation; preserve radius-dependent bound."""
from cone3059_det_remainder import *
def run(face):
    name='aligned' if face else 'separated';data=extended(face);H,tails,p,*_=data
    for k in range(16,3,-1):
        r=F(k,16);tau,err,extra=rem(data,r);candidates=[]
        for f in ([F(0),F(1,4),F(1,2),F(3,4),F(1)] if face else [F(0)]):
            out=certify(face,r,f,(H,tails,p,tau))
            if out is None:continue
            em,C=out
            print(name,'rho',float(r),'normal fraction',float(f),'row cap',float(em),'PASS',bool(C),flush=True)
            if C:candidates.append((em,C))
        if candidates:
            em,C=min(candidates,key=lambda x:x[0])
            C['remainder']=[tau.numerator,tau.denominator]
            Path('cone3060_'+name+'_certificate.json').write_text(json.dumps(C,indent=2)+'\n')
            print(name,'radius',float(r*scale),'cap',float(em),flush=True);return
    raise RuntimeError('failed')
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:list(pool.map(run,[True,False]))
