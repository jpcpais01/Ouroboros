// CRAFTSMAN T002: exhaustive count of 2n-point no-three-in-line configurations
// on the n x n grid (labeled, i.e. NOT up to symmetry). Row-by-row backtracking.
// Usage: ./count n [sym]   sym: 0 none, 1 = mirror x->n-1-x (ort1), 2 = half-turn (rot2)
// Also accumulates statistics: histogram of the pair-gap x2-x1 per row, and
// number of points on the main/anti diagonals.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#define MAXN 40
int n, sym;
int blk[MAXN][MAXN];       // blocked counters for cells (x,y)
int colc[MAXN];
int px[2*MAXN], py[2*MAXN], np_;
long long total=0;
long long gaphist[MAXN];
long long diaghist[5]; long long s2hist[4000]; long long s2sum=0;
static void markline(int ax,int ay,int bx,int by,int d){
  // mark all grid cells on line through a,b with row > by (by is current row, ay<=by)
  int dx=bx-ax, dy=by-ay;
  if(dy==0) return; // same row: horizontal, rows already capped at 2
  int g=dx<0?-dx:dx; int a=g,b=dy; while(b){int t=a%b;a=b;b=t;} g=a;
  int sx=dx/g, sy=dy/g;
  int x=bx+sx, y=by+sy;
  while(y<n && x>=0 && x<n){ blk[x][y]+=d; x+=sx; y+=sy; }
}
static void place(int x,int y){
  for(int i=0;i<np_;i++) markline(px[i],py[i],x,y,1);
  px[np_]=x; py[np_]=y; np_++; colc[x]++;
}
static void unplace(){
  np_--; int x=px[np_], y=py[np_]; colc[x]--;
  for(int i=0;i<np_;i++) markline(px[i],py[i],x,y,-1);
}
static int feasible(int y){ // rows y..n-1 remain
  int r=n-y;
  for(int x=0;x<n;x++) if(2-colc[x]>r) return 0;
  for(int yy=y; yy<n; yy++){ int c=0; for(int x=0;x<n;x++) if(colc[x]<2 && !blk[x][yy]) c++; if(c<2) return 0; }
  return 1;
}
static void record(){
  total++;
  int d=0;
  for(int i=0;i<np_;i++){ if(px[i]==py[i]) d++; if(px[i]+py[i]==n-1) d++; }
  diaghist[d]++;
  int s2=0; for(int i=0;i<np_;i++)for(int j=i+1;j<np_;j++){ if(px[i]==px[j]||py[i]==py[j]) continue; if(((px[i]-px[j])&1)==0 && ((py[i]-py[j])&1)==0) s2++; } s2hist[s2]++; s2sum+=s2;
  for(int i=0;i<np_;i+=2){ int g=px[i+1]-px[i]; if(g<0) g=-g; gaphist[g]++; }
}
static void rec(int y){
  if(y==n){ record(); return; }
  if(!feasible(y)) return;
  for(int x1=0;x1<n;x1++){ if(colc[x1]>=2||blk[x1][y]) continue;
    if(sym==1){ int x2=n-1-x1; if(x2<=x1) break; if(colc[x2]>=2||blk[x2][y]) continue;
      place(x1,y); if(!blk[x2][y]){ place(x2,y); rec(y+1); unplace(); } unplace(); continue; }
    place(x1,y);
    for(int x2=x1+1;x2<n;x2++){ if(colc[x2]>=2||blk[x2][y]) continue;
      place(x2,y); rec(y+1); unplace(); }
    unplace();
  }
}
int main(int argc,char**argv){ n=atoi(argv[1]); sym=argc>2?atoi(argv[2]):0;
  rec(0);
  printf("n=%d sym=%d total=%lld\n",n,sym,total);
  printf("diag/antidiag point count hist:"); for(int i=0;i<5;i++) printf(" %lld",diaghist[i]); printf("\n");
  printf("row-gap hist:"); for(int g=1;g<n;g++) printf(" %lld",gaphist[g]); printf("\n");
  printf("same-mod-2-class non-axis pairs: mean %.3f  min ",(double)s2sum/total); for(int i=0;i<4000;i++) if(s2hist[i]){printf("%d",i);break;} printf(" max "); for(int i=3999;i>=0;i--) if(s2hist[i]){printf("%d\n",i);break;}
  return 0; }
