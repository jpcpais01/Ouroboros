// Count 2n no-three-in-line configurations on the n x n grid that are symmetric
// under the vertical mirror x -> n-1-x.  (Scholar, T002)
// Reformulation: n must be even; doubled x-coords X = 2x-(n-1) in {+-1,+-3,...,+-(n-1)};
// row y holds exactly the mirror pair (+-f(y), y), f : rows -> {1,3,...,n-1} 2-to-1.
// We backtrack over f row by row, checking new points against all lines through
// two earlier points via a direction test.  Also counts how many solutions have
// the horizontal mirror too (f(y)=f(n-1-y)).
#include <stdio.h>
#include <stdlib.h>
static int n, f[200], used[200];
static long long total, both;
static int px[400], py[400], np;
static int gcd(int a,int b){if(a<0)a=-a;if(b<0)b=-b;while(b){int t=a%b;a=b;b=t;}return a;}
// is point (X,Y) collinear with two existing points?
static int bad(int X,int Y){
  // directions from (X,Y) to each existing point, normalized; duplicate => collinear
  static int dx[400],dy[400];
  for(int i=0;i<np;i++){int a=px[i]-X,b=py[i]-Y;int g=gcd(a,b);a/=g;b/=g;if(b<0||(b==0&&a<0)){a=-a;b=-b;}
    for(int j=0;j<i;j++) if(dx[j]==a&&dy[j]==b) return 1;
    dx[i]=a;dy[i]=b;}
  return 0;
}
static int ord[200];
static void rec(int k){ int y = (k<n)?ord[k]:n;
  if(k==n){total++; int s=1; for(int i=0;i<n;i++) if(f[i]!=f[n-1-i]) {s=0;break;} both+=s; return;}
  for(int v=1;v<n;v+=2){ if(used[v]>=2) continue;
    if(bad(v,y)) continue;
    px[np]=v;py[np]=y;np++;
    int ok=!bad(-v,y);
    if(ok){px[np]=-v;py[np]=y;np++; used[v]++; f[y]=v; rec(k+1); used[v]--; np--;}
    np--;
  }
}
int main(int argc,char**argv){int lo=atoi(argv[1]),hi=atoi(argv[2]);
  for(n=lo;n<=hi;n+=2){for(int i=0;i<n;i++) ord[i]=(i%2==0)?i/2:n-1-i/2; total=both=0;np=0;for(int i=0;i<200;i++)used[i]=0;rec(0);
    printf("n=%d mirror-symmetric 2n-configs (labelled): %lld ; with both mirrors: %lld\n",n,total,both);fflush(stdout);}
}
