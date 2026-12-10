// Full exact DP of Phi_k on ALL units mod 3^k, k<=K: F_k(r)=Phi_k(2^r), r mod P_k=2*3^(k-1).
// F_k(r)=sum_{a>=1} 2^-a e(<2^(r-a)>/3^k) F_{k-1}(r-a)  via G(r)=(G(r-1)+h(r-1))/2, warm-up 200 steps (cyclic).
// Prints |phi(k)|, sup over units, argmax r (taken as representative in (-P/2,P/2]), and |Phi(-1)| check.
// gcc -O2 -o /tmp/cr/full craftsman_T027_full.c -lm ; /tmp/cr/full 18
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <stdint.h>
int main(int argc,char**argv){
  int K=atoi(argv[1]); double complex *Fp=malloc(sizeof(double complex)*2); Fp[0]=Fp[1]=1; uint64_t Pp=1; // F_0 period 1
  Fp[0]=1;
  uint64_t q=1;
  for(int k=1;k<=K;k++){
    q*=3; uint64_t P=2*q/3; double complex *F=malloc(sizeof(double complex)*P);
    if(!F){fprintf(stderr,"oom\n");return 1;}
    // start at t=-W: 2^{-W} mod q
    int W=200; uint64_t inv2=(q+1)/2, x=1; for(int i=0;i<W;i++) x=(x*inv2)%q;
    double complex g=0; int64_t t=-W;
    double sup=0; int64_t arg=0;
    for(int64_t r=-W+1; r<(int64_t)P; r++){
      // h(t=r-1)
      uint64_t idx = (uint64_t)(((t % (int64_t)Pp)+(int64_t)Pp)%(int64_t)Pp);
      double complex h=cexp(2*M_PI*I*((double)x/(double)q))*Fp[k==1?0:idx];
      g=0.5*(g+h); x=(2*x)%q; t++;
      if(r>=0){F[r]=g; double a=cabs(g); if(a>sup){sup=a;arg=r;}}
    }
    int64_t rep = arg>(int64_t)P/2 ? arg-(int64_t)P : arg;
    // 2^(P/2) = -1 mod 3^k ; conjugate symmetry: |F(r+P/2)|=|F(r)|; report rep mod P/2 too
    int64_t rh = arg % (int64_t)(P/2); if(rh>(int64_t)P/4) rh-= (int64_t)(P/2);
    printf("k=%2d |phi|=%.10e sup=%.10e argmax r=%lld (mod P/2 rep %lld; r-k*log2(3)=%.2f) |F(P/2)|=%.10e\n",k,cabs(F[0]),sup,(long long)rep,(long long)rh,rh-k*log2(3.0),cabs(F[P/2]));
    fflush(stdout); free(Fp); Fp=F; Pp=P;
  }
  return 0;
}
