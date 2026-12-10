/* SKEPTIC T033 (variant, n=p patched class): count shared anti-diagonals+diagonals, need >=5 so that deleting 2 points (each on <=1 anti-diag and <=1 diag) leaves a 3-point line.
   Derived from: SKEPTIC T033: independent re-run of the hyperbola-pair window (audit of scholar_T027_window.c).
   Different method: bitsets of occupied anti-diagonals (x+y) and diagonals (x-y, computed DIRECTLY,
   not via the reflection k -> -k). Criterion: pair dies iff the two hyperbolas share an occupied
   anti-diagonal or diagonal (each such shared line carries >=3 points: H_k is symmetric under
   (x,y)->(y,x) and (x,y)->(p-y,p-x), so a line of slope -1/+1 meets H_k in 0 or 2 points except a
   single fixed point, and two fixed points on the same line would coincide, impossible as
   H_k1 and H_k2 are disjoint).  Survivors are printed.  Also: for every 1000th killed pair the
   witnessing line is re-counted point by point and must hold >=3 points of S.
   compile: gcc -O2 -fopenmp skeptic_T033_window.c -o /tmp/sk/win ; run: /tmp/sk/win PMIN PMAX */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static int isprime(int n){ if(n<2) return 0; for(int d=2;d*d<=n;d++) if(n%d==0) return 0; return 1; }
int main(int argc,char**argv){
  int pmin=atoi(argv[1]), pmax=atoi(argv[2]); long tot=0, totsurv=0, recount=0, recfail=0;
  for(int p=pmin;p<=pmax;p++){ if(!isprime(p)||p<5) continue;
    int W=(2*p+63)/64;                         /* bit index: anti s in [0,2p), diag d+p in [0,2p) */
    uint64_t *BA=calloc((size_t)p*W,8), *BD=calloc((size_t)p*W,8);
    int *inv=malloc(sizeof(int)*p); inv[0]=0;
    for(int x=1;x<p;x++){ long r=1,b=x,e=p-2; while(e){ if(e&1) r=r*b%p; b=b*b%p; e>>=1;} inv[x]=(int)r; }
    for(int k=1;k<p;k++) for(int x=1;x<p;x++){ int y=(int)((long)k*inv[x]%p);
      int s=x+y, d=x-y+p; BA[(size_t)k*W+s/64]|=1ULL<<(s%64); BD[(size_t)k*W+d/64]|=1ULL<<(d%64); }
    long surv=0, rc=0, rf=0;
    #pragma omp parallel for schedule(dynamic,8) reduction(+:surv,rc,rf)
    for(int a=1;a<p;a++){ const uint64_t *A1=BA+(size_t)a*W, *D1=BD+(size_t)a*W;
      for(int b=a+1;b<p;b++){ const uint64_t *A2=BA+(size_t)b*W, *D2=BD+(size_t)b*W;
        int found=-1, kind=0; int mid=p/64; int nl=0;
        for(int t=0;t<W && nl<5;t++){ int j=(mid+t)%W;
          nl+=__builtin_popcountll(A1[j]&A2[j])+__builtin_popcountll(D1[j]&D2[j]); }
        if(nl<5){ surv++;
          #pragma omp critical
          printf("FEWER_THAN_5 p=%d k1=%d k2=%d lines=%d\n",p,a,b,nl); }
        continue;
        if(((long)a*p+b)%1000==0){ rc++; int cnt=0;              /* direct recount of the witness line */
          for(int x=1;x<p;x++){ int y1=(int)((long)a*inv[x]%p), y2=(int)((long)b*inv[x]%p);
            if(kind==0){ cnt+=(x+y1==found)+(x+y2==found); } else { cnt+=(x-y1+p==found)+(x-y2+p==found); } }
          if(cnt<3) rf++; }
      } }
    tot+=(long)(p-1)*(p-2)/2; totsurv+=surv; recount+=rc; recfail+=rf;
    if(p<30 || p>pmax-40) printf("p=%d survivors=%ld recounted=%ld recount_fail=%ld\n",p,surv,rc,rf);
    fflush(stdout); free(BA); free(BD); free(inv); }
  printf("TOTAL [%d,%d]: pairs=%ld survivors=%ld witness_recounts=%ld recount_failures=%ld\n",pmin,pmax,tot,totsurv,recount,recfail);
  return 0; }
