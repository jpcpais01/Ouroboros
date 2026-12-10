// Twin control (T019) for FE and F' on T_S(x) = x/2 (even), (3x+S)/2 (odd), S in {+1,-1,+5}.
// For S=5 only 5 !| n is used (multiples of 5 form a totally invariant set; their weight is set to 0).
// One descending stopping-chain pass over n<N=2^K:
//   s(n) = first orbit value < n, or the first CYCLE element met (cycle elements are roots, found at start).
//   W[n] = #{n'<N eligible : n on the chain of n'};  W[s(n)] += W[n].
//   c(z) = #{n<N: z in orbit(n)} for z<Z : sum of W[n] over n with z in excursion(n); cycle elements get the class total.
//   E(x) = sum_{n>=2Y, s(n)=x} W[n], x in [Y,2Y)  (dyadic entrance counts, all Y at once).
//   m(z) = min B(z) (second pass over n<Z).
// usage: ./twin S K LZ   writes /tmp/cr/tw{S}_{c,E,m}_{K}_{LZ}.bin
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int S;
static inline uint64_t T(uint64_t x){return (x&1)?(3*x+S)>>1:x>>1;}
#define CB (1u<<20)
static unsigned char cyc[CB]; static uint32_t cycid[CB]; static uint64_t cmin[64]; int ncyc=0;
static int elig(uint64_t n){ return n>0 && (S!=5 || n%5); }
int main(int argc,char**argv){
  S=atoi(argv[1]); int K=atoi(argv[2]),LZ=atoi(argv[3]); uint64_t N=1ULL<<K,Z=1ULL<<LZ;
  // find cycles: from every eligible n<2^16 iterate 5000 steps, then walk the cycle
  for(uint64_t n=1;n<(1u<<16);n++){ if(!elig(n))continue; uint64_t x=n; for(int i=0;i<5000;i++)x=T(x);
    if(x>=CB){fprintf(stderr,"no cycle reached from %llu\n",(unsigned long long)n);return 1;}
    if(cyc[x])continue; uint64_t y=x,mn=x; do{ cyc[y]=1; cycid[y]=ncyc; if(y<mn)mn=y; y=T(y);}while(y!=x); cmin[ncyc++]=mn; }
  fprintf(stderr,"S=%d cycles:",S); for(int i=0;i<ncyc;i++)fprintf(stderr," %llu",(unsigned long long)cmin[i]); fprintf(stderr,"\n");
  uint32_t *W=malloc(N*4); for(uint64_t i=0;i<N;i++)W[i]=elig(i)?1:0;
  uint32_t *c=calloc(Z,4),*E=calloc(Z,4),*m=calloc(Z,4);
  for(uint64_t n=N-1;n>=1;n--){
    if(!W[n]) continue;
    if(n<CB && cyc[n]) continue;               // roots
    uint64_t x=n;
    for(;;){ if(n<Z && x<Z) c[x]+=W[n]; x=T(x); if(x>>62){fprintf(stderr,"ovf\n");return 1;}
             if(x<n) break; if(x<CB && cyc[x]) break; }
    W[x]+=W[n];
    if(x<n && x<Z){ uint64_t hb=1ULL<<(63-__builtin_clzll(x)); if(n>=2*hb) E[x]+=W[n]; }
  }
  // cycle elements: class total
  uint64_t tot[64]={0}; for(uint64_t x=1;x<CB;x++) if(cyc[x]) tot[cycid[x]]+=W[x];
  for(uint64_t x=1;x<CB&&x<Z;x++) if(cyc[x]) c[x]=(uint32_t)tot[cycid[x]];
  uint64_t all=0; for(int i=0;i<ncyc;i++){ all+=tot[i]; fprintf(stderr,"class min %llu share %.5f\n",(unsigned long long)cmin[i],(double)tot[i]/(double)(S==5?N*0.8:N)); }
  fprintf(stderr,"total %llu (eligible %llu)\n",(unsigned long long)all,(unsigned long long)(S==5?(N-1)-(N-1)/5:N-1));
  // m(z)=min B(z): smallest eligible n whose excursion contains z (excursion includes n itself)
  for(uint64_t n=1;n<Z;n++){ if(!elig(n))continue; if(n<CB&&cyc[n]){ if(!m[n]) m[n]=(uint32_t)cmin[cycid[n]]; continue;}
    uint64_t x=n; for(;;){ if(x<Z && !m[x]) m[x]=n; x=T(x); if(x<n) break; if(x<CB&&cyc[x]) break; } }
  for(uint64_t x=1;x<CB&&x<Z;x++) if(cyc[x]) m[x]=(uint32_t)cmin[cycid[x]];
  char fn[96]; const char*nm[3]={"c","E","m"}; uint32_t*ar[3]={c,E,m};
  for(int i=0;i<3;i++){ sprintf(fn,"/tmp/cr/tw%d_%s_%d_%d.bin",S,nm[i],K,LZ); FILE*f=fopen(fn,"wb"); fwrite(ar[i],4,Z,f); fclose(f);}
  printf("done S=%d K=%d LZ=%d\n",S,K,LZ);
}
