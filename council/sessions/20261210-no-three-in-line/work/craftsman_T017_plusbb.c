/* CRAFTSMAN T017: exact branch-and-bound for min T over the "+" class (n=2m even).
   Partial T (triples among placed points) only grows, so prune at partial T >= bound.
   Usage: plusbb n bound  -> reports min T found below bound (or "none < bound" = bound is a proven lower bound),
   and number of nodes. Columns x are placed centre-first (x=m-1..0); OpenMP over the first two levels. */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <omp.h>
static int n,m,W,*dirid; static long bound;
typedef struct { int px[512],py[512],np,used[256],cnt[1<<16],stamp[1<<16],cs; long nodes,best; int bsig[256],sig[256]; } St;
static int gcd(int a,int b){ if(a<0)a=-a; if(b<0)b=-b; while(b){int t=a%b;a=b;b=t;} return a; }
static int tval(St*s,int x,int y){ s->cs++; int t=0; for(int i=0;i<s->np;i++){ int dx=s->px[i]-x,dy=s->py[i]-y; int id=dirid[(dx+n)*W+(dy+n)];
  if(s->stamp[id]!=s->cs){s->stamp[id]=s->cs;s->cnt[id]=0;} t+=s->cnt[id]++; } return t; }
static long add(St*s,int x,int y){ long d=0; int X[2]={x,n-1-x},Y[2]={y,n-1-y}; for(int a=0;a<2;a++)for(int b=0;b<2;b++){ d+=tval(s,X[a],Y[b]); s->px[s->np]=X[a]; s->py[s->np]=Y[b]; s->np++; } return d; }
static long gbest; static int countmode; static long nsol;
static void rec(St*s,int lev,long T){ s->nodes++; if(T>=s->best) return;
  if(lev==m){ if(countmode){
    #pragma omp critical
    { nsol++; printf("SIG T=%ld:",T); for(int i=0;i<m;i++) printf(" %d",s->sig[i]); printf("\n"); fflush(stdout); }
    return; } s->best=T; memcpy(s->bsig,s->sig,sizeof(int)*m);
    #pragma omp critical
    { if(T<gbest) gbest=T; }
    return; }
  int x=m-1-lev;
  for(int v=0;v<m;v++) if(!s->used[v]){ long d=add(s,x,v); if(T+d<s->best){ s->used[v]=1; s->sig[x]=v; rec(s,lev+1,T+d); s->used[v]=0; } s->np-=4;
    if(!countmode && s->best>gbest) s->best=gbest; }
}
int main(int c,char**v){ n=atoi(v[1]); m=n/2; bound=atol(v[2]); countmode=c>3?atoi(v[3]):0; W=2*n; if(W*W>(1<<16)){fprintf(stderr,"n too big\n");return 1;}
  dirid=malloc(sizeof(int)*W*W);
  for(int dx=-n+1;dx<n;dx++)for(int dy=-n+1;dy<n;dy++){ int id=0; if(dx||dy){ int g=gcd(dx,dy),a=dx/g,b=dy/g; if(a<0||(a==0&&b<0)){a=-a;b=-b;} id=a*W+(b+n);} dirid[(dx+n)*W+(dy+n)]=id; }
  gbest=bound; long nodes=0; int bs[256]; long bT=bound;
  /* first two levels: x=m-1 gets v1, x=m-2 gets v2 (no symmetry breaking) */
  int jobs=0, J[65536][2]; for(int v1=0;v1<m;v1++) for(int v2=0;v2<m;v2++) if(v2!=v1){J[jobs][0]=v1;J[jobs][1]=v2;jobs++;}
  #pragma omp parallel for schedule(dynamic,1) reduction(+:nodes)
  for(int j=0;j<jobs;j++){ St*s=calloc(1,sizeof(St)); s->best=gbest; 
    long T=add(s,m-1,J[j][0]); s->used[J[j][0]]=1; s->sig[m-1]=J[j][0]; T+=add(s,m-2,J[j][1]); s->used[J[j][1]]=1; s->sig[m-2]=J[j][1];
    rec(s,2,T); nodes+=s->nodes;
    #pragma omp critical
    { if(s->best<bT){ bT=s->best; memcpy(bs,s->bsig,sizeof(int)*m);} }
    free(s); }
  if(countmode){ printf("n=%d: #sigma with T < %ld = %ld (exhaustive count) nodes=%ld\n",n,bound,nsol,nodes); return 0; }
  if(bT<bound){ printf("n=%d: min T = %ld (exact; below bound %ld) nodes=%ld sigma:",n,bT,bound,nodes); for(int i=0;i<m;i++)printf(" %d",bs[i]); printf("\n"); }
  else printf("n=%d: no sigma with T < %ld (exhaustive B&B) nodes=%ld\n",n,bound,nodes);
}
