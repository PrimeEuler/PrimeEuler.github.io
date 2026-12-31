import numpy as np, sys
monos = []; entries = {}
cur = None
for line in open('cone3033_poly_coeffs_pruned.txt'):
    if line.startswith('#M'):
        p = line.split(); monos.append([int(p[1]), int(p[2]), int(p[3]), int(p[4])])
    elif line.startswith('E '):
        p = line.split(); cur = (0 if int(p[1]) == 0 else 1, int(p[2]), int(p[3]), int(p[4])); entries[cur] = ([], [])
    elif line.startswith('#') or not line.strip():
        continue
    else:
        p = line.split(); entries[cur][0].append(int(p[0])); entries[cur][1].append(float.fromhex(p[1]))
E = np.array(monos)
RE = np.zeros((len(E), 256)); IM = np.zeros((len(E), 256))
for (ci, i, jj, a), (idxs, mids) in entries.items():
    if not idxs: continue
    tgt = IM if a else RE
    tgt[np.array(idxs, dtype=int), ci * 128 + i * 4 + jj] = np.array(mids)
def audit(path, nsel, nsamp, seed):
    boxes = []
    for line in open(path):
        p = line.split()
        boxes.append((0 if int(p[0]) == 0 else 1, np.array([float(v) for v in p[2:6]]), np.array([float(v) for v in p[6:10]])))
    rng = np.random.default_rng(seed)
    sel = rng.choice(len(boxes), size=min(nsel, len(boxes)), replace=False)
    worst = 1.0; bad = 0; n = 0
    for bi in sel:
        ci, c, w = boxes[bi]
        P = c + (rng.random((nsamp, 4)) * 2 - 1) * w
        MV = np.ones((nsamp, len(E)))
        for j in range(4): MV *= P[:, [j]] ** E[:, j]
        Aall = (MV @ RE[:, ci*128:(ci+1)*128]) + 1j * (MV @ IM[:, ci*128:(ci+1)*128])
        D = 1 + P[:, 0]**2 + P[:, 1]**2 + P[:, 2]**2
        for k in range(nsamp):
            s = np.linalg.svd((Aall[k] / D[k]**10).reshape(32, 4), compute_uv=False)[-1]
            worst = min(worst, s); n += 1
            if s <= 0.000377: bad += 1
    print(f'{path}: audited {len(sel)} of {len(boxes)} passed boxes, {n} samples (32x4 assembly): worst sigma_min {worst:.6g}, samples <= target: {bad}')
audit('batch72_passed.txt', 250, 40, 11)
audit('synth_passed.txt', 143, 40, 7)
