"""Selective cancellation-aware Taylor products and grouped fallback."""
from pathlib import Path
s=Path('cone3125_grouped_cover.cpp').read_text()
s=s.replace('thread_local bool grouped_product=false,center_even=false;', 'thread_local bool grouped_product=false,center_even=false,selective_product=false;')
s=s.replace('double r;\n if(grouped_product){', '''double r;
 double coarse=X[1]*Y[2]+X[2]*Y[1]+X[2]*Y[2];
 double propagated=x.r*yn+y.r*xn+x.r*y.r;
 if(grouped_product&&(!selective_product||coarse>.125*(propagated+eps*(1+(xn+x.r)*(yn+y.r))))){''')
s=s.replace('}else r=X[1]*Y[2]+X[2]*Y[1]+X[2]*Y[2];','}else r=coarse;')
s=s.replace('double l=0;\n grouped_product=mode>=20;center_even=mode>=40;if(center_even)mode-=40;else if(grouped_product)mode-=20;','''double l=0;
 bool hybrid=mode>=80;
 selective_product=mode>=60;center_even=mode>=40;grouped_product=mode>=20&&!hybrid;
 if(hybrid)mode-=80;else if(selective_product)mode-=60;else if(center_even)mode-=40;else if(grouped_product)mode-=20;''')
s=s.replace('for(int n:orders){r.tried[n]++;l=lower(b,s,e,n);if(l>target){r.hits[n]++;return l;}}','''for(int n:orders){r.tried[n]++;l=lower(b,s,e,n);if(l>target){r.hits[n]++;return l;}}
 if(hybrid){
   grouped_product=true;selective_product=true;center_even=true;
   int n=orders.back();r.tried[n]++;l=lower(b,s,e,n);if(l>target){r.hits[n]++;return l;}
 }''')
Path('cone3130_selective_cover.cpp').write_text(s)
