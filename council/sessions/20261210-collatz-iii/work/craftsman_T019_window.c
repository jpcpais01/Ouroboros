// Finite-window fat points and gates (T019).  Map T_S, S in {+1,-1,+5} (S=5: 5!|n only).
// For X=2^L and every u in the window W_X=[X, 3X/2+1):
//   A_X(u) = #{n<X eligible : u in orbit(n)}           (exact; no truncation: all orbits of n<X end in cycles)
//   stay(u)= min{k>=1 : T^k(u) < X}  (cap 255)          ("K-gate": stay(u) > K)
// A_X via the stopping chain restricted to n<X: W[n]=#{n'<X: n on chain of n'}, A(u)=sum_{n: u in excursion(n)} W[n].
// usage: ./window S L   -> prints stats; writes /tmp/cr/win{S}_{L}_{A,stay}.bin
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int S;
static inline uint64_t T(uint64_t x){return (x&1)?(3*x+S)>>1:x>>1;}
#define CB (1u<<20)
static unsigned char cyc[CB];
static int elig(uint64_t n){ return n>0 && (S!=5 || n%5); }
int main(int argc,char**argv){
  S=atoi(argv[1]); int L=atoi(argv[2]); uint64_t X=1ULL<<L, U0=X, U1=X+X/2+1, NW=U1-U0;
  for(uint64_t n=1;n<(1u<<16);n++){ if(!elig(n))continue; uint64_t x=n; for(int i=0;i<5000;i++)x=T(x);
    if(cyc[x])continue; uint64_t y=x; do{ cyc[y]=1; y=T(y);}while(y!=x); }
  uint32_t *W=malloc(X*4); for(uint64_t i=0;i<X;i++)W[i]=elig(i)?1:0;
  uint32_t *A=calloc(NW,4); unsigned char *st=calloc(NW,1);
  for(uint64_t n=X-1;n>=1;n--){
    if(!W[n]) continue; if(n<CB && cyc[n]) continue;
    uint64_t x=n;
    for(;;){ if(x>=U0 && x<U1) A[x-U0]+=W[n]; x=T(x); if(x<n) break; if(x<CB&&cyc[x]) break; }
    W[x]+=W[n];
  }
  for(uint64_t i=0;i<NW;i++){ uint64_t x=U0+i; int k=0; do{ x=T(x); k++; }while(x>=X && k<255); st[i]=k; }
  char fn[96]; sprintf(fn,"/tmp/cr/win%d_%d_A.bin",S,L); FILE*f=fopen(fn,"wb"); fwrite(A,4,NW,f); fclose(f);
  sprintf(fn,"/tmp/cr/win%d_%d_stay.bin",S,L); f=fopen(fn,"wb"); fwrite(st,1,NW,f); fclose(f);
  printf("done S=%d L=%d\n",S,L);
}
