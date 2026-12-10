// g_k = 3^k mu(r + 3^k Z_3) via g_k = L g_{k-1}  (L = unrolled halving chain, exact):
//   g_k(r) = sum_{j>=0} 2^{-j} [2^j r = 2 mod 3] (3/2) g_{k-1}((2^{j+1} r - 1)/3 mod 3^{k-1})
// Prints per level: min over units, argmin, max, and the "min-over-siblings loss"
//   R_k = sum_s (avg_t g_k(s+t3^{k-1}) - min_t g_k(s+t3^{k-1})) / sum_s avg   (s over units mod 3^{k-1})
// i.e. the relative mass a KL step destroys if it used phi = g_k.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int argc,char**argv){
  int K=atoi(argv[1]);
  long P3[40]; P3[0]=1; for(int i=1;i<40;i++) P3[i]=3*P3[i-1];
  double *gp=malloc(sizeof(double)*3); gp[0]=0; gp[1]=1.5; gp[2]=1.5; // level 1: mu(1)=1/2? computed below instead
  // level 0: g_0 = 1 on Z_3 (single class). Build level 1 from it with the same formula (k=1: (2r-1)/3 mod 1 = 0).
  double *prev=malloc(sizeof(double)); prev[0]=1;
  for(int k=1;k<=K;k++){
    long N=P3[k], Nm=P3[k-1], P=2*P3[k-1];
    double *g=calloc(N,sizeof(double)), *B=malloc(sizeof(double)*P);
    long r=1;
    for(long i=0;i<P;i++){ B[i]= (r%3==2)? 1.5*prev[((2*r-1)/3)%Nm] : 0; r=(2*r)%N; }
    double cP=pow(0.5,(double)P), acc=0; if(P>2000) cP=0;
    for(long j=P-1;j>=0;j--) acc=B[j]+0.5*acc;
    double v0=acc/(1-cP);
    // backward recurrence along the cycle r_i = 2^i
    // need r_i for i from P-1 down: compute r_{P-1} = 2^{-1} mod N = (N+1)/2
    long ri=(N+1)/2; double nxt=v0; // value at r_0=1
    for(long i=P-1;i>=1;i--){ double v=B[i]+0.5*nxt; g[ri]=v; nxt=v; ri=(ri%2==0)? ri/2 : (ri+N)/2; }
    g[1]=v0;
    double mn=1e300,mx=0,sum=0; long am=0;
    for(long x=0;x<N;x++){ if(x%3==0) continue; sum+=g[x]; if(g[x]<mn){mn=g[x];am=x;} if(g[x]>mx)mx=g[x]; }
    double lost=0,tot=0;
    if(k>=2) for(long s=0;s<Nm;s++){ if(s%3==0) continue; double a=g[s],b=g[s+Nm],c=g[s+2*Nm];
      double m=a<b?a:b; m=m<c?m:c; double av=(a+b+c)/3; lost+=av-m; tot+=av; }
    // balanced-ternary-ish description of argmin: print argmin and N-argmin
    printf("k=%2d  mean(units)=%.6f  min=%.6f at r=%ld (=-%ld)  max=%.4f  max/1.5^k=%.4f  R_k=%.5f\n",
      k, sum/(2.0*Nm), mn, am, N-am, mx, mx/pow(1.5,k), k>=2? lost/tot : 0);
    fflush(stdout);
    if(k==K){ char fn[64]; sprintf(fn,"/tmp/cw/g_k%d.bin",k); FILE*f=fopen(fn,"wb"); fwrite(g,sizeof(double),N,f); fclose(f); }
    free(prev); free(B); prev=g;
  }
}
