"""Benchmark homogeneous denominator clearing vs original inverseD Taylor."""
from pathlib import Path
s=Path('cone3111_amgm_cover.cpp').read_text()
s=s.replace('thread_local CA mat[R][K];','thread_local CA mat[R][K];\nthread_local bool homogeneous=false;\nthread_local double scale_hi=1;')
s=s.replace('A di=inverseD(D,dlo);','''A di; A powD[11]; int degree=0;scale_hi=1;
 if(homogeneous){
   // Arbitrary fixed positive binary scale g; both numerator and denominator use it.
   double g=1/D.a[0];di=A(g);A d=D*g;
   for(const auto&t:terms)degree=max(degree,t.x+t.y+t.z+2);
   assert(degree<=10);
   powD[0]=A(1);
   double hi=d.norm();
   for(int j=1;j<=degree;j++){powD[j]=powD[j-1]*d;scale_hi=up(scale_hi*hi);}
 }else di=inverseD(D,dlo);''')
s=s.replace('P v=val[j][t.x][t.y][t.z][t.e]*t.coef;', 'P v=val[j][t.x][t.y][t.z][t.e]*t.coef;if(homogeneous)v=v*powD[degree-t.x-t.y-t.z-2];')
s=s.replace('double den=guard(spec(Q)*spec(T)),rem=', 'double den=guard(guard(spec(Q)*spec(T))*scale_hi),rem=')
s=s.replace('double l=0;\n tighter=', 'double l=0;\n homogeneous=mode>=20;if(homogeneous)mode-=20;\n tighter=')
Path('cone3114_rational_cover.cpp').write_text(s)
