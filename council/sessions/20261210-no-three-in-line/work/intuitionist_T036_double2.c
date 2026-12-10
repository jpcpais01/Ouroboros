// Doubled lattice S(a,c) = {(x, a x mod p)} U {(x, (a x + c) mod p)}, x=0..p-1, p prime, c!=0 (2-regular).
// W(a,c) = max gcd over non-axis WITHIN-half pairs (both halves), X(a,c) = max over non-axis CROSS pairs.
// Prints per a: lambda1(a) (sup norm), min_c X, min_c max(W,X); and overall minima.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int G[4000][4000];
int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int lam1(int p,int a){int best=p;for(int u=1;u<p&&u<best;u++){int v=(int)((long)a*u%p);if(p-v<v)v=p-v;int m=u>v?u:v;if(m<best)best=m;}return best;}
int main(int argc,char**argv){
  int p=atoi(argv[1]); int verbose=argc>2;
  for(int i=0;i<p;i++)for(int j=0;j<p;j++)G[i][j]=gcd(i,j);
  static int y1[4000],y2[4000];
  int bestAll=1<<30, bestA=-1,bestC=-1; int bestXgood=1<<30, agood=-1,cgood=-1;
  double s=sqrt((double)p);
  for(int a=2;a<p-1;a++){
    int L=lam1(p,a); int minX=1<<30, minAll=1<<30, cX=-1;
    for(int x=0;x<p;x++) y1[x]=(int)((long)a*x%p);
    // within half 1
    int W1=0; for(int x=0;x<p;x++)for(int z=x+1;z<p;z++){int dy=abs(y1[z]-y1[x]);int g=G[z-x][dy];if(g>W1)W1=g;}
    for(int c=1;c<p;c++){
      for(int x=0;x<p;x++) y2[x]=(int)(((long)a*x+c)%p);
      int W2=0; for(int x=0;x<p;x++)for(int z=x+1;z<p;z++){int dy=abs(y2[z]-y2[x]);int g=G[z-x][dy];if(g>W2)W2=g;}
      int X=0;
      for(int x=0;x<p;x++)for(int z=0;z<p;z++){ if(z==x)continue; int dy=abs(y2[z]-y1[x]); if(!dy)continue; int g=G[abs(z-x)][dy]; if(g>X)X=g; }
      int W=W1>W2?W1:W2; int A=W>X?W:X;
      if(X<minX){minX=X;cX=c;} if(A<minAll)minAll=A;
      if(A<bestAll){bestAll=A;bestA=a;bestC=c;}
      if(L*L>=p/2 && X<bestXgood){bestXgood=X;agood=a;cgood=c;}
    }
    if(verbose) printf("a=%d lambda1=%d W1=%d minc X=%d (c=%d) minc max(W,X)=%d\n",a,L,W1,minX,cX,minAll);
  }
  printf("p=%d sqrt=%.2f | min_{a,c} max(W,X)=%d at a=%d c=%d | min X over lambda1^2>=p/2 lattices = %d at a=%d c=%d (lambda1=%d)\n",
    p,s,bestAll,bestA,bestC,bestXgood,agood,cgood,lam1(p,agood));
  return 0;
}
