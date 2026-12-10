// Forward search for cycle minima of n -> n/2 (n even), (3n + s*b)/2 (n odd), s=+-1, over odd n<=N, 3∤n.
// Input lines (stdin): b s N [anything]. Output: every cycle found: b s nmin K m maxel gcd(nmin,b)
// A start is abandoned when the orbit drops below it; starts that run CAP steps without dropping/returning are
// (or are detected, by Brent's method, to enter a cycle lying entirely above them) counted as "unresolved" (and printed) so that completeness can be audited.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
typedef __int128 i128;
static long gcdl(long a,long b){while(b){long t=a%b;a=b;b=t;}return a<0?-a:a;}
int main(int argc,char**argv){
  long CAP = argc>1? atol(argv[1]) : 100000;
  long b,s,N; char rest[256];
  while(scanf("%ld %ld %ld",&b,&s,&N)==3){
    if(!fgets(rest,sizeof rest,stdin)) rest[0]=0;
    long c=s*b; long unresolved=0; long ncyc=0;
    #pragma omp parallel for schedule(dynamic,1<<16) reduction(+:unresolved,ncyc)
    for(long n0=1;n0<=N;n0+=2){
      if(n0%3==0) continue;
      i128 n=n0, mx=n0, saved=n0; long K=0,m=0,pw=1; int ok=0;
      while(K<CAP){
        if(n&1){ n=(3*n+c)/2; m++; } else n/=2;
        K++; if(n>mx) mx=n;
        if(n==n0){ok=1;break;}
        if(n<n0) {ok=2;break;}
        if(n==saved){ok=3;break;}          // entered a cycle not through n0 (all its points > n0): found at its own min
        if(K==pw){saved=n; pw<<=1;}       // Brent
      }
      if(ok==1){ ncyc++;
        #pragma omp critical
        printf("C %ld %ld %ld %ld %ld %.17g %ld\n",b,s,n0,K,m,(double)mx,gcdl(n0,b)); }
      else if(ok==0){ unresolved++;
        #pragma omp critical
        printf("U %ld %ld %ld\n",b,s,n0); }
    }
    printf("DONE %ld %ld %ld cycles=%ld unresolved=%ld\n",b,s,N,ncyc,unresolved); fflush(stdout);
  }
}
