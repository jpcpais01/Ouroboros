// V[a] = #{ m <= X : the accelerated Collatz orbit of m (m, T m, ..., until 1) visits a }, for a <= A.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  uint64_t X=strtoull(argv[1],0,10), A=strtoull(argv[2],0,10);
  uint32_t *V=calloc(A+1,4);
  for(uint64_t m=1;m<=X;m++){
    uint64_t n=m;
    while(1){ if(n<=A) V[n]++; if(n==1) break; n = (n&1)? (3*n+1)/2 : n/2; }
  }
  fwrite(V,4,A+1,stdout);
  return 0;
}
