// HERETIC opening idea: "fat basins". For the accelerated map T(n)=n/2, (3n+1)/2,
// count, for every y<=Y, how many n in (X/2, X] have y in their forward orbit (Pred*(y)).
// Output y, count, y*count/(X/2)  (the normalized basin density kappa(y)).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  uint64_t X=strtoull(argv[1],0,10); uint64_t Y=strtoull(argv[2],0,10);
  uint64_t *cnt=calloc(Y+1,8); uint64_t steps=0;
  for(uint64_t n=X/2+1;n<=X;n++){
    unsigned __int128 v=n;
    while(v!=1){ if(v<=Y) cnt[(uint64_t)v]++;
      v = (v&1)? (3*v+1)/2 : v/2; steps++; }
    cnt[1]++;
  }
  double N=(double)(X-X/2);
  for(uint64_t y=1;y<=Y;y++) printf("%llu %llu %.6f\n",(unsigned long long)y,(unsigned long long)cnt[y],y*cnt[y]/N);
  fprintf(stderr,"steps %llu\n",(unsigned long long)steps);
}
