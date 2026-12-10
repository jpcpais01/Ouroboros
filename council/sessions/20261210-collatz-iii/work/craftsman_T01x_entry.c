// Exact entrance counts E_{Y,N}(x) = #{n in [2Y,N): first orbit value below 2Y is x}, for ALL dyadic Y<2^LE at once.
// Stopping-chain trick: s(n)=first value <n. If n>=2Y and s(n)<2Y then entry_Y(n)=s(n); else entry_Y(n)=entry_Y(s(n)).
// W[n]=#{n'<N: n on chain of n'} (descending pass). For x in [Y,2Y): E(x)=sum_{n>=2Y, s(n)=x} W[n].
// usage: ./entry K LE   (N=2^K). Writes E (uint32, size 2^LE) to /tmp/cr/entry_K_LE.bin
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static inline uint64_t T(uint64_t x){return (x&1)?(3*x+1)>>1:x>>1;}
int main(int argc,char**argv){
  int K=atoi(argv[1]),LE=atoi(argv[2]); uint64_t N=1ULL<<K,Z=1ULL<<LE;
  uint32_t *W=malloc(N*4); for(uint64_t i=0;i<N;i++)W[i]=1;
  uint32_t *E=calloc(Z,4);
  for(uint64_t n=N-1;n>=2;n--){
    uint64_t x=n; do{ x=T(x); if(x>>62){fprintf(stderr,"ovf\n");return 1;} }while(x>=n);
    W[x]+=W[n];
    if(x<Z && x>0){ uint64_t hb=1ULL<<(63-__builtin_clzll(x)); if(n>=2*hb) E[x]+=W[n]; }
  }
  char fn[64]; sprintf(fn,"/tmp/cr/entry_%d_%d.bin",K,LE); FILE*f=fopen(fn,"wb"); fwrite(E,4,Z,f); fclose(f);
  printf("done\n");
}
