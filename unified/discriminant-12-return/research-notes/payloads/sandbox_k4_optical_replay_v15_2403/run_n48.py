from optics import run_one
import json
d = run_one("n48nt17", 48, 17, 0.1)
print("source_mean=%.6e" % d["parent_row"]["source_mean"])
for ax in "xyz":
    a = d["axes"][ax]
    print(ax, "q=%+.6e Z=%+.6e resid_full=%+.6e q_hom=%+.4e" % (
        a["q_byparts"], a["Z_byparts_final"], a["resid_full"], a["q_hom"]))
