/* Gate mass GM_K(X) = (1/X) sum_{u in U^K_X} A_X(u) for T and for the surgery fake
   (fake = T except 1->3, 3^k->3^{k+1}). W_X=[X,1.5X], U^K_X = u in W_X staying >= X for K steps,
   A_X(u) = #{n<X : u in forward orbit(n)} (all visits, counted once per n).
   Audit of Heretic T036: at trunk-free scales (no 3^k in W_X) GM^fake <= GM^T. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
typedef unsigned long long u64;
static int is_pow3(u64 v){ if(v<3) return 0; while(v%3==0) v/=3; return v==1; }
static u64 T(u64 n){ return (n&1)? (3*n+1)/2 : n/2; }
static u64 F(u64 n){ if(n==1) return 3; if(is_pow3(n)) return 3*n; return T(n); }
static double gm(int L,int K,int fake,int *trunk){
  u64 X=1ULL<<L, Xh=X+X/2; u64 W=Xh-X+1;
  int *A=calloc(W,sizeof(int)); int *last=malloc(W*sizeof(int));
  for(u64 i=0;i<W;i++) last[i]=-1;
  *trunk=0; for(u64 p=3;p<=Xh;p*=3) if(p>=X) *trunk=1;
  for(u64 n=1;n<X;n++){
    u64 v=n; long steps=0;
    while(1){
      if(v>=X && v<=Xh){ u64 i=v-X; if(last[i]!=(int)n){last[i]=(int)n;A[i]++;} }
      if(!fake && v==1) break;
      if(fake && is_pow3(v) && v>Xh) break;      /* trunk above window: only powers of 3 follow */
      if(fake && v==1){ v=3; continue; }
      v = fake? F(v) : T(v);
      if(++steps>100000){fprintf(stderr,"long orbit %llu\n",n);break;}
    }
  }
  double s=0;
  for(u64 u=X;u<=Xh;u++){
    u64 v=u; int ok=1;
    for(int k=0;k<K;k++){ v= fake?F(v):T(v); if(v<X){ok=0;break;} }
    if(ok) s+=A[u-X];
  }
  free(A);free(last); return s/(double)X;
}
int main(){
  for(int L=12;L<=22;L++){ int K=L/2,tr;
    double gt=gm(L,K,0,&tr), gf=gm(L,K,1,&tr);
    printf("L=%2d K=%2d trunk_in_W=%d GM_T=%.6f GM_fake=%.6f diff=%+.2e\n",L,K,tr,gt,gf,gf-gt); fflush(stdout);}
}
