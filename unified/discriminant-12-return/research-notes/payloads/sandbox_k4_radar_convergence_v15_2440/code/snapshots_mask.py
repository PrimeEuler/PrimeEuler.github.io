#!/usr/bin/env python3
"""Disk-backed coefficient snapshots of the frozen v15.1347 evolution.

A runner_core2 callback writes, at every RK node, the Fourier
coefficient arrays (phi, psi, Bv, h, hom_u, sh, P, Pdot, f, fdot) to
one .npz per node in a checkpoint directory. No full coefficient
history is held in memory by the caller: the writer streams slice by
slice (the frozen runner's own internal source series is untouched --
archived bytes preserved; parent row verified identical).

Layout per node file node_XXXX.npz:
  t (scalar), phi, psi, Bv (3,...), h (3,3,...), hom_u (scalar),
  sh (3,), P, Pdot, f (3,...), fdot (3,...)  -- complex128, runner
  normalization (field = ifftn(N^3 * coeff), runner inverse()).
"""
import json, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import runner_core2_mask as runner_core2

FIELDS = ["phi", "psi", "Bv", "h", "P", "Pdot", "f", "fdot"]


def write_snapshots(N, nt, amp, outdir, tf=1.08):
    os.makedirs(outdir, exist_ok=True)
    meta_p = os.path.join(outdir, "meta.json")
    if os.path.exists(meta_p):
        print(f"[snap] checkpoint hit {outdir}")
        return json.load(open(meta_p))
    state = {"j": 0}

    def cb(t, phi, psi, Bv, h0, hom_u, sh0, p0, p1, v0, v1):
        j = state["j"]; state["j"] += 1
        np.savez_compressed(
            os.path.join(outdir, f"node_{j:04d}.npz"),
            t=np.float64(t), phi=phi, psi=psi, Bv=Bv, h=h0,
            hom_u=np.float64(hom_u), sh=np.asarray(sh0),
            P=p0, Pdot=p1, f=v0, fdot=v1)
    row = runner_core2.run(N, nt=nt, tf=tf, amplitude=amp, on_step=cb)
    meta = dict(N=N, nt=nt, tf=tf, amplitude=amp,
                parent_row={k: (float(v) if isinstance(v, float) else v)
                            for k, v in row.items()},
                nodes=state["j"])
    with open(meta_p, "w") as fh:
        json.dump(meta, fh, indent=1)
    print(f"[snap] wrote {state['j']} nodes to {outdir}")
    return meta


def load_node(outdir, j):
    z = np.load(os.path.join(outdir, f"node_{j:04d}.npz"))
    return {k: z[k] for k in z.files}


def node_times(outdir, nt):
    return [float(np.load(os.path.join(outdir, f"node_{j:04d}.npz"))["t"])
            for j in range(nt)]


if __name__ == "__main__":
    N, nt, amp, outdir = int(sys.argv[1]), int(sys.argv[2]), \
        float(sys.argv[3]), sys.argv[4]
    write_snapshots(N, nt, amp, outdir)
