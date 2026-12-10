/* SKEPTIC T024: is PFI (Craftsman T023) false for the Heretic's trunk fake?
   Computes g_K=|U^K_X|/|W_X| and r_K=E[A|U^K]/E[A] for T and for fake (fake(1)=3, fake(3^k)=3^(k+1)),
   W_X=[X,3X/2], A_X(u)=#{1<=n<X: u in orbit(n)}. Exact integer arithmetic. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned __int128 u128;
static int is_pow3(u128 n){ if(n<3) return 0; while(n%3==0) n/=3; return n==1; }
static u128 step(u128 n,int fake){ if(fake){ if(n==1) return 3; if(is_pow3(n)) return n*3; }
  return (n&1)? (3*n+1)/2 : n/2; }
int main(int argc,char**argv){ int L=atoi(argv[1]); uint64_t X=1ULL<<L, W=X/2+1;
 for(int fake=0;fake<=1;fake++){
  uint32_t *A=calloc(W,4);
  for(uint64_t n=1;n<X;n++){ u128 v=n; long it=0;
    while(1){ if(v>=X && v<=X+X/2) A[(uint64_t)(v-X)]++;
      if(!fake && v==1) break;
      if(fake && is_pow3(v) && v> X+X/2) break;
      v=step(v,fake); if(++it>100000){fprintf(stderr,"cap n=%lu\n",(unsigned long)n);break;} } }
  double tot=0; for(uint64_t i=0;i<W;i++) tot+=A[i];
  printf("map=%s L=%d meanA=%.4f flux=sum A/X=%.4f maxA/X=%.4f\n",fake?"fake":"T",L,tot/W,tot/X,0.0);
  int Ks[4]={4,8,L/2-1,L/2};
  for(int q=0;q<4;q++){ int K=Ks[q]; double cnt=0,sA=0; uint64_t maxA=0;
    for(uint64_t i=0;i<W;i++){ u128 u=X+i,v=u; int ok=1; for(int k=1;k<=K;k++){ v=step(v,fake); if(v<X){ok=0;break;} }
      if(ok){cnt++; sA+=A[i]; if(A[i]>maxA) maxA=A[i];} }
    printf("  K=%2d g_K=%.5f r_K=%.4f maxA_on_U/X=%.4f  (X^{eta/2}=%.3f)\n",K,cnt/W,(sA/cnt)/(tot/W),(double)maxA/X,
      __builtin_pow(2.0,0.025*L)); }
  free(A);} return 0; }
