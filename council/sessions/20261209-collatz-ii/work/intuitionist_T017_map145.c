// INTUITIONIST T017: test of the one-equation picture on a map with kappa != 1.
// g(x) = x/3 (x=0 mod 3), (4x+2)/3 (x=1), (5x+2)/3 (x=2). E[M^k]=1 at kappa=0.42699.
// Prediction: P(max orbit / N >= t) ~ c t^{-0.427}  (forward tail; Doob/Cramer),
// and hence heights h* = 1 + 1/kappa = 3.342 (believed, extreme values).
#include <stdio.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128;
static uint64_t s[2]={0x123456789ABCDEFULL,0xFEDCBA9876543210ULL};
static uint64_t rnd(void){uint64_t a=s[0],b=s[1],r=a+b;b^=a;s[0]=((a<<55)|(a>>9))^b^(b<<14);s[1]=(b<<36)|(b>>28);return r;}
int main(){
  long NS=4000000; int J=60; long cnt[61]={0}; long capped=0;
  u128 CAP=((u128)1)<<120;
  for(long i=0;i<NS;i++){
    uint64_t N=(1ULL<<32)+(rnd()>>32);
    u128 x=N,mx=N; long st=0;
    while(x*1000>=N && st<2000000){ int r=(int)(x%3);
      if(r==0)x/=3; else if(r==1)x=(4*x+2)/3; else x=(5*x+2)/3;
      if(x>mx)mx=x; if(x>CAP){capped++;break;} st++; }
    double lg=log2((double)mx)-log2((double)N);
    for(int j=0;j<=J;j++) if(lg>=j) cnt[j]++;
  }
  printf("samples=%ld N in [2^32,2^33), capped(>2^120)=%ld\n",NS,capped);
  for(int j=2;j<=J;j+=4) printf("t=2^%-2d P=%.4e  t^0.427*P=%.4f   t^0.5*P=%.4f\n",j,(double)cnt[j]/NS,
       (double)cnt[j]/NS*pow(2,0.42699*j),(double)cnt[j]/NS*pow(2,0.5*j));
}
