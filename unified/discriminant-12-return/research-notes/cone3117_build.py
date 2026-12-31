from pathlib import Path
s=Path('cone3111_amgm_cover.cpp').read_text()
assert s.count('cone3109_amgm_tail_table.txt')==1
Path('cone3117_tracefree_cover.cpp').write_text(s.replace('cone3109_amgm_tail_table.txt','cone3116_tracefree_tail_table.txt'))
