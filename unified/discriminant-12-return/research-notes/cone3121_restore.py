"""Restore two compact exact forests, checking pinned SHA256 before use."""
from pathlib import Path
import base64,gzip,hashlib,json
for gate in (3113,3119):
    sha=json.loads(Path(f'cone{gate}_partition.json').read_text())['forest_sha256']
    pp=sorted(Path('.').glob(f'cone{gate}_forest_b64_part*.txt'));assert pp
    s=''.join(p.read_text() for p in pp);data=gzip.decompress(base64.b64decode(s))
    assert hashlib.sha256(data).hexdigest()==sha
    Path(f'cone{gate}_forest_gz_b64.txt').write_text(s)
    Path(f'cone{gate}_forest.txt').write_bytes(data)
    print(gate,len(pp),len(data),sha)
