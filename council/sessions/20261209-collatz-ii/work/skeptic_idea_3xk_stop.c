// Stopping times of 3x+k (accelerated), k odd, 3!|k, |k|<=KMAX, odd n<=NMAX, gcd(n,k)=1.
// sigma(n)=first j>=1 with T^j n < n; if orbit returns to n first => n is a cycle minimum (skip);
// cap CAP steps (report as capped).
// Output per k and per dyadic height class h=floor(log2(n/|k|)) (x=n/k): max sigma/log2(n) and argmax.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static long gcdl(long a,long b){while(b){long t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  long KMAX=atol(argv[1]), NMAX=atol(argv[2]), CAP=atol(argv[3]);
  // aggregate over all k: for each height class h in [-12, 40): max sigma/log2(n+|k|)
  double best[64]; long bk[64], bn[64], bs[64]; long capped=0;
  for(int i=0;i<64;i++){best[i]=0;bk[i]=bn[i]=bs[i]=0;}
  for(long k=-KMAX;k<=KMAX;k+=2){ if(k%3==0) continue; long ak=labs(k);
    for(long n0=3;n0<=NMAX;n0+=2){ if(gcdl(n0,ak)!=1) continue;
      __int128 n=n0; long j=0; int cyc=0;
      while(j<CAP){ if(n&1) n=(3*n+k)/2; else n/=2; j++; if(n<n0) break; if(n==n0){cyc=1;break;} }
      if(cyc) continue; if(j>=CAP){capped++; continue;}
      int h=(int)floor(log2((double)n0/ak))+12; if(h<0)h=0; if(h>63)h=63;
      double r=j/log2((double)n0+ak);
      if(r>best[h]){best[h]=r;bk[h]=k;bn[h]=n0;bs[h]=j;}
    }
  }
  printf("capped %ld\n",capped);
  for(int h=0;h<64;h++) if(best[h]>0) printf("log2(x) in [%d,%d): max sigma/log2(n+|k|)=%.2f at k=%ld n=%ld sigma=%ld\n",h-12,h-11,best[h],bk[h],bn[h],bs[h]);
}
