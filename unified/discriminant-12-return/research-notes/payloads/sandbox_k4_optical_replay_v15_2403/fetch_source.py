import sys, base64, hashlib
sys.path.insert(0, "/home/hatch/workspace/d12")
import ghx
BLOB = "9d1f0eec45097272d8ba9edb02b3101e3668d63e"
c = ghx.req("GET", f"/git/blobs/{BLOB}")
raw = base64.b64decode(c["content"])
out = "src/k4_common_full_metric_assembly_v15_1347.py"
with open(out, "wb") as f:
    f.write(raw)
print("bytes:", len(raw), "expected size:", c.get("size"))
print("sha256:", hashlib.sha256(raw).hexdigest())
