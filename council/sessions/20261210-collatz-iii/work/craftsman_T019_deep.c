// Split the window flux A_X(u) by the AGE of the visit: shallow (visit at step i <= L) vs deep (i > L), X=2^L.
// Deep visits = "late re-ascent" (after the 2-adic horizon of n<X).  Also the past-future ratio r_K for each part.
// usage: ./deep S L      (brute force: follow every orbit of n<X to its cycle)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int S;
static inline uint64_t T(uint64_t x){return (x&1)?(3*x+S)>>1:x>>1;}
#define CB (1u<<20)
static unsigned char cyc[CB];
static int elig(uint64_t n){ return n>0 && (S!=5 || n%5); }
int main(int argc,char**argv){
  S=atoi(argv[1]); int L=atoi(argv[2]); uint64_t X=1ULL<<L, U1=X+X/2+1, NW=U1-X;
  for(uint64_t n=1;n<(1u<<16);n++){ if(!elig(n))continue; uint64_t x=n; for(int i=0;i<5000;i++)x=T(x);
    if(cyc[x])continue; uint64_t y=x; do{ cyc[y]=1; y=T(y);}while(y!=x); }
  uint32_t *As=calloc(NW,4),*Ad=calloc(NW,4); unsigned char*st=calloc(NW,1);
  double Xe=0; uint64_t ndeep=0;
  for(uint64_t n=1;n<X;n++){ if(!elig(n))continue; Xe++;
    uint64_t x=n; int i=0, hadDeep=0;
    while(!(x<CB&&cyc[x]&&x<X)){ if(x>=X&&x<U1){ if(i<=L)As[x-X]++; else {Ad[x-X]++; hadDeep=1;} } x=T(x); i++; }
    ndeep+=hadDeep; }
  for(uint64_t k=0;k<NW;k++){ uint64_t x=X+k; int j=0; do{x=T(x);j++;}while(x>=X&&j<255); st[k]=j; }
  double ts=0,td=0,n=0; for(uint64_t k=0;k<NW;k++){ if(!elig(X+k))continue; ts+=As[k]; td+=Ad[k]; n++; }
  printf("S=%+d L=%d  shallow flux=%.4f  deep flux=%.3e  frac n<X with a deep visit=%.3e\n",S,L,ts/Xe,td/Xe,ndeep/Xe);
  int Ks[]={8,16,24,32};
  for(int a=0;a<4;a++){ int K=Ks[a]; double g=0,ps=0,pd=0; for(uint64_t k=0;k<NW;k++){ if(!elig(X+k))continue; if(st[k]>K){g++;ps+=As[k];pd+=Ad[k];} }
    g/=n; printf("   K=%2d g=%.3e  r_shallow=%.3f  r_deep=%.3f\n",K,g,(ps/Xe)/(g*ts/Xe),td>0?(pd/Xe)/(g*td/Xe):0.0); }
}
