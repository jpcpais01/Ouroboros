// Skeptic T009: audit of Intuitionist T005 (Lemma A atoms, identity (1)/(2)).
// nu_x^{(n)}(p) = law of Pass_x(N), N log-uniform odd in [x^{a^n}, x^{a^{n+1}}].
// Pass_x(N) = first odd value <= x in the Syracuse orbit of odd N > x.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
typedef unsigned long long u64;
static u64 pass(u64 N,u64 x){ while(N>x){ N=3*N+1; while(!(N&1)) N>>=1; } return N; }
static void block(u64 x,double lo,double hi,double *nu){ // exponents of 2
  u64 L=(u64)ceil(pow(2,lo)), H=(u64)floor(pow(2,hi)); if(!(L&1))L++;
  double Z=0; memset(nu,0,sizeof(double)*(x+1));
  for(u64 N=L;N<=H;N+=2){ double w=1.0/N; nu[pass(N,x)]+=w; Z+=w; }
  for(u64 p=0;p<=x;p++) nu[p]/=Z;
}
int main(int argc,char**argv){
  double a=1.2;
  // Part 1: atom(x)*x for block n=1, x=2^k
  printf("# Part1 atoms: alpha=%.2f, block [x^a, x^a^2]\n# k  max_p nu(p)*x  argmax  sum_{p>x/2} nu\n",a);
  for(int k=8;k<=17;k++){ u64 x=1ULL<<k; double *nu=malloc(sizeof(double)*(x+1));
    block(x,k*a,k*a*a,nu); double m=0,s=0; u64 am=0;
    for(u64 p=1;p<=x;p++){ if(nu[p]>m){m=nu[p];am=p;} if(p>x/2) s+=nu[p]; }
    printf("%2d  %8.3f  %8llu  %.4f\n",k,m*x,am,s); free(nu); }
  // Part 2: TV stabilisation across blocks n=1..4, x=2^10
  u64 x=1<<10; int nb=5; double *nus[6];
  printf("# Part2 TV between blocks, x=2^10, alpha=%.2f\n",a);
  for(int n=1;n<=nb;n++){ nus[n]=malloc(sizeof(double)*(x+1)); double lo=10*pow(a,n),hi=10*pow(a,n+1);
    if(hi>25.5) hi=25.5; block(x,lo,hi,nus[n]); printf("block %d: [2^%.2f,2^%.2f]\n",n,lo,hi); }
  for(int n=1;n<nb;n++){ double tv=0; for(u64 p=0;p<=x;p++) tv+=fabs(nus[n][p]-nus[nb][p]); printf("TV(block%d,block%d)=%.4f\n",n,nb,tv/2); }
  // write nu from last block for part 3
  FILE*f=fopen("skeptic_T009_nu.bin","wb"); fwrite(nus[nb],sizeof(double),x+1,f); fclose(f);
  for(int n=1;n<nb;n++){ char fn[64]; sprintf(fn,"skeptic_T009_nu%d.bin",n); f=fopen(fn,"wb"); fwrite(nus[n],sizeof(double),x+1,f); fclose(f);} 
  return 0; }
