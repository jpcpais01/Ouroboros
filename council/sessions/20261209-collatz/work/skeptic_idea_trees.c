/* SKEPTIC opening round: density of predecessor trees Tree(a) = {n : a in orbit(n)} for the map n/2, 3n+1.
   d_N(a) = #{n<=N : a in orbit(n)}/N.  Memo: n's orbit until first value < n, then OR with hits[m].
   Usage: ./trees N  (prints d_N(a) and a*d_N(a) at checkpoints 10^6,10^7,..,N) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static const uint64_t A[] = {1,8,16,5,32,10,20,40,80,160,3,13,26,52,17,34,11,7,9,
  27,82,41,124,62,31,94,47,142,71,214,107,322,161,484,242,121,364,182,91,9232,
  19,23,25,29,37,43,53,61,67,73,79,85,97,103,109,1000,1001,1003,10007,10009,100003,100004,1000003,1000006};
#define NA (sizeof(A)/sizeof(A[0]))
int main(int argc,char**argv){
  uint64_t N=strtoull(argv[1],0,10);
  uint64_t *h=calloc(N+1,8); uint64_t cnt[64]={0};
  uint64_t next=1000000;
  for(uint64_t n=1;n<=N;n++){
    uint64_t mask=0,m=n; int first=1;
    if(n==1){ for(int j=0;j<NA;j++) if(A[j]==1||A[j]==2||A[j]==4) mask|=1ULL<<j; }
    else {
      while(m>=n){ for(int j=0;j<NA;j++) if(A[j]==m) mask|=1ULL<<j;
        m = (m&1)? 3*m+1 : m/2; }
      mask|=h[m];
    }
    h[n]=mask; for(int j=0;j<NA;j++) if(mask>>j&1) cnt[j]++;
    if(n==next||n==N){ printf("N=%llu\n",(unsigned long long)n);
      for(int j=0;j<NA;j++) printf("  a=%8llu  d=%.6e  a*d=%.4f\n",(unsigned long long)A[j],(double)cnt[j]/n,(double)cnt[j]/n*A[j]);
      next*=10; fflush(stdout);}
  }
  return 0;
}
