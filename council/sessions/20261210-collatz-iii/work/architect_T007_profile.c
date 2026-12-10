// ARCHITECT idea round: 3-adic / scale profile of basins B(a) (accelerated T).
// in[n]=1 iff orbit of n hits a. Uses: orbit of n either hits a before dropping below n, or inherits in[] of first value < n.
// Reports block densities c_j = #(B∩[2^j,2^{j+1}))/2^j, relative densities in classes mod 3 and mod 9,
// and checks the exact lemma #(B∩(2 mod 3)∩[X,2X)) = #(B∩[2X/3,4X/3)) - #(B∩[X/3,2X/3)) + O(1).
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
int main(int argc,char**argv){
  int J=atoi(argv[1]); uint64_t a=strtoull(argv[2],0,10);
  uint64_t N=1ULL<<J; unsigned char*in=calloc(N,1);
  for(uint64_t n=1;n<N;n++){
    uint64_t v=n; int hit=0;
    for(;;){ if(v==a){hit=1;break;} if(v<n){hit=in[v];break;} if(n==1&&v==1&&a!=1){/*cycle 1-2*/ hit=0;break;}
      v=(v&1)?(3*v+1)/2:v/2; if(n<=2 && v==n){hit=(a==n||a==3-n);break;} }
    in[n]=hit; }
  // prefix counts
  uint64_t *P=malloc((N+1)*8); P[0]=0; for(uint64_t n=0;n<N;n++)P[n+1]=P[n]+in[n];
  printf("a=%llu  N=2^%d\n",(unsigned long long)a,J);
  printf(" j   c_j      rel(0m3) rel(1m3) rel(2m3)  | rel mod 9 (0..8)                          | lemma lhs  rhs\n");
  for(int j=8;j<J;j++){
    uint64_t X=1ULL<<j; uint64_t tot=P[2*X]-P[X]; double c=(double)tot/X;
    uint64_t m3[3]={0},m9[9]={0};
    for(uint64_t n=X;n<2*X;n++) if(in[n]){m3[n%3]++;m9[n%9]++;}
    long long rhs=(long long)(P[(4*X)/3]-P[(2*X)/3])-(long long)(P[(2*X)/3]-P[X/3]);
    printf("%2d %.6f  ",j,c);
    for(int s=0;s<3;s++)printf(" %.4f ",tot? 3.0*m3[s]/tot:0);
    printf(" |");
    for(int s=0;s<9;s++)printf(" %.3f",tot?9.0*m9[s]/tot:0);
    if(2*X<=N/1) printf(" | %llu %lld\n",(unsigned long long)m3[2],rhs); else printf("\n");
  }
  return 0;}
