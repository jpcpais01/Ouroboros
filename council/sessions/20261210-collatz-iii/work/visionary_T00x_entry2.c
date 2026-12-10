// First-entry law vs tree density on dyadic windows [Y,2Y), accelerated T.
// For n in [1,N): p_Y(x) = #{n: first value of the orbit below 2Y is x}/N  (x in [Y,2Y), entered from 2x)
//                 d_Y(x) = #{n: orbit of n visits x}/N   (visit frequency = tree density estimate)
// Exact identity (paper): d(B(x)) = sum_{x' in [Y,2Y), x in O(x')} p_Y(x') + O(#{n<2Y}/N).
// Reports max_x Y*p_Y(x), max_x Y*d_Y(x), and the argmaxes, for Y=2^j.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  uint64_t N = strtoull(argv[1],0,10);
  int J0=atoi(argv[2]), J1=atoi(argv[3]);
  int nj=J1-J0+1;
  uint32_t **P=malloc(nj*sizeof*P), **D=malloc(nj*sizeof*D);
  for(int t=0;t<nj;t++){uint64_t Y=1ULL<<(J0+t); P[t]=calloc(Y,4); D[t]=calloc(Y,4);}
  for(uint64_t n=1;n<N;n++){
    uint64_t x=n; int entered[64]={0};
    while(x!=1){
      // record visits
      int j=63-__builtin_clzll(x); // x in [2^j,2^{j+1})
      if(j>=J0 && j<=J1){ int t=j-J0; uint64_t Y=1ULL<<j; D[t][x-Y]++; }
      x = (x&1)? (3*x+1)/2 : x/2;
      if(x>=(1ULL<<62)){fprintf(stderr,"overflow\n");return 1;}
      // first entry below 2Y happens by a halving step into [Y,2Y)
      int k=63-__builtin_clzll(x);
      if(!(x&0) ){}
      if(k>=J0 && k<=J1){ int t=k-J0; if(!entered[t]){ /* entering window from above? */ }
      }
    }
    // second pass for first entry (simple): for each window, first time orbit value < 2Y
    x=n; uint64_t mn=n; // running min
    for(int t=nj-1;t>=0;t--){ }
    { uint64_t y=n; int done[64]={0};
      // windows j: first time value < 2^{j+1}; if n < 2^{j+1} itself, no entry (start inside)
      while(1){
        for(int t=0;t<nj;t++) if(!done[t]){ uint64_t Y=1ULL<<(J0+t); if(n<2*Y){done[t]=1;continue;} if(y<2*Y){ if(y>=Y) P[t][y-Y]++; done[t]=1; } }
        int all=1; for(int t=0;t<nj;t++) if(!done[t]) all=0; if(all||y==1) break;
        y = (y&1)? (3*y+1)/2 : y/2;
      }
    }
  }
  for(int t=0;t<nj;t++){ uint64_t Y=1ULL<<(J0+t); double mp=0,md=0; uint64_t ap=0,ad=0; double sp=0;
    for(uint64_t i=0;i<Y;i++){ double p=(double)P[t][i]*Y/N, d=(double)D[t][i]*Y/N; sp+=P[t][i]; if(p>mp){mp=p;ap=Y+i;} if(d>md){md=d;ad=Y+i;} }
    {int ts[6]={2,4,8,12,16,24}; printf("  tail Y*p_Y>t, t=2,4,8,12,16,24 (fraction of window):"); for(int q=0;q<6;q++){uint64_t c=0; for(uint64_t i=0;i<Y;i++) if((double)P[t][i]*Y/N>ts[q]) c++; printf(" %.2e",(double)c/Y);} printf("\n");}
    printf("Y=2^%d  sum p_Y=%.4f  max Y*p_Y=%.3f at %llu   max Y*d=%.3f at %llu\n",J0+t,sp/N,mp,(unsigned long long)ap,md,(unsigned long long)ad);
  }
}
