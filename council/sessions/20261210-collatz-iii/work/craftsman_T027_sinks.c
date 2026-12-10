// Lemma B input (Architect T024) and 5x+1 drift control for FE.
// Map T_b(x) = x/2 (even), (b x + 1)/2 (odd); b = 3 or 5.  Orbits exceeding 2^60 are declared ESCAPED.
// Descending stopping-chain pass over n < N = 2^K:  s(n) = first orbit value < n (or a cycle root, or escape);
//   W[n] = #{n' < N : n lies on the running-minimum chain n' -> s(n') -> s(s(n')) -> ...}.
// Fact used: a lies on the running-min chain of n'  <=>  the first entrance of orbit(n') into [0,a] is exactly a
//   <=>  n' in pruned(a+1) a.   So nu_N(a) := W[a]/N is the natural-density proxy of nu(a) = d pruned(a+1)a.
// Output per dyadic X = 2^L:
//   S2all  = X * sum_{a in [X,2X)} nu_N(a)^2            (no sink restriction)
//   S2H    = X * sum_{a H-sink} nu_N(a)^2,  H-sink: T^i a >= a for 1<=i<=H (true sinks are H-sinks for all H)
//   cntH   = #H-sinks in [X,2X) / X ; maxH = X * max over H-sinks of nu_N(a) ; maxall = X*max_a nu_N(a)
//   FE     = max_{x in [X,2X)} X*E(x)/N with E(x) = sum_{n>=2X, s(n)=x} W[n] (entrance counts, as in T014)
// usage: ./sinks b K Lmax
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int B;
static inline uint64_t T(uint64_t x){return (x&1)?(B*x+1)>>1:x>>1;}
#define CB (1u<<20)
#define ESC (1ULL<<60)
static unsigned char cyc[CB];
int main(int argc,char**argv){
  B=atoi(argv[1]); int K=atoi(argv[2]), LM=atoi(argv[3]); uint64_t N=1ULL<<K, Z=1ULL<<(LM+1);
  int ncyc=0;
  for(uint64_t n=1;n<(1u<<16);n++){ uint64_t x=n; int esc=0; for(int i=0;i<3000;i++){x=T(x); if(x>ESC){esc=1;break;}}
    if(esc||x>=CB||cyc[x]) continue; uint64_t y=x,mn=x; do{cyc[y]=1; if(y<mn)mn=y; y=T(y);}while(y!=x);
    fprintf(stderr,"b=%d cycle min %llu\n",B,(unsigned long long)mn); ncyc++; }
  uint32_t *W=malloc(N*4); for(uint64_t i=0;i<N;i++) W[i]=1; W[0]=0;
  uint32_t *E=calloc(Z,4); uint64_t escaped=0;
  for(uint64_t n=N-1;n>=1;n--){
    if(n<CB && cyc[n]) continue;
    uint64_t x=n; int esc=0;
    for(;;){ x=T(x); if(x>ESC){esc=1;break;} if(x<n) break; if(x<CB && cyc[x]) break; }
    if(esc){ escaped+=W[n]; continue; }
    W[x]+=W[n];
    if(x<n && x<Z){ uint64_t hb=1ULL<<(63-__builtin_clzll(x)); if(n>=2*hb) E[x]+=W[n]; }
  }
  printf("# b=%d K=%d N=2^%d escaped fraction %.6f\n",B,K,K,(double)escaped/(double)N);
  printf("# L  S2all  | H=L: cnt S2H maxH | H=2L: cnt S2H maxH | H=4L: cnt S2H maxH | maxall  FE | S1all  S2norm=X*S2/S1^2  Etot  FEnorm=X*maxE/Etot\n");
  for(int L=8; L<=LM; L++){
    uint64_t X=1ULL<<L; double s2=0,mx=0,fe=0,s1=0,se=0; double cnt[3]={0},s2h[3]={0},mxh[3]={0};
    for(uint64_t a=X;a<2*X;a++){
      double nu=(double)W[a]/(double)N; s2+=nu*nu; s1+=nu; if(nu>mx)mx=nu;
      double e=(double)E[a]/(double)N; if(e>fe)fe=e; se+=e;
      // H-sink test
      uint64_t x=a; int ok=1, Hs[3]={L,2*L,4*L}, i=1;
      for(int h=0;h<3;h++){
        for(; i<=Hs[h]; i++){ x=T(x); if(x>ESC){ i=4*L+1; break;} if(x<a){ok=0;break;} }
        if(!ok) break;
        cnt[h]+=1; s2h[h]+=nu*nu; if(nu>mxh[h]) mxh[h]=nu;
      }
    }
    printf("%2d %.5e | %.5f %.4e %.3f | %.5f %.4e %.3f | %.5f %.4e %.3f | %.3f %.3f | %.4e %.3f %.4e %.3f\n",L,s2*X,
      cnt[0]/X,s2h[0]*X,mxh[0]*X, cnt[1]/X,s2h[1]*X,mxh[1]*X, cnt[2]/X,s2h[2]*X,mxh[2]*X, mx*X, fe*X, s1, s2*X/(s1*s1), se, fe*X/se);
    fflush(stdout);
  }
}
