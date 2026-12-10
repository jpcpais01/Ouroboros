/* HERETIC T030: basins of the doubling ray B(2^k) = {n : orbit (accelerated T) visits 2^j, j>=k}.
   For each k: density, adjacent-pair correlation d(B cap (B-1))/d(B), longest run of consecutive
   integers inside B, and the run length expected for an independent random set of the same density.
   e(n) = exponent of the first (= largest) power of 2 on the orbit of n.  Usage: ./runs X */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc,char**argv){
  long X=atol(argv[1]);
  uint8_t *e=malloc(X+1);
  e[1]=0;
  for(long n=2;n<=X;n++){
    unsigned __int128 m=n;
    for(;;){
      if((m&(m-1))==0){int j=0; while(m>1){m>>=1;j++;} e[n]=j; break;}
      if(m<(unsigned __int128)n){e[n]=e[(long)m];break;}
      m = (m&1)? (3*m+1)/2 : m/2;
    }
  }
  printf("X=%ld\n k   d(B)        pair/d   [4 mod 8 bound 1/8]  longest_run  random_pred(log X/log(1/d))\n",X);
  for(int k=4;k<=20;k+=4){
    long cnt=0,pair=0,run=0,best=0;
    for(long n=1;n<=X;n++){
      int in=e[n]>=k;
      if(in){cnt++;run++; if(run>best)best=run; if(n<X && e[n+1]>=k) pair++;}
      else run=0;
    }
    if(cnt==0) break;
    double d=(double)cnt/X;
    printf("%2d  %.4e  %.4f   %ld   %.1f   shifts q=1..8,16,27:",k,d,(double)pair/cnt,best,log((double)X)/log(1/d));
    int qs[10]={1,2,3,4,5,6,7,8,16,27};
    for(int t=0;t<10;t++){int q=qs[t]; long c2=0; for(long n=1;n+q<=X;n++) if(e[n]>=k && e[n+q]>=k) c2++; printf(" %.3f",(double)c2/cnt);}
    printf("\n");
  }
  return 0;
}
