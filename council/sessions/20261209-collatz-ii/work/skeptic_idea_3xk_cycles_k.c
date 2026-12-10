// same as skeptic_idea_3xk_cycles.c but for a single k (argv[1]); n0<=NMAX odd, gcd(n0,|k|)=1
#include <stdio.h>
#include <stdlib.h>
static long gcdl(long a,long b){while(b){long t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  long k=atol(argv[1]), NMAX=atol(argv[2]), CAP=atol(argv[3]);
  for(long n0=1;n0<=NMAX;n0+=2){ if(gcdl(n0,labs(k))!=1) continue;
    __int128 n=n0; long K=0,m=0; __int128 mx=n0; int ok=0;
    while(K<CAP){ if(n&1){n=(3*n+k)/2;m++;} else n/=2; K++; if(n>mx)mx=n;
      if(n==n0){ok=1;break;} if(n<n0)break; }
    if(ok) printf("%ld %ld %ld %ld %.6g\n",k,K,m,n0,(double)mx);
  }
}
