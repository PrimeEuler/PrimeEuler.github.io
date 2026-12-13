#!/usr/bin/env python3
"""Step 1b: labeled mask/band-variation experiment + N-sequence mode
audits. Production mask results come from step1_curvature.py and the
deposited gate-2538 outputs; everything here is the k<=6 variant or a
post-hoc audit of production snapshots."""
import sys
sys.path.insert(0, "."); sys.path.insert(0, "../src")
import run_gate2538_mask, snapshots_mask, mode_audit

if __name__ == "__main__":
    which = sys.argv[1]
    if which == "points":
        run_gate2538_mask.run_config("mask24", 24, 25, 0.1)
    elif which == "snaps":
        snapshots_mask.write_snapshots(24, 25, 0.1, "../outputs/snaps_mask24")
    elif which == "audit_mask":
        mode_audit.audit("mask24", "../outputs/snaps_mask24", 24, 25, 0.1)
    elif which == "audit_n32":
        mode_audit.audit("n32", "../outputs/snaps_n32", 32, 25, 0.1)
    print("MASK DRIVER DONE", which)
