/* CRAFTSMAN T017: simulated annealing for min #collinear triples T over
   mode 0: all 2-regular n x n 0/1 matrices (switch moves)
   mode 1: "+" class (both orthogonal mirrors; n even, m=n/2; quadrant = permutation sigma of [m]; transposition moves)
   T counts sum over lines C(k,3) on the full board (axis lines contribute 0 in both modes).
   Output: best T found per restart, and for the overall best: each line with k>=3 points:
     direction (a,b) primitive, h=max(|a|,|b|), L = #grid points of the line inside the board, k, through-centre flag.
   Usage: minT mode n restarts iters seed [dump]
*/
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
static int n, N2, *dirid, *cnt, *stamp, curstamp=1;
static int px[1024], py[1024], np_, act[1024];  /* current point list, active flags */
static unsigned long long rs=88172645463325252ULL;
static inline unsigned long long xr(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static inline double U(){ return (xr()>>11)*(1.0/9007199254740992.0); }
static int gcd(int a,int b){ if(a<0)a=-a; if(b<0)b=-b; while(b){int t=a%b;a=b;b=t;} return a; }
static void initdir(){ int W=2*n; dirid=malloc(sizeof(int)*W*W); cnt=calloc(W*W,sizeof(int)); stamp=calloc(W*W,sizeof(int));
  for(int dx=-n+1;dx<n;dx++)for(int dy=-n+1;dy<n;dy++){ int id=-1; if(dx||dy){ int g=gcd(dx,dy),a=dx/g,b=dy/g; if(a<0||(a==0&&b<0)){a=-a;b=-b;} id=a*W+(b+n);} dirid[(dx+n)*W+(dy+n)]=id; } }
/* t(x,y) = # pairs of current points (excluding index skip1,skip2 and the point itself) collinear with (x,y) */
static int tval(int x,int y,int s1,int s2){ int W=2*n; curstamp++; int t=0;
  for(int i=0;i<np_;i++){ if(i==s1||i==s2||!act[i]) continue; int dx=px[i]-x,dy=py[i]-y; if(!dx&&!dy) continue;
    int id=dirid[(dx+n)*W+(dy+n)]; if(stamp[id]!=curstamp){stamp[id]=curstamp;cnt[id]=0;} t+=cnt[id]++; }
  return t; }
static long totalT(){ long s=0; for(int i=0;i<np_;i++) s+=tval(px[i],py[i],i,-1); return s/3; }
static void allact(){ for(int i=0;i<np_;i++) act[i]=1; }
/* mode 0 state */
static int rowc[512][2];
static int has(int r,int c){ return rowc[r][0]==c||rowc[r][1]==c; }
/* mode 1 state */
static int sig[512], m;
static void build1(){ np_=0; for(int x=0;x<m;x++){ int y=sig[x]; int X[2]={x,n-1-x},Y[2]={y,n-1-y}; for(int a=0;a<2;a++)for(int b=0;b<2;b++){px[np_]=X[a];py[np_]=Y[b];np_++;} } }
static void build0(){ np_=0; for(int r=0;r<n;r++)for(int j=0;j<2;j++){ px[np_]=rowc[r][j]; py[np_]=r; np_++; } }
static int bestx[1024],besty[1024],bestnp; static long bestT=1L<<40;
int main(int argc,char**argv){ int mode=atoi(argv[1]); n=atoi(argv[2]); int R=atoi(argv[3]); long IT=atol(argv[4]); rs^=(unsigned long long)atol(argv[5])*0x9E3779B97F4A7C15ULL; int dump=argc>6?atoi(argv[6]):1;
  initdir(); m=n/2;
  printf("mode=%d n=%d restarts=%d iters=%ld : per-restart best T =",mode,n,R,IT);
  for(int r=0;r<R;r++){
    if(mode==0){ /* random 2-regular via permutation pair + repair by switches is complex; start from circulant then randomize by many switches */
      for(int i=0;i<n;i++){ rowc[i][0]=i; rowc[i][1]=(i+1)%n; }
      for(long k=0;k<50L*n*n;k++){ int r1=xr()%n,r2=xr()%n; if(r1==r2) continue; int i=xr()&1,j=xr()&1; int c1=rowc[r1][i],c2=rowc[r2][j];
        if(c1==c2||has(r1,c2)||has(r2,c1)) continue; rowc[r1][i]=c2; rowc[r2][j]=c1; }
      build0(); allact();
    } else { for(int i=0;i<m;i++) sig[i]=i; for(int i=m-1;i>0;i--){int j=xr()%(i+1),t=sig[i];sig[i]=sig[j];sig[j]=t;} build1(); allact(); }
    long T=totalT(), best=T; double T0=argc>7?atof(argv[7]):(mode?6.0:3.0), T1=argc>8?atof(argv[8]):0.15;
    for(long s=0;s<IT && best>0;s++){ double temp=T0*pow(T1/T0,(double)s/IT);
      if(mode==0){
        int r1=xr()%n,r2=xr()%n; if(r1==r2) continue; int i=xr()&1,j=xr()&1; int c1=rowc[r1][i],c2=rowc[r2][j];
        if(c1==c2||has(r1,c2)||has(r2,c1)) continue;
        int i1=2*r1+i,i2=2*r2+j; /* indices in point list */
        long d=-tval(px[i1],py[i1],i1,-1)-tval(px[i2],py[i2],i1,i2); /* remove p1, then p2 */
        /* add q1=(c2,r1) with p1,p2 absent */
        d+=tval(c2,r1,i1,i2);
        /* add q2=(c1,r2) with q1 present: put q1 in slot i1 temporarily */
        px[i1]=c2; d+=tval(c1,r2,i2,-1);
        if(d<=0||U()<exp(-d/temp)){ px[i2]=c1; rowc[r1][i]=c2; rowc[r2][j]=c1; T+=d; if(T<best){best=T;} }
        else { px[i1]=c1; }
      } else {
        int a=xr()%m,b=xr()%m; if(a==b) continue;
        long d=0; int sl[8]; for(int u=0;u<4;u++){sl[u]=4*a+u; sl[4+u]=4*b+u;}
        for(int u=0;u<8;u++){ d-=tval(px[sl[u]],py[sl[u]],sl[u],-1); act[sl[u]]=0; }
        int t=sig[a];sig[a]=sig[b];sig[b]=t; build1();
        for(int u=0;u<8;u++){ d+=tval(px[sl[u]],py[sl[u]],sl[u],-1); act[sl[u]]=1; }
        if(d<=0||U()<exp(-d/temp)){ T+=d; if(T<best)best=T; } else { t=sig[a];sig[a]=sig[b];sig[b]=t; build1(); }
      }
      if(T==best && T<bestT){ bestT=T; bestnp=np_; memcpy(bestx,px,sizeof(int)*np_); memcpy(besty,py,sizeof(int)*np_); }
    }
    if(totalT()!=T){printf(" [DRIFT %ld vs %ld]",T,totalT());} printf(" %ld",best); fflush(stdout);
  }
  printf("\n  overall best T=%ld (recheck)", bestT);
  np_=bestnp; memcpy(px,bestx,sizeof(int)*np_); memcpy(py,besty,sizeof(int)*np_); allact(); printf(" = %ld\n", totalT());
  if(dump){ /* list rich lines */
    int W=2*n; char *seen=calloc((size_t)np_*np_,1);
    for(int i=0;i<np_;i++)for(int j=i+1;j<np_;j++){ if(seen[i*np_+j]) continue; int dx=px[j]-px[i],dy=py[j]-py[i];
      int g=gcd(dx,dy),a=dx/g,b=dy/g; if(a<0||(a==0&&b<0)){a=-a;b=-b;}
      int on[1024],k=0; for(int l=0;l<np_;l++){ long cr=(long)(px[l]-px[i])*b-(long)(py[l]-py[i])*a; if(cr==0) on[k++]=l; }
      for(int u=0;u<k;u++)for(int v=u+1;v<k;v++){int p=on[u],q=on[v]; if(p>q){int t=p;p=q;q=t;} seen[p*np_+q]=1;}
      if(k>=3){ /* grid length of the line */
        int L=0; for(int t=-2*n;t<=2*n;t++){ int x=px[i]+t*a,y=py[i]+t*b; if(x>=0&&x<n&&y>=0&&y<n) L++; }
        /* through centre ((n-1)/2,(n-1)/2): cross((2x-n+1),(2y-n+1)) with (a,b) */
        long cc=(long)(2*px[i]-n+1)*b-(long)(2*py[i]-n+1)*a;
        int h=abs(a)>abs(b)?abs(a):abs(b);
        printf("  LINE dir=(%d,%d) h=%d L=%d k=%d centre=%d pts:",a,b,h,L,k,cc==0);
        for(int u=0;u<k;u++) printf(" (%d,%d)",px[on[u]],py[on[u]]); printf("\n"); }
    }
    printf("  CONFIG"); for(int i=0;i<np_;i++) printf(" %d,%d",px[i],py[i]); printf("\n");
  }
  return 0; }
