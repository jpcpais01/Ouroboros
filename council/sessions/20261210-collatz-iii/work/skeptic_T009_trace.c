// Skeptic T009: exact check of Visionary T008 entrance-trace identity:
// #(B(x)∩[2Y,N)) = sum_{x' in B(x)∩[Y,2Y)} E_{Y,N}(x'), for ALL x<2Y. Direct side by full orbit iteration.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
static u64 T(u64 n){return (n&1)?(3*n+1)/2:n/2;}
int main(int argc,char**argv){ u64 Y=1ULL<<atoi(argv[1]), N=1ULL<<atoi(argv[2]);
  u64 *E=calloc(2*Y,8), *D=calloc(2*Y,8); u64 *stamp=calloc(2*Y,8); u64 nonentry=0;
  for(u64 n=2*Y;n<N;n++){ u64 m=n; while(m>=2*Y) m=T(m); E[m]++; // entrance point
    if(m<Y){printf("entrance below Y! n=%llu\n",n);return 1;}
    // direct: mark all x<2Y on the full orbit of n (to 1)
    u64 v=n; while(1){ if(v<2*Y && stamp[v]!=n){stamp[v]=n; D[v]++;} if(v==1) break; v=T(v);} 
    if(stamp[2]!=n){} }
  long bad=0; u64 maxdiff=0;
  for(u64 x=1;x<2*Y;x++){ u64 S=0; for(u64 xp=Y;xp<2*Y;xp++){ u64 v=xp; int hit=0; while(1){ if(v==x){hit=1;break;} if(v==1){ if(x==2) hit=1; break;} v=T(v);} if(hit) S+=E[xp]; }
    if(S!=D[x]){bad++; u64 d=S>D[x]?S-D[x]:D[x]-S; if(d>maxdiff)maxdiff=d;} }
  printf("Y=%llu N=%llu: x checked=%llu, mismatches=%ld (max diff %llu)\n",Y,N,2*Y-1,bad,maxdiff); return 0;}
