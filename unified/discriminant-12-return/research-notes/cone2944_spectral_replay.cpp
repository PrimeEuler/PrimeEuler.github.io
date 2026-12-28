// Exact-dyadic inputs for independent rational PSD replay of the new spectral bound.
#define main target_main
#include "cone2939_target_spectral.cpp"
#undef main
#include <random>
template<int R> void replay(std::mt19937_64 &rng){
 for(int n=0;n<40;n++){
  double A[R][4];int e=(n%9-4)*10;
  for(int i=0;i<R;i++)for(int j=0;j<4;j++){
   int z=int(rng()%2049)-1024; A[i][j]=std::ldexp((double)z,e-10);
   if(n%4==0&&j>0)A[i][j]=A[i][0]+std::ldexp((double)z,e-25);
   if(n%7==0&&j==3)A[i][j]=0.;
  }
  std::cout<<R<<" "<<std::hexfloat<<specupper(A);
  for(auto &row:A)for(double v:row)std::cout<<" "<<v;
  std::cout<<std::defaultfloat<<"\n";
 }
}
int main(){std::mt19937_64 rng(2944);replay<4>(rng);replay<8>(rng);}
