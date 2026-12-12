import sys
sys.path.insert(0, "/home/hatch/workspace/d12")
import ghx
REF = "bc093a84ca34e48e873da6bc8b8b8ba4ff96cf04"
try:
    commit = ghx.req("GET", f"/commits/{REF}")
    print("commit found:", commit["sha"], "|", commit["commit"]["message"].split("\n")[0][:100])
    print("tree:", commit["commit"]["tree"]["sha"])
except Exception as e:
    print("commit fetch failed:", e)
