/* Class profile of trees: e_j(c) = 3^j * #(B(a) ∩ [1,X] ∩ {c mod 3^j}) / #(B(a) ∩ [1,X]), j=1..4.
   Lemma F predicts e_1 == 1 (when densities exist); conjecture: e_j == 1 for all j. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  int U=atoi(argv[1]); uint64_t a=strtoull(argv[2],0,10); uint64_t X=1ULL<<U;
  uint8_t*f=calloc(X+1,1); uint64_t cl[81]={0},tot=0;
  for(uint64_t n=1;n<=X;n++){ uint64_t v=n; int first=1; uint8_t fl=0;
    while(1){ if(v==a) fl=1; if(!first&&v<n){fl|=f[v];break;} if(n<=2&&!first&&v<=2)break; if(n==1)break;
      v=(v&1)?(3*v+1)/2:v/2; first=0; }
    f[n]=fl; if(fl){tot++; cl[n%81]++;} }
  printf("a=%llu X=2^%d  |B|=%llu  d=%.6f\n",(unsigned long long)a,U,(unsigned long long)tot,(double)tot/X);
  int P[5]={1,3,9,27,81};
  for(int j=1;j<=4;j++){ double mn=1e9,mx=0; printf(" mod %2d: ",P[j]);
    for(int c=0;c<P[j];c++){ uint64_t s=0; for(int r=c;r<81;r+=P[j]) s+=cl[r]; double e=(double)P[j]*s/tot;
      if(j<=2) printf("%.4f ",e); if(e<mn)mn=e; if(e>mx)mx=e; }
    printf("  [min %.4f max %.4f]\n",mn,mx); }
  return 0; }
