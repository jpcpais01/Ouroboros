// INTUITIONIST T017: forward kappa = 1 (Doob) and the h-transform climb.
// Random N in [2^40,2^41). M(N) = max_k T^k N / N (accelerated T, orbit run to 1).
// Predictions: P(M >= t) ~ c/t (linear ledger: 2/(3t) < P <= 1/t, exact under Haar);
// conditioned on a big climb, the climb segment has odd-step fraction -> 3/4 and
// gains 0.75*log2(3/2) - 0.25 = 0.18872 bits per step (Doob h-transform with h(l)=l).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
static uint64_t s[2]={0x9E3779B97F4A7C15ULL,0xD1B54A32D192ED03ULL};
static uint64_t rnd(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=((a<<55)|(a>>9))^b^(b<<14);s[1]=(b<<36)|(b>>28);return r;}
int main(int argc,char**argv){
  long NS = argc>1? atol(argv[1]) : 10000000;
  int J=24; long cnt[25]={0};
  // climb stats for M >= 2^T0
  int T0=16; double sumodd=0,sumsteps=0,sumbits=0; long ncl=0;
  for(long i=0;i<NS;i++){
    uint64_t N=(1ULL<<40)|(rnd()>>24);
    u128 x=N, mx=N; long k=0,kmax=0,odd=0,oddmax=0;
    while(x!=1){ if(x&1){x=(3*x+1)/2;odd++;} else x>>=1; k++; if(x>mx){mx=x;kmax=k;oddmax=odd;} }
    double M=(double)mx/(double)N; double lg=log2(M);
    for(int j=0;j<=J;j++) if(lg>=j) cnt[j]++;
    if(lg>=T0){ncl++; sumodd+=(double)oddmax/kmax; sumsteps+=kmax; sumbits+=lg;}
  }
  printf("samples=%ld, N in [2^40,2^41)\n",NS);
  for(int j=1;j<=J;j++) printf("t=2^%-2d P(M>=t)=%.4e  t*P=%.4f\n",j,(double)cnt[j]/NS,(double)cnt[j]/NS*pow(2,j));
  printf("climbs with M>=2^%d: %ld; mean odd fraction up to the peak = %.4f (pred 0.75); bits/step = %.4f (pred 0.1887)\n",
     T0,ncl,sumodd/ncl,sumbits/sumsteps);
  return 0;
}
