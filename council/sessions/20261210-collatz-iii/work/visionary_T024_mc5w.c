// Monte Carlo for Phi_j(+-2^r) = E e(+-2^r X/3^j), X = sum 3^{k-1} 2^{-A_k} mod 3^j
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
static uint64_t s[2]={0x9E3779B97F4A7C15ULL,0xD1B54A32D192ED03ULL};
static inline uint64_t rnd(void){uint64_t s1=s[0];const uint64_t s0=s[1];s[0]=s0;s1^=s1<<23;s[1]=s1^s0^(s1>>17)^(s0>>26);return s[1]+s0;}
static inline uint64_t mulmod(uint64_t a,uint64_t b,uint64_t m){return (uint64_t)((u128)a*b%m);}
int main(int argc,char**argv){
  int j=atoi(argv[1]); long M=atol(argv[2]); s[0]^=j*7919;
  uint64_t q=1; for(int i=0;i<j;i++) q*=5;
  uint64_t inv2=(q+1)/2, ip[80]; ip[0]=1; for(int a=1;a<80;a++) ip[a]=mulmod(ip[a-1],inv2,q);
  int R=40; int r0=(int)floor(j*log2(5.0)) - atoi(argv[3]); // r in [r0, r0+R)
  uint64_t p2[64]; if(r0<0)r0=0; for(int i=0;i<R;i++){ uint64_t v=1; for(int k=0;k<r0+i;k++) v=mulmod(v,2,q); p2[i]=v; }
  double re[64]={0},im[64]={0}; int g[80];
  for(long n=0;n<M;n++){
    for(int k=0;k<j;k++){ uint64_t x=rnd(); int a=1; while(!(x&1)){a++; x>>=1; if(a>60) break;} if(a>70)a=70; g[k]=a; }
    uint64_t x=0; for(int k=j-1;k>=0;k--){ x=mulmod(ip[g[k]], (1+5*(u128)x)%q ,q); }
    for(int i=0;i<R;i++){ uint64_t y=mulmod(p2[i],x,q); double th=2*M_PI*((double)y/(double)q); re[i]+=cos(th); im[i]+=sin(th);} }
  double best=0; int bi=0;
  for(int i=0;i<R;i++){ double a=sqrt(re[i]*re[i]+im[i]*im[i])/M; printf("j=%d r=%d t=%.4f |Phi|=%.5f\n",j,r0+i,pow(2,r0+i)/(double)q,a); if(a>best){best=a;bi=i;} }
  printf("BEST j=%d r=%d |Phi|=%.5f  (MC noise ~%.1e)\n",j,r0+bi,best,1/sqrt((double)M));
}
