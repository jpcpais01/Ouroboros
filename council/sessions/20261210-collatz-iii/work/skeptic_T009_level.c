// Skeptic T009: level L_t = q(N+1)-q(N) among pairs (N,N+1) not yet balanced-merged; step distribution and spread.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
int main(int argc,char**argv){ int n=atoi(argv[1]); u64 M=1ULL<<n; long hist[200]={0}; double s2[64]={0}; long alive[64]={0}; long st[64][3]={{0}};
  for(u64 N=0;N<M;N++){ u64 a=N,b=N+1; int qa=0,qb=0,t,dead=0;
    for(t=1;t<=n;t++){ int pa=a&1,pb=b&1; if(pa){a=(3*a+1)/2;qa++;} else a/=2; if(pb){b=(3*b+1)/2;qb++;} else b/=2;
      if(a==b){dead=1;break;} int L=qb-qa; alive[t]++; s2[t]+=L*L; st[t][pb-pa+1]++; }
    if(!dead) hist[qb-qa+100]++; }
  printf("# n=%d; t alive_frac  E[L^2|alive]  P(step=-1,0,+1 at t | alive at t)\n",n);
  for(int t=1;t<=n;t++) printf("%2d %.4f %7.3f   %.3f %.3f %.3f\n",t,(double)alive[t]/M,s2[t]/alive[t],(double)st[t][0]/alive[t],(double)st[t][1]/alive[t],(double)st[t][2]/alive[t]);
  printf("# level histogram of unmerged at t=n:\n"); for(int i=0;i<200;i++) if(hist[i]) printf("L=%d %.5f\n",i-100,(double)hist[i]/M);
  return 0;}
