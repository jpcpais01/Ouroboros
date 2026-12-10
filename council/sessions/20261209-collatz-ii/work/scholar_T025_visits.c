// SCHOLAR T025: copy of HERETIC T023 visits counter. V[a] = #{ m in (X/2, X] : accelerated orbit of m visits a }, a <= A. OpenMP.
// Output raw uint32 array to file (A+1 entries). Usage: ./a X A out.bin
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
int main(int argc,char**argv){
  uint64_t X=strtoull(argv[1],0,10), A=strtoull(argv[2],0,10);
  int P=omp_get_max_threads();
  uint32_t **loc=malloc(P*sizeof(uint32_t*));
  for(int t=0;t<P;t++) loc[t]=calloc(A+1,4);
  #pragma omp parallel for schedule(dynamic,65536)
  for(uint64_t m=X/2+1;m<=X;m++){
    uint32_t *V=loc[omp_get_thread_num()];
    unsigned __int128 n=m;
    while(1){ if(n<=A) V[(uint64_t)n]++; if(n==1) break; n = (n&1)? (3*n+1)/2 : n/2; }
  }
  for(int t=1;t<P;t++) for(uint64_t a=0;a<=A;a++) loc[0][a]+=loc[t][a];
  FILE*f=fopen(argv[3],"wb"); fwrite(loc[0],4,A+1,f); fclose(f);
  return 0;
}
