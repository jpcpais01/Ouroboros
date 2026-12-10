/* SCHOLAR T032: test of the Heretic's conjecture d*(B(y)) = 1 (upper Banach density).
   B_k = {n : first power of 2 on the accelerated orbit is 2^j with j>=k}  (same as heretic_T030_runs.c).
   For each k and window length H: max over windows [s,s+H) in [1,X] of #(B_k cap window)/H,
   and the start s of the best window.  Usage: ./w X */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  long X=atol(argv[1]);
  uint8_t *e=malloc(X+2);
  e[1]=0;
  for(long n=2;n<=X;n++){
    unsigned __int128 m=n;
    for(;;){
      if((m&(m-1))==0){int j=0; while(m>1){m>>=1;j++;} e[n]=j; break;}
      if(m<(unsigned __int128)n){e[n]=e[(long)m];break;}
      m=(m&1)?(3*m+1)/2:m/2;
    }
  }
  int Hs[8]={8,32,128,512,2048,8192,32768,131072};
  printf("X=%ld\n",X);
  for(int k=4;k<=16;k+=4){
    long cnt=0; for(long n=1;n<=X;n++) cnt+=(e[n]>=k);
    printf("k=%d d(B)=%.3e\n",k,(double)cnt/X);
    for(int t=0;t<8;t++){
      long H=Hs[t]; if(H>X/10) break;
      long c=0,best=0,bs=1;
      for(long n=1;n<=H;n++) c+=(e[n]>=k);
      best=c;
      for(long s=2;s+H-1<=X;s++){ c+= (e[s+H-1]>=k) - (e[s-1]>=k); if(c>best){best=c;bs=s;} }
      printf("   H=%6ld  max frac=%.4f  at s=%ld\n",H,(double)best/H,bs);
    }
    fflush(stdout);
  }
  return 0;
}
