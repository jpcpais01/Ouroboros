/* INTUITIONIST T013: exhaustive search of the folded mirror (ort1) model.
   Row y in 0..n-1 gets an odd value w_y in {1,3,..,n-1}, each value used by exactly 2 rows.
   Rows y1<y2<y3 are forbidden iff the three numbers A=w1(y3-y2), B=w2(y3-y1), C=w3(y2-y1)
   form a degenerate triangle (one = sum of other two).  This is exactly "three collinear points"
   on the unfolded mirror-symmetric board (validated T008, 2000 boards).
   Method: DFS, MRV (row with fewest allowed values), forward checking, value-count pigeonhole.
   Usage: fold_dfs n [split_k split_m] [maxsol] [pins]   -- worker k of m takes the search nodes at depth SPLITD with index = k mod m.
   Symmetry y->n-1-y broken by w_{n/2-1} <= w_{n/2} (solutions with equal central values print in both orientations).
   Best settings found: -DTB=1 (MRV, ties -> rows nearest the centre).
   Prints every solution as the w-sequence, and the total count (labelled, both reflections counted). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <time.h>
#define MAXN 64
#ifndef FORCE
#define FORCE 0
#endif
#ifndef PROBE
#define PROBE 0
#endif
#ifndef SPLITD
#define SPLITD 3
#endif
int n,K; int val[MAXN]; unsigned long long mask[MAXN][MAXN]; /* mask[depth][row] */
int cnt[MAXN]; long long nodes=0,nsol=0,maxsol=-1; int splitk=0,splitm=1;
static int pc(unsigned long long x){return __builtin_popcountll(x);}
/* forbidden values (as bitmask over value index) for row z given rows a,b with values wa,wb */
static unsigned long long forb(int a,int wa,int b,int wb,int z){
  int y[3]={a,b,z}; long long w[3]={wa,wb,0}; int r[3];
  /* sort by y keeping track of unknown */
  int idx[3]={0,1,2};
  for(int i=0;i<3;i++)for(int j=i+1;j<3;j++) if(y[idx[j]]<y[idx[i]]){int t=idx[i];idx[i]=idx[j];idx[j]=t;}
  int Y1=y[idx[0]],Y2=y[idx[1]],Y3=y[idx[2]];
  long long co[3]={Y3-Y2,Y3-Y1,Y2-Y1}; /* coefficient of sorted position */
  int pu=-1; long long known[2]; int kk=0;
  for(int s=0;s<3;s++){ if(idx[s]==2) pu=s; else known[kk++]=co[s]*w[idx[s]]; }
  long long c=co[pu]; long long t1=known[0]+known[1], t2=llabs(known[0]-known[1]);
  unsigned long long m=0;
  long long ts[2]={t1,t2};
  for(int i=0;i<2;i++){ long long t=ts[i]; if(t>0 && t%c==0){ long long ww=t/c; if((ww&1) && ww<=n-1) m|=1ULL<<((ww-1)/2);} }
  (void)r; return m;
}
/* RELAX: 0 = full model; 1 = only rows in arithmetic progression (y2-y1 = y3-y2);
   2 = only triples whose gaps p=y2-y1, q=y3-y2 satisfy max(p,q)<=GAPMAX */
#ifndef RELAX
#define RELAX 0
#endif
#ifndef GAPMAX
#define GAPMAX 3
#endif
static int relax(int a,int b,int z){ int y[3]={a,b,z}; for(int i=0;i<3;i++)for(int j=i+1;j<3;j++) if(y[j]<y[i]){int t=y[i];y[i]=y[j];y[j]=t;}
  int p=y[1]-y[0], q=y[2]-y[1];
  if(RELAX==1) return p==q; if(RELAX==2) return (p>q?p:q)<=GAPMAX; return 1; }
/* TB: MRV tie-break. 0 lowest row index; 1 rows nearest the centre first; 2 rows nearest the edges first */
#ifndef TB
#define TB 1
#endif
static int tb(int y){ int c2=2*y-(n-1); if(c2<0)c2=-c2; if(TB==1) return c2*64+y; if(TB==2) return (2*n-c2)*64+y; return y; }
static unsigned long long *FT; /* precomputed forb table */
#define FIDX(a,va,b,vb,z) (((((size_t)(a)*K+(va))*n+(b))*K+(vb))*n+(z))
void dfs(int d,int placed){
  nodes++;
  if(placed==n){ nsol++; for(int y=0;y<n;y++) printf("%d ",2*val[y]+1); printf("\n"); fflush(stdout);
    if(maxsol>0&&nsol>=maxsol){printf("nodes %lld\n",nodes);exit(0);} return; }
  unsigned long long avail=0; for(int v=0;v<K;v++) if(cnt[v]<2) avail|=1ULL<<v;
  /* pigeonhole on values */
  for(int v=0;v<K;v++) if(cnt[v]<2){ int c=0; for(int y=0;y<n;y++) if(val[y]<0 && (mask[d][y]>>v&1)) c++; if(c<2-cnt[v]) return; }
  int best=-1,bc=1<<30;
  for(int y=0;y<n;y++) if(val[y]<0){ int c=pc(mask[d][y]&avail); if(c==0) return; int sc=c*1000+tb(y); if(sc<bc){bc=sc;best=y;} }
  bc/=1000;
#if PROBE
  /* failed-literal probing: for rows with <= PROBE options, try each value; drop values that
     wipe out another row's domain at once.  Repeat until no change. */
  if(bc>1){ int changed=1;
    while(changed){ changed=0;
      for(int y=0;y<n;y++) if(val[y]<0){ unsigned long long my=mask[d][y]&avail; if(pc(my)>PROBE) continue;
        unsigned long long mm=my;
        while(mm){ int v=__builtin_ctzll(mm); mm&=mm-1;
          unsigned long long av2 = (cnt[v]==1)? (avail & ~(1ULL<<v)) : avail;
          int dead=0;
          for(int z=0;z<n && !dead;z++) if(val[z]<0 && z!=y){
            unsigned long long mz=mask[d][z]&av2;
            for(int x=0;x<n && mz;x++) if(val[x]>=0) mz&=~FT[FIDX(x,val[x],y,v,z)];
            if(!mz) dead=1; }
          if(dead){ mask[d][y]&=~(1ULL<<v); changed=1; }
        }
        int c=pc(mask[d][y]&avail); if(c==0) return;
      }
    }
    bc=1<<30; for(int y=0;y<n;y++) if(val[y]<0){ int c=pc(mask[d][y]&avail); int sc=c*1000+tb(y); if(sc<bc){bc=sc;best=y;} }
    bc/=1000;
  }
#endif
  unsigned long long forced=0;
  /* value forcing: value v needing r rows with exactly r candidate rows -> those rows must take v */
  if(FORCE && bc>1) for(int v=0;v<K && !forced;v++) if(cnt[v]<2){ int c=0,yy=-1; for(int y=0;y<n;y++) if(val[y]<0 && (mask[d][y]>>v&1)){c++;yy=y;}
      if(c==2-cnt[v]){ best=yy; forced=1ULL<<v; } }
  unsigned long long m=mask[d][best]&avail; if(forced) m&=forced;
  while(m){ int v=__builtin_ctzll(m); m&=m-1;
    /* symmetry y->n-1-y: impose w_{n/2-1} <= w_{n/2} (the two central rows) once both are placed */
    if(best==n/2-1 && val[n/2]>=0 && v>val[n/2]) continue;
    if(best==n/2 && val[n/2-1]>=0 && v<val[n/2-1]) continue;
    /* parallel split: nodes at depth SPLITD are dealt round-robin to workers */
    if(d==SPLITD-1){ static long long ctr=0; if((ctr++ % splitm)!=splitk) continue; }
    val[best]=v; cnt[v]++;
    for(int y=0;y<n;y++) mask[d+1][y]=mask[d][y];
    int ok=1;
    for(int x=0;x<n && ok;x++) if(val[x]>=0 && x!=best){
      for(int z=0;z<n;z++) if(val[z]<0){ mask[d+1][z]&=~FT[FIDX(x,val[x],best,v,z)]; }
    }
    dfs(d+1,placed+1);
    val[best]=-1; cnt[v]--;
  }
}
int main(int argc,char**argv){
  n=atoi(argv[1]); K=n/2; if(argc>3){splitk=atoi(argv[2]);splitm=atoi(argv[3]);} if(argc>4) maxsol=atoll(argv[4]);
  FT=malloc(sizeof(unsigned long long)*(size_t)n*K*n*K*n);
  for(int a=0;a<n;a++)for(int va=0;va<K;va++)for(int b=0;b<n;b++)for(int vb=0;vb<K;vb++)for(int z=0;z<n;z++)
    FT[FIDX(a,va,b,vb,z)] = (a==b||a==z||b==z)?0:(relax(a,b,z)?forb(a,2*va+1,b,2*vb+1,z):0);
  for(int y=0;y<n;y++){val[y]=-1; mask[0][y]=(K==64)?~0ULL:((1ULL<<K)-1);} memset(cnt,0,sizeof cnt);
  if(argc>5){ /* pin: comma-separated odd values per row, 0 = free (for testing) */
    char *p=argv[5]; for(int y=0;y<n && *p;y++){ int w=strtol(p,&p,10); if(*p==',')p++; if(w>0) mask[0][y]=1ULL<<((w-1)/2); } }
  clock_t t=clock(); dfs(0,0);
  printf("n=%d split %d/%d solutions %lld nodes %lld time %.1fs\n",n,splitk,splitm,nsol,nodes,(double)(clock()-t)/CLOCKS_PER_SEC);
}
