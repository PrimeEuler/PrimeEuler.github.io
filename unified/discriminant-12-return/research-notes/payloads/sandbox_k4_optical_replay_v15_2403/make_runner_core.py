#!/usr/bin/env python3
"""Build runner_core.py from the archived v15.1347 source by exact textual surgery.

The archived file src/k4_common_full_metric_assembly_v15_1347.py is NEVER written;
its SHA-256 is verified before and after. Transformations (each anchor asserted
to match exactly once):
 1. run() gains keyword args on_step=None, grid_out=None.
 2. After the mask line, grid_out is filled with q,k,k2,mask,N,L.
 3. The end-of-run reconstruction block (source(t) .. Bvd line) is factored into a
    nested helper reconstruct(t,p,v,h,sh) returning also Hdd and the source tuple;
    the end block calls it (identical formulas, identical order of operations).
 4. A nested _emit() calls reconstruct at the initial state and after every RK4
    step, forwarding (t, phi, psi, Bv, h[0].copy(), hom_u, sh[0].copy()) to on_step.
    hom_u = 1.5*R*(t-1)/t**2 exactly as the parent's end block.
 5. The __main__ block is stripped (runner_core is a library).
"""
import hashlib, sys

SRC = "src/k4_common_full_metric_assembly_v15_1347.py"
EXPECTED_SHA = "324d02169b3791f7bf07efa7a8c65450a4c5c7ddb48951880811355b59c995f5"

raw = open(SRC, "rb").read()
sha = hashlib.sha256(raw).hexdigest()
assert sha == EXPECTED_SHA, f"archived source hash drift: {sha}"
text = raw.decode("utf-8")
lines = text.split("\n")

# --- locate the reconstruction block in the end-of-run section ---
tf_line = " t=tf;r,rd,Fn,Fnd,Fperp,Tnn,Tnp,Ttt,R,Pi=source(t)"
idx_tf = [i for i, l in enumerate(lines) if l == tf_line]
assert len(idx_tf) == 1, idx_tf
idx_tf = idx_tf[0]
idx_bvd = [i for i in range(idx_tf + 1, len(lines)) if lines[i].startswith(" Bvd=")]
assert len(idx_bvd) == 1, idx_bvd
idx_bvd = idx_bvd[0]
chunk = lines[idx_tf:idx_bvd + 1]
# helper body: first line is the part after 't=tf;', rest get one extra space indent
first = chunk[0].split(";", 1)[1]
helper_body = ["  " + first] + [(" " + l) if l.strip() else l for l in chunk[1:]]
helper_body.append("  return phi,psi,psid,Bv,Bvd,Hdd,r,rd,Fn,Fnd,Fperp,Tnn,Tnp,Ttt,R,Pi")
RET = "phi,psi,psid,Bv,Bvd,Hdd,r,rd,Fn,Fnd,Fperp,Tnn,Tnp,Ttt,R,Pi"
lines[idx_tf:idx_bvd + 1] = [" t=tf", f" {RET}=reconstruct(t,p,v,h,sh)"]

# --- insert reconstruct/_emit after the rhs definition ---
rhs_end = "          np.stack((sh[1],-3*sh[1]/t-2*sh[0]/t**2+9*Pi/t**4)))"
idx_rhs = [i for i, l in enumerate(lines) if l == rhs_end]
assert len(idx_rhs) == 1, idx_rhs
idx_rhs = idx_rhs[0]
insert = ([" def reconstruct(t,p,v,h,sh):"] + helper_body +
          [" def _emit(t,p,v,h,sh):",
           "  if on_step is None:return",
           f"  {RET}=reconstruct(t,p,v,h,sh)",
           "  on_step(t,phi,psi,Bv,h[0].copy(),1.5*R*(t-1)/t**2,np.array(sh[0]))",
           " _emit(ts[0],p,v,h,sh)"])
lines[idx_rhs + 1:idx_rhs + 1] = insert

# --- RK4 loop: emit after each step ---
loop_line = "  for x,aa,bb,cc,dd in zip(u,a,b,c,d):x+=dt*(aa+2*bb+2*cc+dd)/6"
idx_loop = [i for i, l in enumerate(lines) if l == loop_line]
assert len(idx_loop) == 1, idx_loop
lines.insert(idx_loop[0] + 1, "  _emit(ts[j+1],p,v,h,sh)")

# --- strip __main__ block ---
idx_main = [i for i, l in enumerate(lines) if l.startswith('if __name__==')]
assert len(idx_main) == 1, idx_main
lines = lines[:idx_main[0]]

text = "\n".join(lines)

# --- signature + grid_out (string-level, exactly one match each) ---
sig_old = "def run(N=12,nt=13,tf=1.08,amplitude=0.1):"
assert text.count(sig_old) == 1
text = text.replace(sig_old, "def run(N=12,nt=13,tf=1.08,amplitude=0.1,on_step=None,grid_out=None):")
mask_old = " mask=(k2>0)&np.all(abs(q)<N/2*2*pi/L,axis=0)\n"
assert text.count(mask_old) == 1
text = text.replace(mask_old, mask_old + " if grid_out is not None:grid_out.update(dict(q=q,k=k,k2=k2,mask=mask,N=N,L=L))\n")

header = ('#!/usr/bin/env python3\n'
          '"""RUNNER CORE — derived from archived Gravity v15.1347 source by exact textual\n'
          'surgery (see make_runner_core.py). Archived bytes preserved untouched:\n'
          'sha256 324d02169b3791f7bf07efa7a8c65450a4c5c7ddb48951880811355b59c995f5.\n'
          'Only changes: run() kwargs, grid_out fill, end-block reconstruction factored\n'
          'into reconstruct() helper, per-step _emit() callback, __main__ stripped.\n'
          '"""\n')
# drop original shebang, prepend header (header carries its own shebang)
body = text.split("\n", 1)[1] if text.startswith("#!") else text
out = header + body
with open("runner_core.py", "w") as f:
    f.write(out)

# re-verify archived bytes untouched
sha2 = hashlib.sha256(open(SRC, "rb").read()).hexdigest()
assert sha2 == EXPECTED_SHA
print("runner_core.py written:", len(out), "bytes; archived sha256 still", sha2)
