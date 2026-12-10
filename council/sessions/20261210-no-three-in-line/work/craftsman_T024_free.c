/* CRAFTSMAN T024: free cells of no-three-in-line sets (Architect's Extension-Deficit lemma X, kill test K1).
   cover[c] = number of pairs {p,q} of A whose line (any slope, rows/columns included) passes through cell c.
   For A no-three: cell u notin A is FREE (A+u still no-three) iff cover[u]==0.
   Modes:
     ./free count n            < points "x y" per line : prints |A|, #collinear triples, |E(A)|, 2n-|A|, surplus
     ./free sa n m iters seed T0 T1 [restarts]  : grow a no-three set to size m by swap-SA (maximize free count),
                                     then anneal at size m maximizing F=|E(A)|; prints best surplus F-(2n-m), dumps best A */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int n, *cover, *inA, *fidx, *flist, nf, *ax, *ay, na, *aidx;
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double urand(){ return (rnd()>>11)*(1.0/9007199254740992.0); }
static int gcd(int a,int b){ if(a<0)a=-a; if(b<0)b=-b; while(b){int t=a%b;a=b;b=t;} return a; }
static inline void fadd(int c){ if(fidx[c]<0){ fidx[c]=nf; flist[nf++]=c; } }
static inline void fdel(int c){ int i=fidx[c]; if(i>=0){ int l=flist[--nf]; flist[i]=l; fidx[l]=i; fidx[c]=-1; } }
/* walk the line through (x0,y0),(x1,y1); add d to cover of every other cell on it */
static void walk(int x0,int y0,int x1,int y1,int d){
  int dx=x1-x0, dy=y1-y0, g=gcd(dx,dy); dx/=g; dy/=g;
  long tlo=-100000, thi=100000;
  if(dx>0){ long lo=(-x0+dx-1)/dx; /* ceil(-x0/dx) */ lo = -( x0/dx ); long hi=(n-1-x0)/dx; if(lo>tlo)tlo=lo; if(hi<thi)thi=hi; }
  else if(dx<0){ int e=-dx; long lo=-((n-1-x0)/e), hi=x0/e; if(lo>tlo)tlo=lo; if(hi<thi)thi=hi; }
  if(dy>0){ long lo=-(y0/dy), hi=(n-1-y0)/dy; if(lo>tlo)tlo=lo; if(hi<thi)thi=hi; }
  else if(dy<0){ int e=-dy; long lo=-((n-1-y0)/e), hi=y0/e; if(lo>tlo)tlo=lo; if(hi<thi)thi=hi; }
  for(long t=tlo;t<=thi;t++){ if(t==0||t==g) continue; int c=(int)((y0+t*dy)*n+(x0+t*dx));
    int old=cover[c]; cover[c]+=d;
    if(!inA[c]){ if(old==0&&cover[c]>0) fdel(c); else if(old>0&&cover[c]==0) fadd(c); } }
}
static void addpt(int c){ int x=c%n,y=c/n; for(int i=0;i<na;i++) walk(x,y,ax[i],ay[i],+1);
  fdel(c); inA[c]=1; aidx[c]=na; ax[na]=x; ay[na]=y; na++; }
static void delpt(int c){ int i=aidx[c]; na--; ax[i]=ax[na]; ay[i]=ay[na]; aidx[ay[i]*n+ax[i]]=i; aidx[c]=-1; inA[c]=0;
  int x=c%n,y=c/n; for(int j=0;j<na;j++) walk(x,y,ax[j],ay[j],-1); if(cover[c]==0) fadd(c); }
static void init(int N){ n=N; int M=n*n; cover=calloc(M,sizeof(int)); inA=calloc(M,sizeof(int)); fidx=malloc(M*sizeof(int));
  flist=malloc(M*sizeof(int)); aidx=malloc(M*sizeof(int)); ax=malloc(2*n*sizeof(int)+8); ay=malloc(2*n*sizeof(int)+8); na=0; nf=0;
  for(int c=0;c<M;c++){ fidx[c]=-1; aidx[c]=-1; fadd(c);} }
int main(int argc,char**argv){
  if(!strcmp(argv[1],"count")){
    init(atoi(argv[2])); int x,y; long trip=0;
    while(scanf("%d %d",&x,&y)==2){ int c=y*n+x; if(inA[c]) continue; trip+=cover[c]; addpt(c); }
    printf("n=%d |A|=%d triples=%ld free=%d deficit=%d surplus=%d\n",n,na,trip,nf,2*n-na,nf-(2*n-na));
    return 0; }
  if(!strcmp(argv[1],"del")){ /* targeted deletion: S (2n set) on stdin; choose K, |K|=k, maximizing free(S\\K) */
    init(atoi(argv[2])); int k=atoi(argv[3]); long iters=atol(argv[4]); rs^=(unsigned long long)atol(argv[5])*0x9E3779B97F4A7C15ULL; rnd();
    double T0=atof(argv[6]),T1=atof(argv[7]); int x,y,m=0, *S=malloc(4*n*sizeof(int)), *inK=calloc(n*n,sizeof(int)), *K=malloc(4*n*sizeof(int));
    while(scanf("%d %d",&x,&y)==2){ S[m++]=y*n+x; addpt(y*n+x); }
    for(int i=0;i<k;){ int c=S[rnd()%m]; if(inK[c]) continue; inK[c]=1; K[i++]=c; delpt(c); }
    int best=nf, *bK=malloc(4*n*sizeof(int)); memcpy(bK,K,k*sizeof(int));
    for(long it=0;it<iters;it++){ double T=T0*pow(T1/T0,(double)it/iters);
      int i=rnd()%k, d=K[i], c; do{ c=S[rnd()%m]; }while(inK[c]);
      int F0=nf; addpt(d); delpt(c); int dF=nf-F0;
      if(dF>=0||urand()<exp(dF/T)){ inK[d]=0; inK[c]=1; K[i]=c; if(nf>best){ best=nf; memcpy(bK,K,k*sizeof(int)); } }
      else { addpt(c); delpt(d); } }
    printf("n=%d k=%d best free=%d surplus=%d\n",n,k,best,best-k);
    printf("bestK:"); for(int j=0;j<k;j++) printf(" %d,%d",bK[j]%n,bK[j]/n); printf("\n"); return 0; }
  /* sa */
  init(atoi(argv[2])); int m=atoi(argv[3]); long iters=atol(argv[4]); rs^=(unsigned long long)atol(argv[5])*0x9E3779B97F4A7C15ULL; rnd();
  double T0=atof(argv[6]),T1=atof(argv[7]); int k=2*n-m;
  /* growth: add random free cells; when none, do swaps biased to increase F */
  long steps=0, maxgrow=iters*4;
  while(na<m && steps<maxgrow){
    if(nf>0){ addpt(flist[rnd()%nf]); continue; }
    /* swap: remove random point, add random free cell different from it; accept if F doesn't drop too much */
    int c=ay[rnd()%na]*n; c+= ax[aidx[c]>=0?0:0]; /* placeholder */
    int i=rnd()%na; c=ay[i]*n+ax[i]; delpt(c);
    int u; do{ u=flist[rnd()%nf]; }while(u==c && nf>1);
    if(u==c){ addpt(c); steps++; continue; }
    int F0=nf; addpt(u); /* compare to state before? simple: accept if nf>=0 always (random walk on plateau) */
    (void)F0; steps++;
  }
  if(na<m){ printf("n=%d m=%d growth FAILED: reached %d after %ld swaps\n",n,m,na,steps); return 0; }
  printf("n=%d m=%d k=%d grown after %ld swaps; free now %d\n",n,m,k,steps,nf); fflush(stdout);
  int best=nf, *bestA=malloc(m*sizeof(int)); for(int i=0;i<na;i++) bestA[i]=ay[i]*n+ax[i];
  for(long it=0;it<iters;it++){
    double T=T0*pow(T1/T0,(double)it/iters);
    int i=rnd()%na, c=ay[i]*n+ax[i]; int F0=nf; delpt(c);
    int u; if(nf<=1){ addpt(c); continue; } do{ u=flist[rnd()%nf]; }while(u==c);
    addpt(u); int dF=nf-F0;
    if(dF>=0 || urand()<exp(dF/T)){ if(nf>best){ best=nf; for(int j=0;j<na;j++) bestA[j]=ay[j]*n+ax[j]; } }
    else { delpt(u); addpt(c); }
  }
  printf("n=%d m=%d k=%d best free=%d surplus=%d (final free %d)\n",n,m,k,best,best-k,nf);
  printf("bestA:"); for(int j=0;j<m;j++) printf(" %d,%d",bestA[j]%n,bestA[j]/n); printf("\n");
  return 0;
}
