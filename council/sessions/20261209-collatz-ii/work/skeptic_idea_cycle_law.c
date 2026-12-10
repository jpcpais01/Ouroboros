// Exhaustive test of the height-denominator law over ALL rational cycles of length K<=KMAX:
// for every binary word w of length K (necklace representatives), m=|w|_1, D=2^K-3^m,
// cycle points x_i = S(rot^i w)/D, reduced denominator b = |D|/gcd(S,D) (same along the cycle).
// Law: min_i |x_i| <= 17 b.  Report, per K, max over cycles of (min_i|x_i|)/b and the argmax.
#include <stdio.h>
#include <stdlib.h>
typedef __int128 i128;
static i128 gcd128(i128 a,i128 b){ if(a<0)a=-a; if(b<0)b=-b; while(b){i128 t=a%b;a=b;b=t;} return a;}
static i128 Sof(unsigned long w,int K){ // S = sum_{j: w_j=1} 3^{#ones after j} 2^j, built backwards
  i128 S=0, p3=1; for(int j=K-1;j>=0;j--){ if((w>>j)&1){ S+=p3*((i128)1<<j); p3*=3; } } return S; }
int main(int argc,char**argv){
  int KMAX=atoi(argv[1]); int KMIN=argc>2?atoi(argv[2]):1;
  double gmax=0;
  for(int K=KMIN;K<=KMAX;K++){
    unsigned long N=1UL<<K, mask=N-1; double best=-1; unsigned long bw=0; long bb=0; double bx=0; long ncyc=0;
    for(unsigned long w=0;w<N;w++){
      // necklace representative: w <= all rotations (rotation by r: ((w>>r)|(w<<(K-r)))&mask)
      int rep=1; for(int r=1;r<K;r++){ unsigned long v=((w>>r)|(w<<(K-r)))&mask; if(v<w){rep=0;break;} }
      if(!rep) continue;
      int m=__builtin_popcountl(w); i128 D=((i128)1<<K); i128 p=1; for(int i=0;i<m;i++)p*=3; D-=p;
      if(D==0) continue; // impossible
      i128 S=Sof(w,K); i128 g=gcd128(S,D); if(g==0) g=(D<0?-D:D); // S=0 only for w=0 -> x=0, b=1
      double b=(double)((D<0?-D:D)/g);
      double xmin=1e300;
      for(int r=0;r<K;r++){ unsigned long v=((w>>r)|(w<<(K-r)))&mask; i128 Sv=Sof(v,K);
        double x=(double)Sv/(double)D; if(x<0)x=-x; if(x<xmin)xmin=x; }
      ncyc++;
      double ratio=xmin/b; if(ratio>best){best=ratio;bw=w;bb=(long)b;bx=xmin;}
    }
    if(best>gmax)gmax=best;
    printf("K=%2d necklaces=%ld max min|x|/b=%.4f at w=%lx (m=%d) b=%ld min|x|=%.4f\n",K,ncyc,best,bw,__builtin_popcountl(bw),bb,bx);
    fflush(stdout);
  }
  printf("overall max %.4f\n",gmax);
}
