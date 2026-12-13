#!/usr/bin/env python3
"""Gate 2539 continuity addendum (as run). The first continuity test
in run_gate2539.py measured |g(t+1e-6) - g(t-1e-6)| across a nominal
stencil-switch time -- that is the function's own variation over the
interval (~|gdot|*2e-6), NOT a discontinuity. The corrected measures
here: (i) stencil-width sensitivity (width 5 vs 7 interpolants at the
same t), bounding interpolant ambiguity; (ii) evaluator-only peak RSS.
(The same-t forced-stencil comparison in the original addendum was
defeated by the evaluator's stencil cache and returned a trivial 0;
the width-sensitivity figure supersedes it.)"""
import json, resource, sys
import numpy as np
sys.path.insert(0, ".")
from evaluator import DiskEvaluator, CENTER
from curv import POINTS

meta = json.load(open("../outputs/snaps_n24/meta.json"))
ev5 = DiskEvaluator("../outputs/snaps_n24", meta, width=5)
ev7 = DiskEvaluator("../outputs/snaps_n24", meta, width=7)
X = CENTER + POINTS["generic"]
worst = 0.0
for t in np.linspace(1.001, 1.079, 40):
    g5, _, _ = ev5.metric(float(t), X)
    g7, _, _ = ev7.metric(float(t), X)
    worst = max(worst, float(np.abs(g5 - g7).max()))
res = {"stencil_width_sensitivity_g": worst,
       "evaluator_only_peak_rss_mb":
           resource.getrusage(resource.RUSAGE_SELF).ru_maxrss / 1024.0}
print(json.dumps(res, indent=1))
json.dump(res, open("../outputs/g2539_continuity_fix.json", "w"), indent=1)
