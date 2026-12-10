// visits per octave [2^b,2^(b+1)) of accelerated Collatz orbits, starts m uniform in [2^(B-1),2^B) (B<=62), N orbits
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static uint64_t s[2]={0x9E3779B97F4A7C15ull,0xBF58476D1CE4E5B9ull};
static uint64_t rnd(void){uint64_t s1=s[0];const uint64_t s0=s[1];s[0]=s0;s1^=s1<<23;s[1]=s1^s0^(s1>>17)^(s0>>26);return s[1]+s0;}
int main(int argc,char**argv){
  int B=atoi(argv[1]); long N=atol(argv[2]); s[0]^=atol(argv[3]);
  double cnt[130]={0}, cnt2[130]={0}; 
  for(long i=0;i<N;i++){
    unsigned __int128 n = (rnd()>>(64-B+1)) | (1ull<<(B-1));
    int c[130]={0};
    while(n>1){ int b=127-__builtin_clzll((uint64_t)(n>>64))-0; 
      uint64_t hi=(uint64_t)(n>>64); b = hi? 127-__builtin_clzll(hi) : 63-__builtin_clzll((uint64_t)n);
      c[b]++; n = (n&1)? (3*n+1)>>1 : n>>1; }
    for(int b=0;b<130;b++){cnt[b]+=c[b];cnt2[b]+=(double)c[b]*c[b];}
  }
  for(int b=1;b<B-3;b++){ double m=cnt[b]/N, sd=__builtin_sqrt(cnt2[b]/N-m*m)/__builtin_sqrt((double)N);
    printf("%d %.5f %.5f\n",b,m,sd);}
}
