"""Reconstruct compact forest from deposited text shards and validate raw SHA."""
from pathlib import Path
import base64,gzip,hashlib
for gate,sha in [(3103,'adff7611e1cca089060c500f2d440f702df159aabcc396491677159efa91daa7'),(3105,'7da5f73a1a9ba467bdde31aabe88cd3d80c94c55d9f6e65d171598a67afbc38b')]:
    pp=sorted(Path('.').glob(f'cone{gate}_forest_b64_part*.txt'))
    assert pp
    s=''.join(p.read_text() for p in pp);data=gzip.decompress(base64.b64decode(s))
    assert hashlib.sha256(data).hexdigest()==sha
    Path(f'cone{gate}_forest_gz_b64.txt').write_text(s)
    Path(f'cone{gate}_forest.txt').write_bytes(data)
    print(gate,len(pp),len(data),sha)
