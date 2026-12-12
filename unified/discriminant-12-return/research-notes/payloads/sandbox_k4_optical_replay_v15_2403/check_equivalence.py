import importlib.util, io, contextlib, json
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
arch = load("arch", "src/k4_common_full_metric_assembly_v15_1347.py")
core = load("core", "runner_core.py")
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    row_a = arch.run(12)
    row_c = core.run(12)
assert set(row_a) == set(row_c), (set(row_a) ^ set(row_c))
diffs = {k: (row_a[k], row_c[k]) for k in row_a if row_a[k] != row_c[k]}
print("archived row:", json.dumps(row_a, default=float))
print("core     row:", json.dumps(row_c, default=float))
print("EXACT MATCH" if not diffs else f"DIFFS: {diffs}")
assert not diffs
