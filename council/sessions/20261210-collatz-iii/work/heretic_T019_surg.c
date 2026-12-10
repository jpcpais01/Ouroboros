/* HERETIC T019: densities of the classes created by one-point cycle surgery f(z)=z
   (class of z = B_T(z) = n whose T-orbit passes through z), and the trunk-surgery fake
   (f(1)=3, f(3^k)=3^{k+1}): fraction of n<N whose fake-orbit reaches 3^k for all k,
   = fraction NOT of the form 2^i 3^j (j>=1) (all n<N reach 1 under T in this range). */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
int main(){
  int zs[]={5,7,9,11,13,17,27,31,41}; int nz=9;
  for(int L=20; L<=26; L+=3){
    uint64_t N=1ULL<<L; uint64_t cnt[9]={0}; uint64_t pow23=0;
    for(uint64_t n=1;n<N;n++){
      uint64_t m=n; int hit[9]={0};
      while(m!=1){ for(int i=0;i<nz;i++) if(m==(uint64_t)zs[i]) hit[i]=1;
        m = (m&1)? (3*m+1)/2 : m/2; }
      for(int i=0;i<nz;i++) cnt[i]+=hit[i];
      uint64_t q=n; while(!(q&1)) q>>=1; int j=0; while(q%3==0){q/=3;j++;} if(q==1&&j>=1) pow23++;
    }
    printf("N=2^%d  d(B_T(z)) for z=",L);
    for(int i=0;i<nz;i++) printf(" %d:%.4f",zs[i],(double)cnt[i]/(N-1));
    printf("\n   fake: fraction of n<N swallowed by the divergent class = %.8f  (#2^i3^j exceptions=%llu)\n",
           1.0-(double)pow23/(N-1),(unsigned long long)pow23);
  }
  return 0;}
