/* INTUITIONIST T013: simulated annealing on the folded mirror model (swap moves keep "each value twice").
   cost = number of degenerate row triples.  Reports, over R restarts of S sweeps each, the histogram of the
   minimum cost reached.  Purpose: is a solution at n=26 a fluctuation (n=24 also gets to cost 1 easily) or special?
   Usage: anneal n restarts steps seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int n,w[64];
static int deg(int a,int b,int c){ /* a<b<c */ long A=(long)w[a]*(c-b),B=(long)w[b]*(c-a),C=(long)w[c]*(b-a);
  return A==B+C||B==A+C||C==A+B; }
static int sdeg(int a,int b,int c){ int t; if(a>b){t=a;a=b;b=t;} if(b>c){t=b;b=c;c=t;} if(a>b){t=a;a=b;b=t;} return deg(a,b,c); }
static int rowcost(int y,int skip){ int s=0; for(int a=0;a<n;a++) if(a!=y&&a!=skip) for(int b=a+1;b<n;b++) if(b!=y&&b!=skip) s+=sdeg(a,b,y); return s; }
static int total(){ int s=0; for(int a=0;a<n;a++)for(int b=a+1;b<n;b++)for(int c=b+1;c<n;c++) s+=deg(a,b,c); return s; }
static double rnd(){ return rand()/(RAND_MAX+1.0); }
int main(int argc,char**argv){ n=atoi(argv[1]); int R=atoi(argv[2]); long S=atol(argv[3]); srand(atoi(argv[4]));
  int hist[200]={0};
  for(int r=0;r<R;r++){
    for(int y=0;y<n;y++) w[y]=2*(y/2)+1;
    for(int y=n-1;y>0;y--){ int z=rand()%(y+1); int t=w[y];w[y]=w[z];w[z]=t; }
    int cost=total(), best=cost; double T0=2.0,T1=0.05;
    for(long s=0;s<S && best>0;s++){ double T=T0*pow(T1/T0,(double)s/S);
      int a=rand()%n,b=rand()%n; if(a==b||w[a]==w[b]) continue;
      int before=rowcost(a,b)+rowcost(b,a); /* triples containing a but not b, b but not a; then + triples containing both */
      int tb=0; for(int x=0;x<n;x++) if(x!=a&&x!=b) tb+=sdeg(a,b,x);
      before+=tb;
      int t=w[a];w[a]=w[b];w[b]=t;
      int after=rowcost(a,b)+rowcost(b,a); int ta=0; for(int x=0;x<n;x++) if(x!=a&&x!=b) ta+=sdeg(a,b,x); after+=ta;
      int d=after-before;
      if(d<=0 || rnd()<exp(-d/T)){ cost+=d; if(cost<best) best=cost; }
      else { t=w[a];w[a]=w[b];w[b]=t; }
    }
    hist[best<199?best:199]++;
    if(best==0 && total()==0){ for(int y=0;y<n;y++) printf("%d ",w[y]); printf(" <- solution (check)\n"); }
  }
  printf("n=%d restarts=%d steps=%ld  min-cost histogram:",n,R,S); for(int c=0;c<20;c++) if(hist[c]) printf(" %d:%d",c,hist[c]); printf("\n");
}
