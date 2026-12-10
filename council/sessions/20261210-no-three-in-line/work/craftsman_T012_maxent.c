// CRAFTSMAN T012: Metropolis sampler of the maximum-entropy 2-regular ensemble P(S) ~ exp(-lambda*I(S))
// over n x n 0/1 matrices with two 1s per row and column (switch moves; uniform when lambda=0).
// Also tracks T(S) = number of non-axis collinear triples. Output: binary samples (row pairs, bytes).
// Usage: ./maxent n lambda nsamples thin_sweeps seed out.bin   (prints mean I, mean T, P(T=0))
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define MAXN 64
int n; int *W;
static int gcd(int a,int b){ if(a<0)a=-a; if(b<0)b=-b; while(b){int t=a%b;a=b;b=t;} return a; }
static int Lline(int x,int y,int dx,int dy){ int g=gcd(dx,dy); int sx=dx/g, sy=dy/g; int c=1;
  int xx=x+sx,yy=y+sy; while(xx>=0&&xx<n&&yy>=0&&yy<n){c++;xx+=sx;yy+=sy;}
  xx=x-sx;yy=y-sy; while(xx>=0&&xx<n&&yy>=0&&yy<n){c++;xx-=sx;yy-=sy;} return c; }
#define WW(a,b,c,d) W[((a)*n+(b))*n*n+(c)*n+(d)]
int px[2*MAXN], py[2*MAXN], occ[MAXN][MAXN];
static long total(){ long s=0; for(int i=0;i<2*n;i++) for(int j=i+1;j<2*n;j++) s+=WW(px[i],py[i],px[j],py[j]); return s; }
static long triples(){ long t=0; for(int i=0;i<2*n;i++) for(int j=i+1;j<2*n;j++) for(int k=j+1;k<2*n;k++){
  long d=(long)(px[j]-px[i])*(py[k]-py[i])-(long)(py[j]-py[i])*(px[k]-px[i]); if(d==0 && !(py[i]==py[j]&&py[j]==py[k]) && !(px[i]==px[j]&&px[j]==px[k])) t++; } return t; }
static unsigned long long rs=88172645463325252ULL; static inline unsigned long long xr(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static double urand(){ return (xr()>>11)*(1.0/9007199254740992.0); }
int main(int argc,char**argv){ n=atoi(argv[1]); double lam=atof(argv[2]); long NS=atol(argv[3]); long thin=atol(argv[4]); rs^=atoll(argv[5])*2654435761ULL; FILE*out=fopen(argv[6],"wb");
  W=malloc(sizeof(int)*n*n*n*n);
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)for(int d=0;d<n;d++){ int dx=c-a,dy=d-b; WW(a,b,c,d)=(dx==0||dy==0)?0:Lline(a,b,dx,dy)-2; }
  for(int y=0;y<n;y++){ px[2*y]=y; py[2*y]=y; px[2*y+1]=(y+1)%n; py[2*y+1]=y; occ[y][y]=1; occ[(y+1)%n][y]=1; }
  long cur=total(); double sI=0,sT=0,z0=0;
  long burn=200*n*n, step=thin*n*n;
  for(long s=0;s<burn+NS*step;s++){
    int i=xr()%(2*n), j=xr()%(2*n); int x1=px[i],y1=py[i],x2=px[j],y2=py[j];
    if(!(x1==x2||y1==y2||occ[x2][y1]||occ[x1][y2])){
      long d=0;
      for(int k=0;k<2*n;k++){ if(k==i||k==j) continue; d+=WW(x2,y1,px[k],py[k])-WW(x1,y1,px[k],py[k]); d+=WW(x1,y2,px[k],py[k])-WW(x2,y2,px[k],py[k]); }
      d+=WW(x2,y1,x1,y2)-WW(x1,y1,x2,y2);
      if(d<=0 || urand()<exp(-lam*d)){ occ[x1][y1]=0;occ[x2][y2]=0;occ[x2][y1]=1;occ[x1][y2]=1; px[i]=x2; px[j]=x1; cur+=d; } }
    if(s>=burn && (s-burn)%step==step-1){
      long T=triples(); sI+=cur; sT+=T; z0+=(T==0);
      for(int y=0;y<n;y++){ int a=-1,b=-1; for(int k=0;k<2*n;k++) if(py[k]==y){ if(a<0)a=px[k]; else b=px[k]; } unsigned char c[2]={a<b?a:b,a<b?b:a}; fwrite(c,1,2,out);} }
  }
  fclose(out); printf("n=%d lam=%.5f meanI=%.3f meanT=%.4f P(T=0)=%.5f\n",n,lam,sI/NS,sT/NS,z0/NS); return 0; }
