// Test of Theorem M / Conjecture F: tree density d(B(z)) vs smallest ancestor m(z)=min B(z).
// Exact counts c(z)=#{n<N : z in orbit(n)} for all z<Z, by the stopping-chain trick:
//  s(n)=first orbit value <n; orbit(n) = excursion(n) [values >= n before s(n)] disjoint-union orbit(s(n)).
//  W[n]=#{n'<N : n lies on the chain n',s(n'),s(s(n')),...}; process n descending, W[s(n)]+=W[n];
//  c(z) = sum_{n : z in excursion(n)} W[n]  (only n<=z<Z can have z in excursion).
// Also m(z)=min{n: z in excursion(n)} = min B(z), and m3(z)=min{n in B(z): 3 !| n}, and
// the entrance point eps_b(z) at barrier b=m(z) (first orbit value of z below b; in [b/2,b)).
// usage: ./anc K LZ  (N=2^K, Z=2^LZ). Writes binary arrays c,m to files for post-processing.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static inline uint64_t T(uint64_t x){return (x&1)?(3*x+1)>>1:x>>1;}
int main(int argc,char**argv){
  int K=atoi(argv[1]),LZ=atoi(argv[2]); uint64_t N=1ULL<<K,Z=1ULL<<LZ;
  uint32_t *W=malloc(N*4); for(uint64_t i=0;i<N;i++)W[i]=1;
  uint32_t *c=calloc(Z,4),*m=calloc(Z,4),*m3=calloc(Z,4);
  for(uint64_t n=N-1;n>=2;n--){
    uint64_t x=n;
    if(n<Z){ do{ if(x<Z) c[x]+=W[n]; x=T(x); if(x>>62){fprintf(stderr,"ovf\n");return 1;} }while(x>=n); }
    else { do{ x=T(x);}while(x>=n); }
    W[x]+=W[n];
  }
  c[1]+=W[1];
  for(uint64_t n=2;n<Z;n++){ uint64_t x=n; do{ if(x<Z){ if(!m[x]) m[x]=n; if(!m3[x] && n%3) m3[x]=n; } x=T(x);}while(x>=n); }
  m[1]=1; m3[1]=1;
  char fn[64]; sprintf(fn,"/tmp/cr/anc_c_%d_%d.bin",K,LZ); FILE*f=fopen(fn,"wb"); fwrite(c,4,Z,f); fclose(f);
  sprintf(fn,"/tmp/cr/anc_m_%d_%d.bin",K,LZ); f=fopen(fn,"wb"); fwrite(m,4,Z,f); fclose(f);
  sprintf(fn,"/tmp/cr/anc_m3_%d_%d.bin",K,LZ); f=fopen(fn,"wb"); fwrite(m3,4,Z,f); fclose(f);
  printf("done K=%d LZ=%d c[1]=%u (should be N-1=%llu) c[7]=%u d(7)=%.5f\n",K,LZ,c[1],(unsigned long long)(N-1),c[7],(double)c[7]/N);
}
