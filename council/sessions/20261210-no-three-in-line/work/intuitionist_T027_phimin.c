// INTUITIONIST T027: anneal min Phi(S) over 2-regular n x n 0/1 matrices.
// Phi(S) = sum over non-axis pairs of (gcd(dx,dy)-1)  (V-095's potential; betweenness count).
// Moves: switch (r1,c1),(r2,c2) -> (r1,c2),(r2,c1) when target cells empty. Keeps 2-regularity.
// env PERM=1: permutation matrices (one point per row/column) instead of 2-regular.
// usage: ./phimin n iters seed T0 [A]   (A>0: objective = #non-axis pairs with gcd>=A)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static int n; static int G[512][512]; // gcd table for |dx|,|dy| < n
static int M; static int px[1024], py[1024]; static unsigned char occ[256][256];
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static int gcd(int a,int b){ while(b){int t=a%b;a=b;b=t;} return a; }
static int A=0;
static inline int w(int i,int j){ int dx=abs(px[i]-px[j]), dy=abs(py[i]-py[j]); if(dx==0||dy==0) return 0; if(A>0) return G[dx][dy]>=A; return G[dx][dy]-1; }
static long contrib(int i,int skip){ long s=0; for(int j=0;j<M;j++) if(j!=i && j!=skip) s+=w(i,j); return s; }
int main(int argc,char**argv){
  n=atoi(argv[1]); long iters=atol(argv[2]); rs+=atoi(argv[3])*2654435761ULL; double T0=atof(argv[4]); if(argc>5) A=atoi(argv[5]);
  for(int a=0;a<n;a++) for(int b=0;b<n;b++) G[a][b]=gcd(a,b);
  // start: circulant x in {y, y+1 mod n}, then randomize by many switches at infinite T
  int m=0; int perm=getenv("PERM")!=NULL; for(int y=0;y<n;y++){ px[m]=y; py[m]=y; m++; if(!perm){ px[m]=(y+1)%n; py[m]=y; m++; } }
  M=m; for(int i=0;i<m;i++) occ[px[i]][py[i]]=1;
  long Phi=0; for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) Phi+=w(i,j);
  long best=Phi;
  for(long it=0; it<iters; it++){
    double T = (it < iters/10) ? 1e9 : T0*(1.0 - (double)(it-iters/10)/(iters*0.9)) + 1e-3;
    int i=rnd()%m, j=rnd()%m; if(py[i]==py[j]||px[i]==px[j]) continue;
    if(occ[px[j]][py[i]]||occ[px[i]][py[j]]) continue;
    long before=contrib(i,-1)+contrib(j,i);
    int xi=px[i], xj=px[j];
    occ[xi][py[i]]=0; occ[xj][py[j]]=0; px[i]=xj; px[j]=xi; occ[px[i]][py[i]]=1; occ[px[j]][py[j]]=1;
    long after=contrib(i,-1)+contrib(j,i);
    long dE=after-before;
    if(dE<=0 || exp(-dE/T) > (rnd()%1000000)/1e6){ Phi+=dE; if(Phi<best && it>=iters/10) best=Phi; }
    else { occ[px[i]][py[i]]=0; occ[px[j]][py[j]]=0; px[i]=xi; px[j]=xj; occ[xi][py[i]]=1; occ[xj][py[j]]=1; }
    if(it==iters/10-1) best=Phi; // record a random sample value
    if(it==iters/10-1) printf("random_sample_Phi %ld\n", Phi);
  }
  // verify
  long chk=0; for(int i=0;i<m;i++) for(int j=i+1;j<m;j++) chk+=w(i,j);
  printf("n %d final %ld check %ld best %ld\n", n, Phi, chk, best);
  if(getenv("DUMP")){ FILE*f=fopen(getenv("DUMP"),"w"); for(int i=0;i<m;i++) fprintf(f,"%d %d\n",px[i],py[i]); fclose(f);}
  return 0;
}
