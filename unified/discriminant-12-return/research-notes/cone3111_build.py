from pathlib import Path
s=Path('cone3101_bestfirst.cpp').read_text()
s=s.replace('cone3098_order_tail_results.txt','cone3109_amgm_tail_table.txt')
# Extra configurable ladders, preserving modes 0--14.
s=s.replace('vector<int> orders= mode==0?', 'vector<int> orders= mode==6?vector<int>{1}:mode==7?vector<int>{1,2}:mode==8?vector<int>{2,3}:mode==9?vector<int>{2,3,4,6}:mode==0?')
Path('cone3111_amgm_cover.cpp').write_text(s)
