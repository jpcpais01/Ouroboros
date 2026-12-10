// CRAFTSMAN T012: simulated annealing on 2-regular n x n matrices for objective K*T(S) + mu*I(S)
// (T = non-axis collinear triples, I = sum over non-axis pairs of (L-2)). mu=0: find a 2n no-three-in-line
// configuration; mu>0: find one with small I. Appends every T=0 configuration reached at the end of a run.
// Usage: ./solfind n mu runs sweeps seed out.bin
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
static unsigned long long rs=88172645463325252ULL; static inline unsigned long long xr(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static double urand(){ return (xr()>>11)*(1.0/9007199254740992.0); }
static inline int col3(int ax,int ay,int bx,int by,int cx,int cy){ return (long)(bx-ax)*(cy-ay)==(long)(by-ay)*(cx-ax); }
// triples through point (x,y) with two other points (excluding indices e1,e2), non-axis
static int tri_at(int x,int y,int e1,int e2){ int t=0; for(int j=0;j<2*n;j++){ if(j==e1||j==e2) continue; for(int k=j+1;k<2*n;k++){ if(k==e1||k==e2) continue;
  if(col3(x,y,px[j],py[j],px[k],py[k])){ if((py[j]==y&&py[k]==y)||(px[j]==x&&px[k]==x)) continue; t++; } } } return t; }
static long allT(){ long t=0; for(int i=0;i<2*n;i++) for(int j=i+1;j<2*n;j++) for(int k=j+1;k<2*n;k++) if(col3(px[i],py[i],px[j],py[j],px[k],py[k]) && !(py[i]==py[j]&&py[j]==py[k]) && !(px[i]==px[j]&&px[j]==px[k])) t++; return t; }
static long allI(){ long s=0; for(int i=0;i<2*n;i++) for(int j=i+1;j<2*n;j++) s+=WW(px[i],py[i],px[j],py[j]); return s; }
int main(int argc,char**argv){ n=atoi(argv[1]); double mu=atof(argv[2]); int runs=atoi(argv[3]); long sweeps=atol(argv[4]); rs^=atoll(argv[5])*2654435761ULL; FILE*out=fopen(argv[6],"ab");
  W=malloc(sizeof(int)*n*n*n*n);
  for(int a=0;a<n;a++)for(int b=0;b<n;b++)for(int c=0;c<n;c++)for(int d=0;d<n;d++){ int dx=c-a,dy=d-b; WW(a,b,c,d)=(dx==0||dy==0)?0:Lline(a,b,dx,dy)-2; }
  double K=1.0; int found=0;
  for(int r=0;r<runs;r++){
    memset(occ,0,sizeof occ);
    // random start: random permutation pair
    int pa[MAXN],pb[MAXN]; for(int i=0;i<n;i++){pa[i]=i;} for(int i=n-1;i>0;i--){int j=xr()%(i+1);int t=pa[i];pa[i]=pa[j];pa[j]=t;}
    for(int y=0;y<n;y++){ int a=pa[y], b=pa[(y+1)%n]; px[2*y]=a;py[2*y]=y;px[2*y+1]=b;py[2*y+1]=y; occ[a][y]=1; occ[b][y]=1; }
    double T0=2.0, T1=0.05; long steps=sweeps*n*n; long curT=allT();
    for(long s=0;s<steps && !(curT==0 && mu==0);s++){ double Tm=T0*pow(T1/T0,(double)s/steps);
      int i=xr()%(2*n), j=xr()%(2*n); int x1=px[i],y1=py[i],x2=px[j],y2=py[j];
      if(x1==x2||y1==y2||occ[x2][y1]||occ[x1][y2]) continue;
      // delta T: remove i,j then add at new spots
      long before = tri_at(x1,y1,i,j)+tri_at(x2,y2,i,j); // triples containing exactly one of i,j (others)
      // triples containing both i and j:
      long bothb=0, botha=0; for(int k=0;k<2*n;k++){ if(k==i||k==j) continue; if(col3(x1,y1,x2,y2,px[k],py[k]) && !(px[k]==x1&&x1==x2) ) bothb++; if(col3(x2,y1,x1,y2,px[k],py[k])) botha++; }
      long after = tri_at(x2,y1,i,j)+tri_at(x1,y2,i,j);
      long dT = (after+botha)-(before+bothb);
      double d = K*dT;
      if(mu>0){ long dI=0; for(int k=0;k<2*n;k++){ if(k==i||k==j) continue; dI+=WW(x2,y1,px[k],py[k])-WW(x1,y1,px[k],py[k]); dI+=WW(x1,y2,px[k],py[k])-WW(x2,y2,px[k],py[k]); } dI+=WW(x2,y1,x1,y2)-WW(x1,y1,x2,y2); d+=mu*dI; }
      if(d<=0 || urand()<exp(-d/Tm)){ occ[x1][y1]=0;occ[x2][y2]=0;occ[x2][y1]=1;occ[x1][y2]=1; px[i]=x2; px[j]=x1; curT+=dT; } }
    long T=allT(); if(T!=curT) fprintf(stderr,"MISMATCH curT=%ld T=%ld\n",curT,T);
    if(T==0){ found++; for(int y=0;y<n;y++){ int a=-1,b=-1; for(int k=0;k<2*n;k++) if(py[k]==y){ if(a<0)a=px[k]; else b=px[k]; } unsigned char c[2]={a<b?a:b,a<b?b:a}; fwrite(c,1,2,out);} 
      fprintf(stderr,"run %d: T=0 I=%ld\n",r,allI()); }
  }
  fclose(out); printf("n=%d mu=%.3f runs=%d found=%d\n",n,mu,runs,found); return 0; }
