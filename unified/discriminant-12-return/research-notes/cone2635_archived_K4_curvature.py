"""Reanalysis of v15.2441 SUMMARY.json, origin, t=1.02, A=.1.
No metric regeneration. Inputs are the four archived same-event rows.
"""
import numpy as np
from hashlib import sha256
from pathlib import Path
rows=[
(24,25,[-.021608884721738886,.06823531870581141,-.0024523503281854075],[.044174083655887125,1.9614425819862527,1.8743464060835102,1.9566307089052681]),
(32,25,[-.020900612729677377,.03922973343194023,.007857576562313347],[.02618669726457621,1.9427028296619933,1.8957199003494831,1.9371905813339574]),
(48,17,[-.019190228024103664,.0009249287346458674,.018185781213866995],[-.00007951807559080248,1.9170597009119708,1.9224965015873123,1.9110797843510603]),
(64,9,[-.019153896670069698,.004663558120292751,.01704590905095843],[.002555570501181482,1.919442113636919,1.9198705344268654,1.9138547365720084])]
t=1.02; k0=1/t**2
print('background K diagonal',k0)
for n,nt,e,ric in rows:
    e=np.array(e); ric=np.array(ric); E=e.sum(); assert abs(E-ric[0])<1e-13
    K=(ric[1:].sum()+E)/2
    k=K-ric[1:]-e
    assert abs(k.sum()-K)<1e-13
    # In the cyclic screen for axis i, tr O_even=tr E-E_i+tr K-K_i.
    o=E-e+K-k
    assert np.max(abs(o-(ric[0]+ric[1:])))<1e-13
    dk=k-k0; dK=dk.sum()
    # Bounded trace-normalized quantity; signed trace pair is more informative
    # than dividing by a near-zero electric trace.
    norm=np.hypot(E,K); pair=np.array([-E,K])/norm
    # Lower bound on full Frobenius isotropic comparator mismatch: off-diagonal
    # components, not supplied by summary, can only increase this bound.
    errs=[]
    for sign in [-1,1]:
        a=max(0.,(-E+sign*K)/6)
        errs.append(np.linalg.norm(np.r_[e+a,k-sign*a])/np.linalg.norm(np.r_[e,k]))
    print(f'N={n} nt={nt} E={E:.12g} K={K:.12g} C={-K/E:.9g} invC={-E/K:.9g} pair={pair} Kdiag={k} deltaK={dk} deltaC={-dK/E:.9g} deltaRicScalar={2*(dK-E):.9g} opticaltrace={o} residual_hyp,dS={errs}')
# 200 random algebraic Riemann tensors test diagonal reconstruction independently
rng=np.random.default_rng(2635); eps=np.zeros((3,3,3));
for i,j,k in [(0,1,2),(1,2,0),(2,0,1)]: eps[i,j,k]=1;eps[i,k,j]=-1
G=np.diag([-1.,1,1,1]); worst=0.
for _ in range(200):
    a=rng.normal(size=(3,3)); E=(a+a.T)/2; a=rng.normal(size=(3,3)); K=(a+a.T)/2
    M=rng.normal(size=(3,3)); M-=np.eye(3)*np.trace(M)/3
    R=np.zeros((4,4,4,4)); R[1:,0,1:,0]=E; R[0,1:,1:,0]=-E; R[1:,0,0,1:]=-E; R[0,1:,0,1:]=E
    R[1:,1:,0,1:]=-np.einsum('iab,ik->abk',eps,M); R[1:,1:,1:,0]=-R[1:,1:,0,1:]; R[0,1:,1:,1:]=R[1:,1:,0,1:].transpose(2,0,1); R[1:,0,1:,1:]=-R[0,1:,1:,1:]
    R[1:,1:,1:,1:]=np.einsum('iab,jcd,ij->abcd',eps,eps,K)
    assert np.max(abs(R+R.transpose(0,2,3,1)+R.transpose(0,3,1,2)))<1e-12
    ric=np.einsum('ac,abcd->bd',G,R); Kr=(np.trace(ric[1:,1:])+np.trace(E))/2*np.eye(3)-ric[1:,1:]-E
    worst=max(worst,np.max(abs(Kr-K)))
assert worst<1e-12
print('200 algebraic reconstructions max error',worst)
print('SHA256',sha256(Path(__file__).read_bytes()).hexdigest())
# Archived local full_A7 optical blocks from g2534_n24/n32/n48nt17.json.
# These are curvature contractions, not independent propagated ray measurements.
optical_diag=[
[[1.0323538504441876,.9732628151979523],[.9760108427227598,.9425096470166376],[.9541062808043985,1.0466985117567567]],
[[.9950815798406749,.9738079470858951],[.9869553639350018,.9349512336790574],[.9450497577939042,1.018327520804629]],
[[.9469375975570946,.9700425852792849],[.9955945427133768,.9268224407983449],[.9326665760413141,.9783336902341557]]]
err=0.
for (n,nt,e,ric),o in zip(rows,optical_diag):
    e=np.array(e); ric=np.array(ric); k=(ric[1:].sum()+e.sum())/2-ric[1:]-e
    for axis in range(3):
        a,b=(axis+1)%3,(axis+2)%3
        err=max(err,np.max(abs(np.array(o[axis])-[e[a]+k[b],e[b]+k[a]])))
assert err<1e-12
print('9 archived optical diagonal pairs, max residual',err)
for n,nt,e,ric in rows:
    e=np.array(e); ric=np.array(ric); k=(ric[1:].sum()+e.sum())/2-ric[1:]-e; dk=k-k0
    # Background-subtracted signed trace pair and diagonal norm ratio.
    en=np.linalg.norm(e); kn=np.linalg.norm(dk)
    weyl=e-(ric[0]-ric[1:])/2-(ric[1:].sum()-ric[0])/6
    print('field-only',n,'E norm',en,'deltaK norm',kn,'deltaK/E norm',kn/en,'Weyl E diag',weyl,'deltaK trace',dk.sum(),'K trace fraction',k.sum()/(3*k0))
print('final SHA256',sha256(Path(__file__).read_bytes()).hexdigest())
