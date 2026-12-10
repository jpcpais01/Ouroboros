// Primitive cycles of the accelerated 3x+k map T(n)=n/2 (n even), (3n+k)/2 (n odd),
// k odd, 3 !| k, 1<=k<=KMAX, cycle minimum n0 <= NMAX with gcd(n0,k)=1 (primitive: x=n/k has denominator k).
// For each cycle: k, K (accelerated length), m (odd steps), n0 (min), nmax (max).
// Cycle detection: from odd n0, iterate; stop if value < n0 (not a minimum) or == n0 (cycle) or step cap.
#include <stdio.h>
#include <stdlib.h>
typedef unsigned __int128 u128;
static long gcdl(long a,long b){while(b){long t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  long KMAX=atol(argv[1]), NMAX=atol(argv[2]); long CAP=atol(argv[3]);
  for(long k=-KMAX;k<=KMAX;k+=2){ if(k%3==0) continue;
    for(long n0=1;n0<=NMAX;n0+=2){ if(gcdl(n0,labs(k))!=1) continue;
      // n0 odd minimum of the cycle (min of a cycle is odd)
      __int128 n=n0; long K=0,m=0; __int128 mx=n0; int ok=0;
      while(K<CAP){
        if(n&1){ n=(3*n+k)/2; m++; } else n/=2;
        K++; if(n>mx) mx=n;
        if(n==n0){ok=1;break;}
        if(n<n0) break;
        if(mx>((__int128)1<<100)) break;
      }
      if(ok) printf("%ld %ld %ld %ld %.6g\n",k,K,m,n0,(double)mx);
    }
  }
}
