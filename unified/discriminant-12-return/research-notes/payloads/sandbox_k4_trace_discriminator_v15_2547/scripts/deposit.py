#!/usr/bin/env python3
"""Deposit v15.2547: ledger entry + payload in ONE git-tree commit
via the GitHub Git Data API (ghx). Byte-verifies afterwards.
Usage: deposit.py <expected_head_sha> — aborts if live HEAD differs."""
import base64, hashlib, json, os, sys
sys.path.insert(0, "/home/hatch/workspace/d12")
import ghx

HERE = os.path.dirname(os.path.abspath(__file__))
LEDGER_LOCAL = os.path.join(
    HERE, "Cone_Derivation_Ledger_v15.2547_Sandbox_K4_Trace_Discriminator_Return.md")
LEDGER_REPO = "unified/discriminant-12-return/ledger/" \
    "Cone_Derivation_Ledger_v15.2547_Sandbox_K4_Trace_Discriminator_Return.md"
PAYLOAD_LOCAL = os.path.join(HERE, "payload", "sandbox_k4_trace_discriminator_v15_2547")
PAYLOAD_REPO = "unified/discriminant-12-return/research-notes/" \
    "payloads/sandbox_k4_trace_discriminator_v15_2547"
EXPECTED_HEAD = sys.argv[1]


def main():
    repo = ghx.req("GET", "")
    branch = repo["default_branch"]
    ref = ghx.req("GET", f"/git/ref/heads/{branch}")
    head_sha = ref["object"]["sha"]
    print("branch", branch, "HEAD", head_sha)
    assert head_sha == EXPECTED_HEAD, "HEAD moved; aborting"
    head_commit = ghx.req("GET", f"/git/commits/{head_sha}")
    base_tree = head_commit["tree"]["sha"]

    files = [(LEDGER_LOCAL, LEDGER_REPO)]
    for dirpath, _, names in os.walk(PAYLOAD_LOCAL):
        for n in sorted(names):
            lp = os.path.join(dirpath, n)
            rel = os.path.relpath(lp, PAYLOAD_LOCAL)
            files.append((lp, f"{PAYLOAD_REPO}/{rel}"))
    print(f"{len(files)} files to deposit")
    tree_entries = []
    local_hash = {}
    for lp, rp in files:
        raw = open(lp, "rb").read()
        local_hash[rp] = hashlib.sha256(raw).hexdigest()
        blob = ghx.req("POST", "/git/blobs", {
            "content": base64.b64encode(raw).decode("ascii"),
            "encoding": "base64"})
        tree_entries.append({"path": rp, "mode": "100644",
                             "type": "blob", "sha": blob["sha"]})
    tree = ghx.req("POST", "/git/trees", {"base_tree": base_tree,
                                          "tree": tree_entries})
    commit = ghx.req("POST", "/git/commits", {
        "message": "Ledger v15.2547: Sandbox K4 trace discriminator return "
                   "(gate 2638 + 2642 addendum, comparators 2643-2658) + payload",
        "tree": tree["sha"], "parents": [head_sha]})
    upd = ghx.req("PATCH", f"/git/refs/heads/{branch}",
                  {"sha": commit["sha"]})
    print("new HEAD", upd["object"]["sha"], "commit", commit["sha"])
    ok = True
    for rp, want in local_hash.items():
        meta = ghx.req("GET", "/contents/" + rp)
        got = base64.b64decode(meta["content"])
        h = hashlib.sha256(got).hexdigest()
        if h != want:
            ok = False
            print("MISMATCH", rp, h, want)
    print("byte-verify:", "ALL OK" if ok else "FAILED",
          f"({len(local_hash)} files)")
    assert ok


if __name__ == "__main__":
    main()
