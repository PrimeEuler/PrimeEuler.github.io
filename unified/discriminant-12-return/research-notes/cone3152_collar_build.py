"""Inward-rounded exact local reserve: no dependence on approximate center .03."""
from pathlib import Path
from fractions import Fraction as F
import json,math
s=Path('cone3117_tracefree_cover.cpp').read_text()
bounds=[]
for name in ('aligned','separated'):
    J=json.loads(Path('cone3091_'+name+'_certificate.json').read_text())
    B=[]
    for a,b in J['canonical_box']:
        u,v=F(a,1<<160),F(b,1<<160);x,y=float(u),float(v)
        if F(x)<u:x=math.nextafter(x,math.inf)
        if F(y)>v:y=math.nextafter(y,-math.inf)
        assert u<=F(x)<F(y)<=v
        B.append((x,y))
    bounds.append(B)
print('inward binary64 bounds',[[[x.hex(),y.hex()] for x,y in b] for b in bounds])
table='{'+','.join('{'+','.join('{'+x.hex()+','+y.hex()+'}' for x,y in b)+'}' for b in bounds)+'}'
a=s.index('bool reserved(const Box&b){')
b=s.index('\nBox child',a)
s=s[:a]+'''bool reserved(const Box&b){
 if(b.chart!=2)return false;
 const double B[2][4][2]='''+table+''';
 for(int k=0;k<2;k++){
   bool ok=true;
   for(int j=0;j<4;j++){
     // All cells are subsets of [-1,1]^4. Clamp outward endpoints to that
     // exact domain, particularly for the aligned t=1 face.
     double lo=max(-1.,nextafter(b.c[j]-b.w[j],-INFINITY));
     double hi=min(1.,nextafter(b.c[j]+b.w[j], INFINITY));
     if(lo<B[k][j][0]||hi>B[k][j][1])ok=false;
   }
   if(ok)return true;
 }
 return false;
}
'''+s[b:]
s=s.replace('double l=0;\n tighter=', '''double l=0;
 // Mode 20 is a scheduling heuristic only: use order3 near either
 // local minimum, otherwise order2. Both proofs use their exact tail.
 if(mode==20){
   bool near=false;
   if(b.chart==2){
     const double c[2][4]={{.07957169249,-.07716614991,-.89663429039,1.},{-.03992269,-.11944161,.92229074,.91171582}};
     for(int k=0;k<2;k++){bool ok=true;for(int j=0;j<4;j++)if(fabs(b.c[j]-c[k][j])>.15)ok=false;near|=ok;}
   }
   mode=near?11:10;
 }
 tighter=''')
Path('cone3152_collar_cover.cpp').write_text(s)
