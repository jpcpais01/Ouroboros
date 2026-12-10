// Skeptic T009: independent recomputation of f_n(c) (Scholar T004 / Petojevic-Tamura):
// f_n(c) = fraction of residues N mod 2^n s.t. N, N+c have NOT balanced-merged (T^t N == T^t(N+c), equal odd counts) by time n.
// Exact: merge event at time t depends on N mod 2^t, so iterate integers N in [0,2^nmax), record first balanced merge time.
#include <stdio.h>
#include <stdlib.h>
typedef unsigned long long u64;
int main(int argc,char**argv){ int nmax=atoi(argv[1]); u64 c=strtoull(argv[2],0,10);
  u64 M=1ULL<<nmax; u64 hist[80]={0}; u64 unbal=0; // unbalanced (unequal-q) same-value meetings before balanced
  for(u64 N=0;N<M;N++){ u64 a=N,b=N+c; int qa=0,qb=0,t; int ub=0;
    for(t=1;t<=nmax;t++){ if(a&1){a=(3*a+1)/2;qa++;} else a/=2; if(b&1){b=(3*b+1)/2;qb++;} else b/=2;
      if(a==b){ if(qa==qb) break; else {ub=1; break;} } }
    if(t<=nmax && !ub) hist[t]++; if(ub) unbal++; }
  u64 cum=0; printf("# c=%llu nmax=%d ; unequal-q coincidences (never balanced-merge): %llu\n# n f_n(c) sqrt(n+1)*f_n\n",c,nmax,unbal);
  for(int n=1;n<=nmax;n++){ cum+=hist[n]; double f=1.0-(double)cum/M; printf("%2d %.6f %.4f\n",n,f,f*__builtin_sqrt(n+1.0)); }
  return 0; }
