import importlib.util, io, contextlib, json
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
arch = load("arch", "src/k4_common_full_metric_assembly_v15_1347.py")
for N, tag in ((16, "n16"), (24, "n24")):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        row_a = arch.run(N, nt=25)
    row_c = json.load(open(f"outputs/optics_{tag}.json"))["parent_row"]
    diffs = {k: (row_a[k], row_c[k]) for k in row_a if row_a[k] != row_c[k]}
    print(f"N={N}:", "EXACT MATCH" if not diffs else f"DIFFS {diffs}")
    assert not diffs
print("ARCHIVE-vs-CORE parent rows identical at N=16,24 (nt=25)")
