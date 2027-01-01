"""Add fast, sufficient PSD test via separately-concave scalar curvature shifts."""
from pathlib import Path
s=Path('cone3117_tracefree_cover.cpp').read_text()
i=s.index('extern double target;')
s=s[:i]+r'''
// Lambda_max bound (complex Hermitian Gershgorin, using guarded abs).
double curv_upper(C M[K][K][N],int k){
 double answer=0.;
 for(int i=0;i<K;i++){
  double v=M[i][i][k].real();
  for(int j=0;j<K;j++)if(j!=i){C z=M[min(i,j)][max(i,j)][k];v=up(v+guard(abs(z)));}
  answer=max(answer,v);
 }
 return up(answer);
}
// H(h)= multilinear interpolation of H(vertices) - sum A_ii*(1-h_i^2).
// A_ii <= u_i I; all vertex controls shifted by sum max(u_i,0) suffice.
bool corners_pd(C M[K][K][N],const double pen[K]){
 double penalty=0.;
 for(int k=0;k<4;k++)penalty=up(penalty+curv_upper(M,ix[k][k]));
 for(int code=0;code<16;code++){
  int s[4];for(int i=0;i<4;i++)s[i]=(code&(1<<i))?1:-1;
  int w[N]={1,s[0],s[1],s[2],s[3]};
  for(int i=0;i<4;i++)for(int j=i;j<4;j++)w[ix[i][j]]=s[i]*s[j];
  Z B[K][K];
  for(int i=0;i<K;i++)for(int j=i;j<K;j++){
   I re(M[i][j][0].real()),im(M[i][j][0].imag());
   for(int k=1;k<N;k++){
    I a(M[i][j][k].real()),b(M[i][j][k].imag());
    if(w[k]==1){re=re+a;im=im+b;}else{re=re-a;im=im-b;}
   }
   if(i==j){re=re-I(up(pen[i]+penalty));if(!(re.a>0))return false;im=I(0);}
   B[i][j]=Z(re,im);
  }
  if(!pd(B))return false;
 }return true;
}
thread_local bool cornerfast=false;
thread_local uint64_t corner_calls=0,corner_hits=0;
'''+s[i:]
s=s.replace('return bernstein_pd(M,pen)?requested:lo;', 'if(cornerfast){corner_calls++;if(corners_pd(M,pen)){corner_hits++;return requested;}}\n return bernstein_pd(M,pen)?requested:lo;')
s=s.replace('double l=0;\n tighter=', 'double l=0;\n cornerfast=mode>=20;if(cornerfast)mode-=20;\n tighter=')
# Log counters per root (thread locals reset each root), without changing search.
s=s.replace('uint64_t tested=0,pass=0,open=0,hold=0;array<uint64_t,7>', 'uint64_t tested=0,pass=0,open=0,hold=0,cc=0,ch=0;array<uint64_t,7>',1)
s=s.replace('for(int i=0;i<(int)v.size();i++){if(alpha<0)', 'for(int i=0;i<(int)v.size();i++){corner_calls=corner_hits=0;if(alpha<0)')
s=s.replace('bestroot(v[i],r[i],cap,md,mode,alpha);}', 'bestroot(v[i],r[i],cap,md,mode,alpha);r[i].cc=corner_calls;r[i].ch=corner_hits;}')
s=s.replace('for(int j=0;j<=6;j++)cout', 'uint64_t cc=0,ch=0;for(auto&t:r){cc+=t.cc;ch+=t.ch;}cout<<"corner calls "<<cc<<" hits "<<ch<<"\\n";\n for(int j=0;j<=6;j++)cout')
Path('cone3124_corner_cover.cpp').write_text(s)
