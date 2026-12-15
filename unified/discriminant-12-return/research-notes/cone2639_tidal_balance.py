"""Archived K4 reanalysis: v15.2441 origin t=1.02, and N64 raw events.
Earlier grid rows use diagonals only; N64 events use full tensors.
No new field evolution or finite optical/radar simulation.
"""
import numpy as np
from pathlib import Path
from hashlib import sha256
I=np.eye(3); G=np.diag([-1.,1.,1.,1.]); bg=1/1.02**2
stf=lambda A:A-np.trace(A)*I/3
norm=np.linalg.norm
# Diagonal input: ER, spatial Ricci, from v15.2441 SUMMARY.json.
rows=[(24,[-.021608884721738886,.06823531870581141,-.0024523503281854075],[1.9614425819862527,1.8743464060835102,1.9566307089052681]),(32,[-.020900612729677377,.03922973343194023,.007857576562313347],[1.9427028296619933,1.8957199003494831,1.9371905813339574]),(48,[-.019190228024103664,.0009249287346458674,.018185781213866995],[1.9170597009119708,1.9224965015873123,1.9110797843510603])]
def mat(d,o):
    a,b,c=o; return np.diag(d)+np.array([[0,a,b],[a,0,c],[b,c,0]])
# N64 step1_n64nt9.json full_A7 at origin/offcenter/generic @1.02.
# Symmetrized offdiagonal entries (roundoff-level asymmetry).
raw=[('origin',mat([-.019153896670069698,.004663558120292751,.01704590905095843],[-5.038319499498282e-19,-2.6590322386418107e-18,-4.740356252448085e-19]),mat([1.919442113636919,1.9198705344268654,1.9138547365720084],[9.986156094222178e-19,2.6602951469364733e-18,4.153211704520982e-19]),mat([-.01914592745796946,.004885737727366153,.014260189730603442],[-4.524145238719169e-21,-1.3288846651735739e-18,-2.663750400187592e-19]),[[.9516243900658131,.9703732940722878,-5.327500800375185e-19],[.9946191696525959,.9278069352754506,-2.657769330347148e-18],[.9341734883512594,.9822368187219301,-9.048290477438593e-21]]),('offcenter',mat([-.027926839124736272,.1752132095264597,-.032047291872953056],[1.7649480564058663e-17,4.915563847183953e-18,-5.60424026384222e-19]),mat([2.0309200043089652,1.8005621939588674,2.0309992919777042],[-1.783570412219159e-17,-1.8297160210804575e-18,1.52518207432437e-19]),mat([-.027960111520766592,.0600010319553805,-.032040920434614005],[8.731628502962872e-18,4.000705836643726e-19,-4.841649226680033e-19]),[[1.1651214938088628,.9810375890288734,-9.683298453360067e-19],[.9538198273299714,.9619814451576665,8.001411673287447e-18],[.9851580417770907,1.161080328729384,1.7463257005925744e-17]]),('generic',mat([-.0059293369560124145,.08304124589430943,-.015435465925363465],[-.030984895816768037,.002555147300938744,-.001817944896954824]),mat([1.96721787610494,1.8675684737985998,1.9775679691703791],[.03509272270633561,-.0004670407909434608,-.00014414129622313397]),mat([-.011604933086839792,.027540948610311762,-.01593601552347182],[-.013438534463600223,.0023216269054670132,-.0018900155450663908]),[[1.0579241236927202,.9709701954251536,-.003780031090132778],[.9602913759691343,.9689535408423984,.0046432538109340265],[.980476324394505,1.058768087788807,-.02687706892720046]])]
def screen(A):
    return np.array([[(A[a,a]-A[b,b])/2,A[a,b]] for a,b in [(1,2),(2,0),(0,1)]])
def snorm(s):
    return np.sqrt(4/3*np.sum(s[:,0]**2)+2*np.sum(s[:,1]**2))
def report(label,E,P):
    K=(np.trace(P)+np.trace(E))/2*I-P-E; dK=K-bg*I
    W=(stf(E)-stf(K))/2; S=stf(E)+stf(K)
    defect=norm(S)/(2*norm(W)); cosine=-np.sum(E*dK)/(norm(E)*norm(dK))
    print(label,'anti-alignment',cosine,'STF defect',defect,'W norm',norm(W),'RicSTF norm',norm(stf(P)),'trace sum',np.trace(E+dK))
    return K,W,defect
for n,e,p in rows: report(n,np.diag(e),np.diag(p))
worst=0.
for label,E,P,W0,O in raw:
    K,W,d=report('N64 '+label,E,P)
    opt=np.array(O); q=np.column_stack((-(opt[:,0]-opt[:,1])/12,-opt[:,2]/6))
    radarquarter=-screen(E)/3; Q=q-radarquarter
    obs=snorm(Q)/snorm(q)
    worst=max(worst,norm(W-W0),abs(obs-d),norm(q+screen(W)/3))
    print('optical/radar local contraction ratio',obs,'diag-only unweighted ratio',norm(Q[:,0])/norm(q[:,0]))
assert worst<1e-12
print('archive Weyl/optical residual',worst)
# Independent spatial Riemann + Ricci contractions, arbitrary symmetric blocks.
eps=np.zeros((3,3,3))
for a,b,c in [(0,1,2),(1,2,0),(2,0,1)]: eps[a,b,c]=1;eps[a,c,b]=-1
rng=np.random.default_rng(2639); err=0.
for _ in range(300):
    A=rng.normal(size=(3,3)); E=(A+A.T)/2; A=rng.normal(size=(3,3)); K=(A+A.T)/2
    R=np.zeros((4,4,4,4)); R[1:,0,1:,0]=E;R[0,1:,1:,0]=-E;R[1:,0,0,1:]=-E;R[0,1:,0,1:]=E
    R[1:,1:,1:,1:]=np.einsum('iab,jcd,ij->abcd',eps,eps,K)
    Ric=np.einsum('ac,abcd->bd',G,R); scal=np.sum(G*Ric)
    C=R-.5*(np.einsum('ac,bd->abcd',G,Ric)-np.einsum('ad,bc->abcd',G,Ric)-np.einsum('bc,ad->abcd',G,Ric)+np.einsum('bd,ac->abcd',G,Ric))+scal/6*(np.einsum('ac,bd->abcd',G,G)-np.einsum('ad,bc->abcd',G,G))
    W=C[1:,0,1:,0]; KW=np.einsum('iab,jcd,abcd->ij',eps,eps,C[1:,1:,1:,1:])/4
    q=[]
    for k in range(3):
        a,b=(k+1)%3,(k+2)%3; inds=[a+1,b+1]; O=R[np.ix_(inds,[0],inds,[0])][:,0,:,0]+R[np.ix_(inds,[k+1],inds,[k+1])][:,0,:,0]
        q.append([-(O[0,0]-O[1,1])/12,-O[0,1]/6])
    q=np.array(q); Q=q+screen(E)/3
    err=max(err,norm(KW+W),norm(stf(E)-stf(K)-2*W),norm(stf(E)+stf(K)+stf(Ric[1:,1:])),abs(snorm(screen(W))-norm(W)),norm(Q+screen(Ric[1:,1:])/6))
assert err<1e-11
print('300 random curvature controls max residual',err)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
