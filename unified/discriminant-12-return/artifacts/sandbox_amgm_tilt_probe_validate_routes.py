#!/usr/bin/env python3
"""Cross-validate the production b1/dual exact routes against the
checkpointed quality records (which were produced by the independent
xgcd-completion adapted route + anchor agreement at n=16)."""
import sys, json, time
sys.path.insert(0, '.')
import numpy as np
import amgm_lib as L1, tilt_lib as T
import run_probe2 as R

d = json.load(open('results2.json'))
for rec in d['quality']:
    fam, n, seed = rec['family'], rec['n'], rec['seed']
    t0 = time.time()
    B, A, _ = R.build_instance(fam, n, seed)
    Bred = L1.fpylll_reduce(B)
    rows, j, Btie = R.dual_reduced_frac(fam, B, A)
    exb = T.exact_projected_basis_b1(B, Bred)
    exd = T.exact_projected_basis_dual(Btie, rows, j)
    rb, _ = T.rho_from_exact_basis(exb)
    rd, _ = T.rho_from_exact_basis(exd)
    ob = rec['rational_tilts']['b1']['rho']
    od = rec['rational_tilts']['dual']['rho']
    gb = abs(exb["gram_det_float"] - exb["det_formula"]) / exb["det_formula"]
    gd = abs(exd["gram_det_float"] - exd["det_proj"]) / exd["det_proj"]
    print(f'{fam} n={n} seed={seed}: '
          f'b1 new {rb:.10f} vs ckpt {ob:.10f} (rel {abs(rb-ob)/ob:.1e}, '
          f'gram {gb:.1e}) | dual new {rd:.10f} vs ckpt {od:.10f} '
          f'(rel {abs(rd-od)/od:.1e}, gram {gd:.1e}) '
          f'({time.time()-t0:.0f}s)', flush=True)
print('VALIDATION DONE', flush=True)
