/* SCHOLAR T027: close the window below the explicit p0 of effective Theorem H.
   For every odd prime 5<=p<=PMAX and every unordered pair k1<k2 in F_p^*, the union
   H_k1 u H_k2 on {1..p-1}^2 (H_k={(x,<k/x>)}) is shown to have a line with >=3 points by
   finding a shared anti-diagonal x+y=s (A1(s)A2(s)>=1, not both 1) or, failing that, a shared
   diagonal (same test for -k1,-k2 via (x,y)->(x,p-y)). Pairs with neither are printed.
   Usage: ./a.out PMIN PMAX     compile: gcc -O2 -fopenmp */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int isprime(int n){ if(n<2) return 0; for(int d=2;d*d<=n;d++) if(n%d==0) return 0; return 1; }
static void build(int p,const int *inv,int a,unsigned char *A){
  memset(A,0,2*p);
  for(int x=1;x<p;x++){ int y=(int)((long)a*inv[x]%p); A[x+y]++; }
}
/* 1 if some point (x,<b/x>) of H_b lies on an anti-diagonal s with A[s]>=1 and not both counts 1 */
static long scanned=0;
static int hit(int p,const int *inv,int b,const unsigned char *A,long *len){
  for(int x=1;x<p;x++){ int y=(int)((long)b*inv[x]%p); int s=x+y;
    if(A[s] && (A[s]>=2 || x!=y)){ *len+=x; return 1; } }
  *len+=p; return 0;
}
int main(int argc,char**argv){
  int pmin=atoi(argv[1]), pmax=atoi(argv[2]);
  long totpairs=0, totsurv=0;
  for(int p=pmin;p<=pmax;p++){ if(!isprime(p)||p<5) continue;
    int *inv=malloc(sizeof(int)*p); inv[0]=0;
    for(int x=1;x<p;x++){ long r=1,b=x,e=p-2; while(e){ if(e&1) r=r*b%p; b=b*b%p; e>>=1;} inv[x]=(int)r; }
    long surv=0, viaDiag=0, len=0;
    #pragma omp parallel reduction(+:surv,viaDiag,len)
    { unsigned char *A=malloc(2*p), *D=malloc(2*p);
      #pragma omp for schedule(dynamic,4)
      for(int a=1;a<p;a++){ build(p,inv,a,A); build(p,inv,p-a,D);
        for(int b=a+1;b<p;b++){
          if(hit(p,inv,b,A,&len)) continue;
          if(hit(p,inv,p-b,D,&len)){ viaDiag++; continue; }
          surv++;
          #pragma omp critical
          printf("SURVIVOR p=%d k1=%d k2=%d\n",p,a,b);
        } }
      free(A); free(D); }
    totpairs += (long)(p-1)*(p-2)/2; totsurv+=surv;
    if(p<200 || p%500<10 || p>pmax-60) printf("p=%d pairs=%ld survivors=%ld needed_diagonals=%ld mean_scan=%.2f\n",p,(long)(p-1)*(p-2)/2,surv,viaDiag,(double)len/((p-1)*(p-2)/2));
    fflush(stdout); free(inv);
  }
  printf("TOTAL primes in [%d,%d]: pairs=%ld survivors=%ld\n",pmin,pmax,totpairs,totsurv);
  return 0;
}
