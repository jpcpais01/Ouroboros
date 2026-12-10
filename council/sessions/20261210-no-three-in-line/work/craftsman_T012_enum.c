// CRAFTSMAN T012: fast exhaustive enumerator of labeled 2n no-three-in-line configurations.
// Bitmask rows, incremental line blocking, column-feasibility pruning, OpenMP over first-row pairs.
// Output: binary file, each solution = n pairs (x1,x2) as bytes, row order. Usage: ./enum n out.bin
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
#define MAXN 24
typedef struct { uint32_t blk[MAXN]; uint8_t colc[MAXN]; uint8_t px[2*MAXN], py[2*MAXN]; int np; } St;
static int n; static uint32_t FULL;
static FILE*out; static long long total=0;
static inline int gcd(int a,int b){ if(a<0)a=-a; if(b<0)b=-b; while(b){int t=a%b;a=b;b=t;} return a; }
static inline void place(St*s,int x,int y){
  for(int i=0;i<s->np;i++){ int dx=x-s->px[i], dy=y-s->py[i]; if(dy==0) continue;
    int g=gcd(dx,dy); int sx=dx/g, sy=dy/g; int xx=x+sx, yy=y+sy;
    while(yy<n && xx>=0 && xx<n){ s->blk[yy]|=1u<<xx; xx+=sx; yy+=sy; } }
  s->px[s->np]=x; s->py[s->np]=y; s->np++; s->colc[x]++;
}
static int feasible(St*s,int y){
  int r=n-y; uint32_t full=0, half=0; // full: cols with 2; need[x]=2-colc
  for(int x=0;x<n;x++){ if(s->colc[x]>=2) full|=1u<<x; else if(2-s->colc[x]>r) return 0; }
  int cnt[MAXN]={0};
  for(int yy=y;yy<n;yy++){ uint32_t av=FULL & ~s->blk[yy] & ~full; if(__builtin_popcount(av)<2) return 0;
    for(uint32_t a=av;a;a&=a-1) cnt[__builtin_ctz(a)]++; }
  for(int x=0;x<n;x++) if(s->colc[x]<2 && cnt[x]<2-s->colc[x]) return 0;
  return 1;
}
static void rec(St*s,int y,long long*loc,uint8_t*buf,int*bn){
  if(y==n){ (*loc)++; 
    uint8_t sol[2*MAXN]; for(int i=0;i<2*n;i++) sol[i]=s->px[i];
    #pragma omp critical
    { fwrite(sol,1,2*n,out); }
    return; }
  if(!feasible(s,y)) return;
  uint32_t full=0; for(int x=0;x<n;x++) if(s->colc[x]>=2) full|=1u<<x;
  uint32_t av=FULL & ~s->blk[y] & ~full;
  for(uint32_t a=av;a;a&=a-1){ int x1=__builtin_ctz(a);
    St s1=*s; place(&s1,x1,y);
    for(uint32_t b=a&(a-1);b;b&=b-1){ int x2=__builtin_ctz(b);
      St s2=s1; place(&s2,x2,y); rec(&s2,y+1,loc,buf,bn); } }
}
int main(int argc,char**argv){ n=atoi(argv[1]); out=fopen(argv[2],"wb"); FULL=(n==32)?0xffffffffu:((1u<<n)-1);
  // parallelize over (row0 pair, row1 pair)
  int P=n*(n-1)/2; int pa[MAXN*MAXN][2]; int k=0; for(int a=0;a<n;a++) for(int b=a+1;b<n;b++){pa[k][0]=a;pa[k][1]=b;k++;}
  long long tot=0;
  #pragma omp parallel for schedule(dynamic,1) reduction(+:tot)
  for(int t=0;t<P*P;t++){ int i=t/P,j=t%P; St s; memset(&s,0,sizeof s);
    place(&s,pa[i][0],0); place(&s,pa[i][1],0);
    if(s.colc[pa[j][0]]>=2||s.colc[pa[j][1]]>=2) continue;
    if((s.blk[1]>>pa[j][0])&1) continue; if((s.blk[1]>>pa[j][1])&1) continue;
    place(&s,pa[j][0],1); place(&s,pa[j][1],1);
    long long loc=0; rec(&s,2,&loc,NULL,NULL); tot+=loc; }
  fclose(out); printf("n=%d total=%lld\n",n,tot); return 0; }
