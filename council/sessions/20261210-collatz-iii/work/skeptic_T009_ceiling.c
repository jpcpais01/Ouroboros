// Skeptic T009: Heretic T003 ceiling lemma: for a<2^k, T^k a < 2*3^{m(a)}? report max T^k a/3^m and how many a have T^k a >= 3^m.
#include <stdio.h>
#include <math.h>
typedef unsigned long long u64;
int main(){ for(int k=4;k<=24;k+=4){ u64 M=1ULL<<k; double mx=0; u64 over1=0,over1hi=0;
  for(u64 a=0;a<M;a++){ u64 v=a; int m=0; for(int i=0;i<k;i++){ if(v&1){v=(3*v+1)/2;m++;} else v/=2; }
    double r=v/pow(3,m); if(r>mx)mx=r; if(r>=1){over1++; if(a>=M/2) over1hi++;} }
  printf("k=%2d max T^k a/3^m = %.4f ; #a with ratio>=1: %llu (of which a>=2^(k-1): %llu)\n",k,mx,over1,over1hi);} return 0;}
