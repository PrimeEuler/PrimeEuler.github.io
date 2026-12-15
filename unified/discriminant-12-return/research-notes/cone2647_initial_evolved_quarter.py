"""Initial/evolved center: archived curvature and independent source-only replay."""
import sys
import numpy as np
from pathlib import Path
from hashlib import sha256
p=Path(__file__).with_name('cone2643_center_maxwell_source.py')
if not p.exists(): p=Path(__file__).with_name('cone2643.py')
assert sha256(p.read_bytes()).hexdigest()=='2f97e72a6160844927c0c43ddfc06ff6b6ca13f5a9b352873e619e4f06c7ba60'
exec(p.read_text().split('archive={24:')[0])
# time, electric Weyl diagonal, spatial Ricci diagonal, archived full_A7
rows={24:[(1,[-.023702553614457986,.02983630722920688,-.006133753614748893],[2.041797627334354,1.9448952274030664,2.0401361535924094]),(1.02,[-.021015571109746847,.025280544366432373,-.004264973256685629],[1.9614425819862527,1.8743464060835102,1.9566307089052681])],32:[(1,[-.022992444607359205,.018181184347623988,.004811260259735217],[2.0201707564145246,1.9674044442401397,2.019858496891094]),(1.02,[-.020880315544445208,.01575856596091729,.005121749583527486],[1.9427028296619933,1.8957199003494831,1.9371905813339574])],48:[(1,[-.020241869291987024,.0025877070494455907,.0176541622425411],[1.991123486080285,1.997414960054392,1.9905843052642556]),(1.02,[-.01907320268464553,.003760354411775108,.015312848272870005],[1.9170597009119708,1.9224965015873123,1.9110797843510603]),(1.04,[-.017806352197470253,.006848912515270081,.010957439682199806],[1.8518871191789201,1.8559696347462245,1.8319506605413143]),(1.06,[-.016360058631582013,.01110082357842822,.005259235053153274],[1.7933770413980097,1.7959339119053455,1.7544480064545376])],64:[(1,[-.020378793343240803,.004111968680109143,.016266824663131493],[1.9938906295305507,1.9945564542113148,1.9936263205316298]),(1.02,[-.01914592745796946,.004885737727366153,.014260189730603442],[1.919442113636919,1.9198705344268654,1.9138547365720084])]}
Q=lambda p:-(np.roll(p,-1)-np.roll(p,-2))/12
exact=lambda t:9/t**4*float(Bz.subs(h,sqrt(3)*np.log(t)))**2*np.array([.5,.5,-.5])
for N,rr in rows.items():
    for t,w,p in rr:
        w=np.array(w); p=np.array(p); print('archive',N,t,'Wnorm',np.linalg.norm(w),'D',np.linalg.norm(stf(p))/(2*np.linalg.norm(w)),'Q',Q(p),'source-only Q',Q(exact(t)),flush=True)
for t in [1,1.001,1.01,1.02,1.04,1.06,1.08]:
    print('analytic',t,'Q',Q(exact(t)),'stress STF',np.linalg.norm(stf(exact(t))),flush=True)
for N in map(int,sys.argv[1:]):
    init=source(N,1)[0]; print('source',N,1,'Q',Q(init),'STF norm',np.linalg.norm(stf(init)),flush=True)
    for t in [1.02,1.04,1.06]:
        ret,raw,fields=source(N,t); target=Q(exact(t)); qr=Q(ret); dq=Q(ret-init)
        print('source',N,t,'Q',qr,'err',np.linalg.norm(qr-target),'initial-differenced Q',dq,'err diff',np.linalg.norm(dq-target),'raw Q',Q(raw),flush=True)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
