// Litmus: invariant classes of the 3x+5 twin. T(n)=n/2 (even), (3n+5)/2 (odd).
// For n<N coprime to 5: class = min of the cycle reached. Reports class shares,
// relative shares in residue classes mod q (equidistribution), and shift agreement.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc,char**argv){
  long N = atol(argv[1]);
  int *cls = calloc(N,sizeof(int)); // 0 = unknown; else cycle-min id index+1
  long cyc[64]; int nc=0;
  for(long n=1;n<N;n++){
    if(n%5==0) continue;
    uint64_t v=n; long steps=0; int done=0;
    while(steps<5000){
      v = (v&1)? (3*v+5)/2 : v/2; steps++;
      if(v<(uint64_t)n && v%5!=0 && cls[v]){ cls[n]=cls[v]; done=1; break; }
    }
    if(!done){ // Floyd: find cycle, its min
      uint64_t a=n,b=n; do{ a=(a&1)?(3*a+5)/2:a/2; b=(b&1)?(3*b+5)/2:b/2; b=(b&1)?(3*b+5)/2:b/2; }while(a!=b);
      uint64_t m=a,c=a; do{ c=(c&1)?(3*c+5)/2:c/2; if(c<m)m=c; }while(c!=a);
      int id=0; for(int i=0;i<nc;i++) if(cyc[i]==(long)m) id=i+1;
      if(!id){ cyc[nc++]=m; id=nc; }
      cls[n]=id;
    }
  }
  long units=0, cnt[64]={0};
  for(long n=1;n<N;n++) if(n%5) {units++; cnt[cls[n]]++;}
  printf("N=%ld units=%ld cycles(min)=",N,units);
  for(int i=0;i<nc;i++) printf(" %ld",cyc[i]); printf("\n");
  double sq=0;
  for(int i=1;i<=nc;i++){ double e=(double)cnt[i]/units; sq+=e*e; printf("class %ld share %.5f\n",cyc[i-1],e);} 
  printf("pair-coalescence prob sum eta^2 = %.4f\n",sq);
  int qs[]={2,4,8,16,32,64,3,9,27,7,11,13,25,125};
  for(int qi=0;qi<14;qi++){
    int q=qs[qi]; double maxdev=0; int arg=-1,argr=-1;
    for(int i=1;i<=nc;i++){ double e=(double)cnt[i]/units; if(e<0.01) continue;
      for(int r=0;r<q;r++){ long c=0,u=0; for(long n=r;n<N;n+=q){ if(n==0||n%5==0) continue; u++; if(cls[n]==i) c++; }
        if(u==0) continue; double dev=fabs((double)c/u/e-1); if(dev>maxdev){maxdev=dev;arg=i;argr=r;} } }
    printf("q=%3d  max_r,class |share_r/share - 1| = %.4f (class %ld, r=%d)\n",q,maxdev,arg>0?cyc[arg-1]:-1,argr);
  }
  int cs[]={1,2,3,5,10,25,125};
  for(int ci=0;ci<7;ci++){int c=cs[ci]; long same=0,tot=0; for(long n=1;n+c<N;n++){ if(n%5==0||(n+c)%5==0) continue; tot++; if(cls[n]==cls[n+c]) same++; }
    printf("shift c=%3d  P(same class)=%.4f\n",c,(double)same/tot);} 
  return 0;
}
