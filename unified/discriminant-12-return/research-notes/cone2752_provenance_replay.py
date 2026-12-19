"""Additive Round 804 repair: clean log, no mutation of historical files."""
from pathlib import Path
import hashlib, tempfile, shutil, subprocess, sys
root=Path(__file__).resolve().parent
clean=root/'cone2741_extended_monotone_results_clean804.txt'
v=clean.read_bytes()
assert len(v)==4418 and b'\0' not in v
assert hashlib.sha256(v).hexdigest()=='db08842d65fcf01cf747f208a3504b492c8cda08d735d2511aeaa7711a31da73'
with tempfile.TemporaryDirectory() as tmp:
    d=Path(tmp)
    for name in ('cone2745_extended_cover_replay.py','cone2744_extended_positivity_results.txt','cone2738_extended_points_results.txt','cone2742_crossing_points_results.txt'):
        shutil.copyfile(root/name,d/name)
    shutil.copyfile(clean,d/'cone2741_extended_monotone_results.txt')
    out=subprocess.check_output([sys.executable,'cone2745_extended_cover_replay.py'],cwd=d)
    assert out==(root/'cone2745_extended_cover_replay_results.txt').read_bytes()
print('clean prefix bytes',len(v),'sha256',hashlib.sha256(v).hexdigest())
print('unchanged G2745 replay byte-identical with archived output')
print(out.decode(),end='')
