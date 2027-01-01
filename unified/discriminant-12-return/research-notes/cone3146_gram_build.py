"""Preconditioned matrix-square comparison, avoiding scalar product norms."""
from pathlib import Path
s=Path('cone3117_tracefree_cover.cpp').read_text()
i=s.index('extern double target;')
s=s[:i]+r'''
// For all u: ||A_n T u||^2 >= 2 Re <Q u,A_n T u> - ||Q u||^2.
// A sufficient certificate for gain >= tau is
// H(h) - (Q^*Q + tau^2 T^*T)/2 >= diag(row remainder).
// Q,T are fixed binary matrices, T invertible (nonzero diagonal of QR).
bool gram_pd(C M[K][K][N],const double rowpen[K],const C (&Q)[R][K],const C (&T)[K][K],double tau){
 Z G[K][K];I ts=sqr(I(tau)),half(.5);
 for(int i=0;i<K;i++)for(int j=i;j<K;j++){
  Z q,t;
  for(int k=0;k<R;k++)q=q+conjZ(Z(Q[k][i]))*Z(Q[k][j]);
  for(int k=0;k<K;k++)t=t+conjZ(Z(T[k][i]))*Z(T[k][j]);
  G[i][j]=Z((q.r+ts*t.r)*half,(q.i+ts*t.i)*half);
  if(i==j&&!(I(M[i][i][0].real()).a>up(G[i][i].b+rowpen[i])))return false;
 }
 for(int stage=0;stage<2;stage++)for(int code=0;code<81;code++){
  int q=code,c[4],s[4],v[4];bool corner=true;
  for(int j=0;j<4;j++){c[j]=q%3;q/=3;s[j]=c[j]-1;v[j]=c[j]==1?-1:1;corner&=c[j]!=1;}
  if(corner!=(stage==0))continue;
  int weights[N]={1,s[0],s[1],s[2],s[3]};
  for(int i=0;i<4;i++)for(int j=i;j<4;j++)weights[ix[i][j]]=i==j?v[i]:s[i]*s[j];
  Z B[K][K];
  for(int i=0;i<K;i++)for(int j=i;j<K;j++){
   I re=I(M[i][j][0].real())-G[i][j].r,im=I(M[i][j][0].imag())-G[i][j].i;
   for(int h=1;h<N;h++)if(weights[h]){
     I a(M[i][j][h].real()),b(M[i][j][h].imag());
     if(weights[h]==1){re=re+a;im=im+b;}else{re=re-a;im=im-b;}
   }
   if(i==j){re=re-I(rowpen[i]);if(!(re.a>0))return false;im=I(0);}
   B[i][j]=Z(re,im);
  }
  if(!pd(B))return false;
 }return true;
}
thread_local bool gramtest=false;
thread_local uint64_t gram_calls=0,gram_hits=0;
'''+s[i:]
# Correct interval field reference; G is a Z
s=s.replace('G[i][i].b+rowpen[i]', 'G[i][i].r.b+rowpen[i]')
a=s.index(' double requested=up(target+1e-12)')
b=s.index('\n}',a)
s=s[:a]+''' double requested=up(target+1e-12),gam=guard(guard(requested+rem)*den),pen[K]{},rowpen[K]{};
 bool possible=true;
 for(int i=0;i<K;i++){
  double v=0;for(int j=0;j<K;j++)v=up(v+Et[i][j]);rowpen[i]=v;pen[i]=up(v+gam);
  if(!(M[i][i][0].real()>pen[i]))possible=false;
 }
 if(possible&&bernstein_pd(M,pen))return requested;
 if(gramtest){gram_calls++;if(gram_pd(M,rowpen,Q,T,up(requested+rem))){gram_hits++;return requested;}}
 return lo;'''+s[b:]
s=s.replace('double l=0;\n tighter=', 'double l=0;\n gramtest=mode>=20;if(gramtest)mode-=20;\n tighter=')
s=s.replace('uint64_t tested=0,pass=0,open=0,hold=0;array<uint64_t,7>', 'uint64_t tested=0,pass=0,open=0,hold=0,gc=0,gh=0;array<uint64_t,7>',1)
s=s.replace('for(int i=0;i<(int)v.size();i++){if(alpha<0)', 'for(int i=0;i<(int)v.size();i++){gram_calls=gram_hits=0;if(alpha<0)')
s=s.replace('bestroot(v[i],r[i],cap,md,mode,alpha);}', 'bestroot(v[i],r[i],cap,md,mode,alpha);r[i].gc=gram_calls;r[i].gh=gram_hits;}')
s=s.replace('for(int j=0;j<=6;j++)cout', 'uint64_t gc=0,gh=0;for(auto&t:r){gc+=t.gc;gh+=t.gh;}cout<<"gram calls "<<gc<<" hits "<<gh<<"\\n";\n for(int j=0;j<=6;j++)cout')
Path('cone3146_gram_cover.cpp').write_text(s)
