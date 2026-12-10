/* CRAFTSMAN T036: carry-obstruction test for record synchronous windows (Skeptic T035 §4).
   Same pair criterion as scholar_T032_syncruns.c: (n,n+1) meet simultaneously with equal odd counts.
   For every record window [s,s+H) prints: s, H, K (common meeting time, = max over pairs), m, z,
   v2(s-c) for c=0..3, and the max 2-adic valuation among s-4..s+H-1 with its offset. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int v2(uint64_t x){ if(!x) return 64; return __builtin_ctzll(x); }
static int sync_pair(uint64_t a,int*Kout){
  unsigned __int128 x=a,y=a+1; int ox=0,oy=0;
  for(int k=0;k<5000;k++){
    if(x==y){*Kout=k; return ox==oy;}
    if(x<=2&&y<=2) return 0;
    if(x&1){x=(3*x+1)/2;ox++;} else x/=2;
    if(y&1){y=(3*y+1)/2;oy++;} else y/=2;
  }
  return 0;
}
int main(int argc,char**argv){
  uint64_t X=atoll(argv[1]); long run=0,best=0; int Kmax=0;
  int Kbuf_dummy;
  for(uint64_t n=3;n<X;n++){
    int K; if(sync_pair(n,&K)){ if(run==0) Kmax=K; else if(K>Kmax) Kmax=K; run++;
      if(run>best){best=run; uint64_t s=n-run+1; long H=best+1;
        /* common z,m at time Kmax */
        unsigned __int128 x=s; int m=0; for(int k=0;k<Kmax;k++){ if(x&1){x=(3*x+1)/2;m++;} else x/=2; }
        int vmax=-1,off=0; for(int64_t c=-4;c<H;c++){int v=v2(s+c); if(v>vmax){vmax=v;off=(int)c;}}
        if(H>=8) printf("%llu %ld K=%d m=%d z=%llu v2(s,s-1,s-2,s-3)=%d,%d,%d,%d maxv2=%d@%+d log2H=%.2f\n",
          (unsigned long long)s,H,Kmax,m,(unsigned long long)x,v2(s),v2(s-1),v2(s-2),v2(s-3),vmax,off,__builtin_log2(H));
        fflush(stdout);} }
    else run=0;
  }
  return 0;
}
