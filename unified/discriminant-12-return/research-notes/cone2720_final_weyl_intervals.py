"""Finite-time continuum interval, without dynamic FFT, using improved remainder."""
from cone2716_reference_interval import *
from cone2717_refined_reference_tail import sharp
from cone2718_screen_cancellation import cap as improved
from cone2713_pair_tail import upp
if __name__=='__main__':
    J=64;fs=init(J);D=data()
    for t in map(F,('1.02','1.04','1.06')):
        Wl,P=local(t,D);W=ref(J,t,fs)+pack([fromiv(x) for x in Wl]);p=fromiv(P)
        # interval norm using directed endpoints; spare 1e-16 on squared norm
        m=np.where((W.l>0)|(W.h<0),np.minimum(abs(W.l),abs(W.h)),0)
        M=np.maximum(abs(W.l),abs(W.h))
        nlo=lower(np.sqrt(lower(np.sum(lower(m*m)))-1e-16))
        nhi=upper(np.sqrt(upper(np.sum(upper(M*M)))+1e-16))
        e0=sharp(J);e1=improved(t,128);e=upper(float(e0+e1))
        lo=lower(nlo-e);hi=upper(nhi+e);assert lo>0
        dlo=lower(p.l/(2*hi));dhi=upper(p.h/(2*lo))
        print('t',float(t),'W anchor',W.l.tolist(),W.h.tolist(),'norm',nlo,nhi,'Pnorm',p.l,p.h,flush=True)
        print('reference tail',upp(e0),'dynamic remainder',upp(e1),'total',upp(e0+e1),flush=True)
        print('CERTIFIED W norm',lo,hi,'D',dlo,dhi,flush=True)
