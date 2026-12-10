// Split d(B(v)) into "from above" (v is a new running minimum of the orbit of N, i.e. v = first orbit value <= v)
// and "from below" (orbit was already below v before hitting v). Accelerated T. Starts N in [1,X).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  int LX=atoi(argv[1]); int LV=atoi(argv[2]);
  uint64_t X=1ULL<<LX, V=1ULL<<LV;
  uint32_t *A=calloc(V,4),*B=calloc(V,4);
  for(uint64_t N=1;N<X;N++){
    uint64_t n=N, mn=UINT64_MAX;
    while(1){
      if(n<V){ if(n<mn) A[n]++; else B[n]++; }
      if(n<mn) mn=n;
      if(n==1) break;
      n = (n&1)? (3*n+1)/2 : n/2;
    }
  }
  printf("# X=2^%d. per window [2^j,2^{j+1}): max v*dA, argmax, max v*dB, argmax, mean v*dA, mean v*dB, max v*(dA+dB), argmax\n",LX);
  for(int j=8;j<LV;j++){
    double mA=0,mB=0,mT=0,sA=0,sB=0; uint64_t aA=0,aB=0,aT=0;
    for(uint64_t v=1ULL<<j; v<(2ULL<<j); v++){
      double a=(double)v*A[v]/X, b=(double)v*B[v]/X;
      sA+=a; sB+=b;
      if(a>mA){mA=a;aA=v;} if(b>mB){mB=b;aB=v;} if(a+b>mT){mT=a+b;aT=v;}
    }
    double n=(double)(1ULL<<j);
    printf("j=%2d  maxA %7.3f @%-8llu maxB %8.3f @%-8llu  meanA %.3f meanB %.3f  maxTot %8.3f @%llu\n",j,mA,(unsigned long long)aA,mB,(unsigned long long)aB,sA/n,sB/n,mT,(unsigned long long)aT);
  }
  return 0;
}
