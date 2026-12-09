/* SKEPTIC: "drainage areas" of the Collatz graph. For all a<=M: c(a)=#{n<=N : a in orbit(n)} (map n/2, 3n+1).
   Prints tail distribution of d(a)=c(a)/N over a in (M/2,M], a % 3 != 0, plus mean. Usage ./drainage N M */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc,char**argv){ uint64_t N=strtoull(argv[1],0,10), M=strtoull(argv[2],0,10);
  uint32_t *c=calloc(M+1,4);
  for(uint64_t n=1;n<=N;n++){ uint64_t m=n; while(m!=1){ if(m<=M) c[m]++; m=(m&1)?3*m+1:m/2; } c[1]++; }
  double s=0; long k=0, zero=0; double th[]={1e-6,1e-5,1e-4,1e-3,1e-2,1e-1};
  long cnt[6]={0};
  for(uint64_t a=M/2+1;a<=M;a++){ if(a%3==0) continue; double d=(double)c[a]/N; s+=d; k++; if(c[a]==0) zero++;
    for(int i=0;i<6;i++) if(d>=th[i]) cnt[i]++; }
  printf("N=%llu M=%llu: a in (M/2,M], 3!|a: count=%ld mean d=%.3e  mean d * a ~ %.3f  min-count-zero=%ld\n",
    (unsigned long long)N,(unsigned long long)M,k,s/k,s/k*0.75*M,zero);
  for(int i=0;i<6;i++) printf("  P(d >= %.0e) = %.5f\n",th[i],(double)cnt[i]/k);
  /* min over a of c(a) (with a%3!=0, a<=M) */
  uint64_t mina=0; uint32_t minc=~0u; for(uint64_t a=M/10+1;a<=M;a++) if(a%3 && c[a]<minc){minc=c[a];mina=a;}
  printf("  smallest tree count among a in (M/10,M], 3!|a: a=%llu count=%u (d=%.2e, a*d=%.3f)\n",(unsigned long long)mina,minc,(double)minc/N,(double)minc/N*mina);
  return 0; }
