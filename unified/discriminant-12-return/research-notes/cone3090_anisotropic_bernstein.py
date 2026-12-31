"""Anisotropic entry-tail G3087 + weighted cofactors G3088 + exact Bernstein G3089."""
from cone3089_weighted_bernstein import *
def data12():
    data=extended8(True);H,t,p,old,high,ptail=data
    for line in Path('cone3069_aligned_det.txt').read_text().splitlines():
        i,j,k,*z=line.split();k=int(k)
        if k>=0 and sum(M12[k])>8:p[M12[k]]=ri(*z[:2])
    return data
if __name__=='__main__':
    # G3089 proof checks this CLI flag to select the anisotropic entry model.
    assert '--anis' in sys.argv
    C=json.loads(Path('cone3089_aligned_certificate.json').read_text())
    old=F(*C['rho']);g=F(*C['det_growth']);data=data12()
    for r in [F(1),F(31,32),F(123,128)]:
        print('trial anisotropic Bernstein',float(r),flush=True)
        z=proof(data,True,r,old,g,limit=6000)
        if z:
            Path('cone3090_aligned_certificate.json').write_text(json.dumps(z,indent=2)+'\n');break
