// chi^2/dof of B(a) ∩ [X,2X) over classes mod 3^m (flatness test at depth m); ~1 means indistinguishable from flat.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  int J=atoi(argv[1]); uint64_t a=strtoull(argv[2],0,10);
  uint64_t N=1ULL<<J; unsigned char*in=calloc(N,1);
  for(uint64_t n=1;n<N;n++){ uint64_t v=n; int hit=0;
    for(;;){ if(v==a){hit=1;break;} if(v<n){hit=in[v];break;} if(n<=2){hit=(a<=2);break;} v=(v&1)?(3*v+1)/2:v/2; }
    in[n]=hit; }
  printf("a=%llu: chi2/dof over classes mod 3^m in [X,2X)\n j  ",(unsigned long long)a);
  for(int m=1;m<=10;m++)printf("  m=%-4d",m); printf("\n");
  static uint64_t cnt[59049];
  for(int j=14;j<J;j+=2){ uint64_t X=1ULL<<j; printf("%2d ",j);
    uint64_t q=1; for(int m=1;m<=10;m++){ q*=3; if(q>X/50){printf("   -    ");continue;}
      for(uint64_t s=0;s<q;s++)cnt[s]=0; uint64_t tot=0;
      for(uint64_t n=X;n<2*X;n++) if(in[n]){cnt[n%q]++;tot++;}
      double chi=0; for(uint64_t s=0;s<q;s++){ double e=(double)tot*( (double)((2*X-s+q-1)/q - (X-s+q-1)/q) )/X; double d=cnt[s]-e; chi+=d*d/e; }
      printf(" %7.2f",chi/(q-1)); }
    printf("\n"); }
  return 0;}
