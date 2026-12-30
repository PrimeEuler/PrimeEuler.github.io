"""Re-use G3050 outward arithmetic for degree-ten determinant of retained Gram polynomial.
Entry remainders excluded here; G3059 Python separately bounds their effect.
"""
from pathlib import Path
s=Path('cone3050_full_taylor6.cpp').read_text()
a=s[:s.index('J S2;')].replace('DEG=6, N=210','DEG=10, N=1001')
ops=s[s.index('JC operator+(JC a'):s.index('I lam;')]
emit=s[s.index('void emit('):s.index('void evaluate(')]
out=a+'struct JC{J re,im;};\n'+ops+emit+r'''
int main(){
 static_assert(numeric_limits<L>::is_iec559&&numeric_limits<L>::digits>=64);
 assert(fegetround()==FE_TONEAREST);setup();
 JC H[4][4];int i,j,k;string a,b,c,d;
 bool seen[4][4][210]={};
 while(cin>>i>>j>>k){
  if(k<0){cin>>a>>b;continue;}
  cin>>a>>b>>c>>d;
  if(i==4&&j==4)continue;
  assert(i>=0&&i<4&&i<=j&&j<4&&k>=0&&k<210&&!seen[i][j][k]);seen[i][j][k]=true;
  H[i][j].re.a[k]=I(strtold(a.c_str(),nullptr),strtold(b.c_str(),nullptr));
  H[i][j].im.a[k]=I(strtold(c.c_str(),nullptr),strtold(d.c_str(),nullptr));
 }
 for(int i=0;i<4;i++)for(int j=i;j<4;j++){
  for(int k=0;k<210;k++)assert(seen[i][j][k]); H[j][i]=conj(H[i][j]);
 }
 JC det;array<int,4> p={0,1,2,3};do{
  JC term{J(1),J(0)};int n=0;
  for(int i=0;i<4;i++){term=term*H[i][p[i]];for(int j=i+1;j<4;j++)n+=(p[i]>p[j]);}
  det=det+(n%2?-term:term);
 }while(next_permutation(p.begin(),p.end()));
 emit(4,4,det);
}
'''
Path('cone3059_det_extension.cpp').write_text(out)
