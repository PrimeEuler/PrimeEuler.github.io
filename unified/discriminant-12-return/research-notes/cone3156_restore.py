from pathlib import Path
import base64,gzip,hashlib,json
for g in (3144,3147,3151,3155):
    J=json.loads(Path(f'cone{g}_partition.json').read_text())
    shards=sorted(Path('.').glob(f'cone{g}_forest_b64_part*.txt'));assert shards
    data=gzip.decompress(base64.b64decode(''.join(p.read_text() for p in shards)))
    assert hashlib.sha256(data).hexdigest()==J['forest_sha256']
    Path(f'cone{g}_forest.txt').write_bytes(data)
    print(g,len(shards),len(data),J['forest_sha256'])
