// Split d(B(v)) by the running minimum m of the orbit of N just before it hits v:
// S (shallow): m >= v/R  (includes "from above", m = +inf)    D (deep): m < v/R.  R=2^LR.  Also D2: m < sqrt(v).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc,char**argv){
  int LX=atoi(argv[1]), LV=atoi(argv[2]), LR=atoi(argv[3]);
  uint64_t X=1ULL<<LX, V=1ULL<<LV;
  uint32_t *S=calloc(V,4),*D=calloc(V,4),*Q=calloc(V,4);
  for(uint64_t N=1;N<X;N++){
    uint64_t n=N, mn=UINT64_MAX;
    while(1){
      if(n<V){ if(mn==UINT64_MAX || (mn<<LR)>=n) S[n]++; else D[n]++;
               if(mn!=UINT64_MAX && mn*mn<n) Q[n]++; }
      if(n<mn) mn=n;
      if(n==1) break;
      n=(n&1)?(3*n+1)/2:n/2;
    }
  }
  printf("# X=2^%d R=2^%d: window max of v*d for shallow S (min>=v/R), deep D (min<v/R), very deep Q (min<sqrt v)\n",LX,LR);
  for(int j=10;j<LV;j++){
    double mS=0,mD=0,mQ=0; uint64_t aS=0,aD=0,aQ=0;
    for(uint64_t v=1ULL<<j; v<(2ULL<<j); v++){
      double s=(double)v*S[v]/X, d=(double)v*D[v]/X, q=(double)v*Q[v]/X;
      if(s>mS){mS=s;aS=v;} if(d>mD){mD=d;aD=v;} if(q>mQ){mQ=q;aQ=v;}
    }
    printf("j=%2d maxS %7.2f @%-8llu maxD %8.2f @%-8llu maxQ %8.2f @%llu\n",j,mS,(unsigned long long)aS,mD,(unsigned long long)aD,mQ,(unsigned long long)aQ);
  }
}
