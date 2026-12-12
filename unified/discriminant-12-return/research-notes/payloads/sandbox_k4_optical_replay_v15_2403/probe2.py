import sys
sys.path.insert(0, "/home/hatch/workspace/d12")
import ghx
TREE = "e9ca183dc266f0ecf1cdaaa7568034d726793f9d"
t = ghx.req("GET", f"/git/trees/{TREE}?recursive=1")
hits = [x for x in t["tree"] if "k4_common" in x["path"] or "v15_1347" in x["path"]]
for h in hits:
    print(h["type"], h.get("size"), h["sha"], h["path"])
print("truncated:", t.get("truncated"), "total entries:", len(t["tree"]))
