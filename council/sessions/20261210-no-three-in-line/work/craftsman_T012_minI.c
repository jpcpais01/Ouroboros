// CRAFTSMAN T012: simulated annealing for the MINIMUM over all 2-regular n x n 0/1 matrices
// (two points per row and column, collinear triples allowed) of a pair functional
//   obj 0: I(S)   = sum over non-axis pairs of (L(pq)-2), L = #grid points on line pq
//   obj 1: Phi(S) = sum over non-axis pairs of (gcd(dx,dy)-1)
//   obj 2: Phi_2  = #non-axis pairs with p = q mod 2
// Also reports the number of collinear (non-axis) triples of the best set.
// Usage: ./minI n obj restarts sweeps seed
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXN 64
int n, obj; int *W; // W[(x1*n+y1)*n*n + x2*n+y2]
static int gcd(int a,int b){ if(a<0)a=-a; if(b<0)b=-b; while(b){int t=a%b;a=b;b=t;} return a; }
static int Lline(int x,int y,int dx,int dy){ int g=gcd(dx,dy); int sx=dx/g, sy=dy/g; int c=1;
  int xx=x+sx,yy=y+sy; while(xx>=0&&xx<n&&yy>=0&&yy<n){c++;xx+=sx;yy+=sy;}
  xx=x-sx;yy=y-sy; while(xx>=0&&xx<n&&yy>=0&&yy<n){c++;xx-=sx;yy-=sy;} return c; }
static int w(int x1,int y1,int x2,int y2){ int dx=x2-x1, dy=y2-y1; if(dx==0||dy==0) return 0;
  if(obj==0) return Lline(x1,y1,dx,dy)-2; if(obj==1) return gcd(dx,dy)-1; return (dx%2==0&&dy%2==0); }
#define WW(a,b,c,d) W[((a)*n+(b))*n*n+(c)*n+(d)]
int px[2*MAXN], py[2*MAXN];
static long total(){ long s=0; for(int i=0;i<2*n;i++) for(int j=i+1;j<2*n;j++) s+=WW(px[i],py[i],px[j],py[j]); return s; }
static long triples(){ long t=0; for(int i=0;i<2*n;i++) for(int j=i+1;j<2*n;j++) for(int k=j+1;k<2*n;k++){
  long d=(long)(px[j]-px[i])*(py[k]-py[i])-(long)(py[j]-py[i])*(px[k]-px[i]); if(d==0 && !(py[i]==py[j]&&py[j]==py[k]) && !(px[i]==px[j]&&px[j]==px[k])) t++; } return t; }
static double urand(){ return rand()/(RAND_MAX+1.0); }
int occ[MAXN][MAXN];
int main(int argc,char**argv){ n=atoi(argv[1]); obj=atoi(argv[2]); int R=atoi(argv[3]); long sweeps=atol(argv[4]); srand(atoi(argv[5]));
  W=malloc(sizeof(int)*n*n*n*n);
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)for(int d=0;d<n;d++) WW(a,b,c,d)=w(a,b,c,d);
  long best=1L<<60; int bx[2*MAXN],by[2*MAXN];
  for(int r=0;r<R;r++){
    memset(occ,0,sizeof occ);
    for(int y=0;y<n;y++){ px[2*y]=y; py[2*y]=y; px[2*y+1]=(y+1)%n; py[2*y+1]=y; occ[y][y]=1; occ[(y+1)%n][y]=1; }
    long cur=total(); double T0=n, T1=0.05; long steps=sweeps*n*n;
    for(long s=0;s<steps;s++){ double T=T0*pow(T1/T0,(double)s/steps);
      int i=rand()%(2*n), j=rand()%(2*n); int x1=px[i],y1=py[i],x2=px[j],y2=py[j];
      if(x1==x2||y1==y2) continue; if(occ[x2][y1]||occ[x1][y2]) continue;
      // move i:(x1,y1)->(x2,y1), j:(x2,y2)->(x1,y2)
      long d=0;
      for(int k=0;k<2*n;k++){ if(k==i||k==j) continue; d+=WW(x2,y1,px[k],py[k])-WW(x1,y1,px[k],py[k]); d+=WW(x1,y2,px[k],py[k])-WW(x2,y2,px[k],py[k]); }
      d+=WW(x2,y1,x1,y2)-WW(x1,y1,x2,y2);
      if(d<=0 || urand()<exp(-d/T)){ occ[x1][y1]=0;occ[x2][y2]=0;occ[x2][y1]=1;occ[x1][y2]=1; px[i]=x2; px[j]=x1; cur+=d;
        if(cur<best){ best=cur; memcpy(bx,px,sizeof px); memcpy(by,py,sizeof py);} } }
  }
  memcpy(px,bx,sizeof px); memcpy(py,by,sizeof py);
  printf("n=%d obj=%d min_found=%ld check=%ld triples_of_best=%ld\n",n,obj,best,total(),triples());
  printf("best:"); for(int y=0;y<n;y++){ int a=-1,b=-1; for(int k=0;k<2*n;k++) if(py[k]==y){ if(a<0)a=px[k]; else b=px[k]; } printf(" %d,%d",a<b?a:b,a<b?b:a);} printf("\n");
  return 0; }
