"""Measured-side timestep refinement: straight transports at nt49
(beta=.04, 3 axes, A=0.1 and A=0), checkpointed into the v15.2500
results dir under _nt49 names."""
import sys, os
sys.path.insert(0, "/home/hatch/workspace/d12/lane_b/sandbox/runs/fw_k4_v2493")
import numpy as np
import fw, run_straight
BASE = fw.CENTER + np.array([0.7, -0.5, 0.3])
for axis in (0, 1, 2):
    for amp in (0.0, 0.1):
        run_straight.run_case(f"st_offc_N24_a{amp}_b0.04_ax{axis}_nt49",
                              24, amp, 49, 0.04, axis, base=BASE)
print("NT49_RERUN_DONE")
