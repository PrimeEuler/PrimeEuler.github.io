"""Generate a depth-88 variant of the audited G2939/G2976 cover.
Only change the fixed storage/depth constant and include target.
"""
from pathlib import Path
s=Path('cone2939_target_spectral.cpp').read_text()
assert s.count('MAXD=64')==1
Path('cone2998_target_spectral_generated.cpp').write_text(s.replace('MAXD=64','MAXD=88'))
s=Path('cone2976_componentwise_cover.cpp').read_text()
assert s.count('"cone2939_target_spectral.cpp"')==1
Path('cone2998_componentwise_generated.cpp').write_text(s.replace('"cone2939_target_spectral.cpp"','"cone2998_target_spectral_generated.cpp"'))
