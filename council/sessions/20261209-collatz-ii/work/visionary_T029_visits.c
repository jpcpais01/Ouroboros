// VISIONARY T029: exact visit counts V[y] = #{m in (X/2,X] : accelerated orbit of m visits y}, y < A.
// Two-phase: (1) each m walks until first point z < A: arrivals[z]++ ; (2) each z<A with arrivals>0 walks its orbit to 1,
// adding arrivals[z] to every visited point < A. Equivalent to Heretic's T023 counts. Usage: ./a X A out.bin (uint64 array A)
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <omp.h>
int main(int argc,char**argv){
  uint64_t X=strtoull(argv[1],0,10), A=strtoull(argv[2],0,10);
  int P=omp_get_max_threads();
  uint32_t **loc=malloc(P*sizeof(uint32_t*));
  for(int t=0;t<P;t++) loc[t]=calloc(A,4);
  #pragma omp parallel for schedule(dynamic,1<<16)
  for(uint64_t m=X/2+1;m<=X;m++){
    uint32_t *V=loc[omp_get_thread_num()];
    unsigned __int128 n=m;
    while(n>=A) n = (n&1)? (3*n+1)/2 : n/2;
    V[(uint64_t)n]++;
  }
  uint64_t *arr=calloc(A,8), *vis=calloc(A,8);
  for(int t=0;t<P;t++) for(uint64_t a=0;a<A;a++) arr[a]+=loc[t][a];
  for(uint64_t z=1;z<A;z++) if(arr[z]){
    unsigned __int128 n=z;
    while(1){ if(n<A) vis[(uint64_t)n]+=arr[z]; if(n==1) break; n=(n&1)?(3*n+1)/2:n/2; }
  }
  FILE*f=fopen(argv[3],"wb"); fwrite(vis,8,A,f); fclose(f);
  return 0;
}
