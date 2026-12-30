"""Wider G3061 model with two-scale replay and exact hat PSD."""
from cone3062_hat_psd import *
def run(face):
    name='aligned' if face else 'separated'
    data=extended(face,'cone3061','cone3061')
    H,t,*_=data;H0,t0=read(face)
    count=0
    for key in H:
        for e,z in H[key].items():
            z0=H0[key][e];f=2**sum(e)
            inter_z(z,z0* f);count+=1
    print(name,'scale replay overlaps',count,flush=True)
    for r in [F(1),F(7,8),F(3,4),F(5,8),F(9,16),F(1,2)]:
        print(name,'rho',float(r),'tail gains',float(data[3]/rem(data,r)[0]),flush=True)
        C=proof(face,r,data,limit=500,model_scale=F(1,64))
        if C:
            Path('cone3063_'+name+'_certificate.json').write_text(json.dumps(C,indent=2)+'\n');return
    raise RuntimeError('no wide proof')
if __name__=='__main__':
    with ThreadPoolExecutor(2) as pool:list(pool.map(run,[True,False]))
