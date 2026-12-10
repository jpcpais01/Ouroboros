// Fat-point profile max_{z in [Y,2Y)} Y*d(B(z)) for the twins 3x+1 (s=+1) and 3x-1 (s=-1).
// Exact counts c(z)=#{n<N: z in orbit(n)} via the Craftsman's stopping-chain trick, with cycle minima
// (where the orbit returns to n without going below) treated as roots.  usage: ./fat s K LZ
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int S;
static inline uint64_t T(uint64_t x){return (x&1)?(3*x+S)>>1:x>>1;}
int main(int argc,char**argv){
  S=atoi(argv[1]); int K=atoi(argv[2]),LZ=atoi(argv[3]); uint64_t N=1ULL<<K,Z=1ULL<<LZ;
  uint32_t *W=malloc(N*4); for(uint64_t i=0;i<N;i++)W[i]=1;
  uint32_t *c=calloc(Z,4);
  for(uint64_t n=N-1;n>=1;n--){
    uint64_t x=n; int root=0, st=0;
    do{ if(n<Z && x<Z) c[x]+=W[n]; x=T(x); st++; if(x==n){root=1;break;} }while(x>=n);
    if(!root) W[x]+=W[n];
  }
  for(int j=4;j<LZ;j++){ uint64_t Y=1ULL<<j; double mx=0; uint64_t am=0;
    for(uint64_t z=Y;z<2*Y;z++){ double v=(double)Y*c[z]/N; if(v>mx){mx=v;am=z;} }
    printf("s=%+d K=%d  Y=2^%d  max Y*d=%9.2f  /sqrt(Y)=%.3f  argmax z=%llu\n",S,K,j,mx,mx/sqrt((double)Y),(unsigned long long)am); }
}
