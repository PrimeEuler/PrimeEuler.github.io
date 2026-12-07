import numpy as np
from k4_shared_rotor_dark_g2294 import model
for gs,gp in [(.03,.03),(.01,.04),(.07,.02),(.1,.001)]:
    H,st,idx=model(5,gs,gp,12)
    G=np.hypot(gs,gp); D=np.zeros(len(st)); D[idx[1,0]]=gp/G; D[idx[0,1]]=-gs/G
    expected=np.zeros(len(st)); expected[idx[1,1]]=(gp*gp-gs*gs)/G; expected[idx[0,2]]=-2*gs*gp/G
    assert np.max(abs(H@D-expected))<1e-14
    assert abs(np.linalg.norm(H@D)-G)<1e-14
    print(gs,gp,'leakage',np.linalg.norm(H@D))
print('PASS general nonzero coupling leakage')
