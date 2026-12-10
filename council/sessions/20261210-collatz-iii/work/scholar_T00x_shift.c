// SCHOLAR: shift-stability test. For y, X: ratio #{N<X: N,N+1 in B(y)} / #{N<X: N in B(y)}
// and #{N<X : 1_B(N) != 1_B(N+1)}/#B. Prediction (Thm S1 mod Leen/Petojevic-Tamura): ratio -> 1 slowly as X grows.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  uint64_t y=atoll(argv[1]); int L=atoi(argv[2]); uint64_t X=1ULL<<L;
  unsigned char *h=malloc(X+2); // 1 = reaches y
  h[0]=0; h[1]=(y==1); h[2]=(y<=2 && y>=1);
  for(uint64_t N=1;N<=X+1;N++){
    uint64_t m=N; int r=-1;
    while(1){
      if(m==y){r=1;break;}
      if(m<N){r=h[m];break;}
      if(m==1){r=0;break;}
      m=(m&1)?(3*m+1)/2:m/2;
    }
    h[N]=r;
  }
  // also handle N where m reaches 2 then 1 before y; with y>2 fine
  for(int l=12;l<=L;l+=2){
    uint64_t Xl=1ULL<<l, inB=0, both=0, bd=0;
    for(uint64_t N=1;N<Xl;N++){ inB+=h[N]; both+=h[N]&h[N+1]; bd+=(h[N]!=h[N+1]); }
    printf("y=%llu X=2^%d d=%.5f pair/B=%.4f boundary/B=%.4f\n",(unsigned long long)y,l,(double)inB/Xl,(double)both/inB,(double)bd/inB);
  }
  return 0;
}
