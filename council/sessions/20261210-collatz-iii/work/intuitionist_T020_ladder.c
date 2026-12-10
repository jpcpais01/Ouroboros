// INTUITIONIST T020: ladder (stay-above) counts beyond the free-bit range.
// For map T_{q,d}(n) = n/2 (even), (q n + d)/2 (odd), count a in [X,2X) (a odd, d-coprime as noted)
// with T^j a >= a for all 1<=j<=L, L = c*log2 X, and compare with the fair-coin walk
// probability P(L) = #{parity words w of length L: q^{m_i} >= 2^i for all i<=L}/2^L
// (the leading-order stay-above condition). Usage: ladder q d logX
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef __int128 i128;
int main(int argc,char**argv){
  int q=atoi(argv[1]); int d=atoi(argv[2]); int lx=atoi(argv[3]);
  double cs[]={0.5,1.0,1.5,2.0,2.5,3.0,4.0}; int nc=7;
  long long X=1LL<<lx; int Lmax=(int)(4.0*lx)+1;
  // walk DP: prob over words, state m (number of odd), staying condition m*log2 q >= i (strict >)
  double lq=log2((double)q);
  double *P=calloc(Lmax+1,sizeof(double)); double *cur=calloc(Lmax+2,sizeof(double)),*nx=calloc(Lmax+2,sizeof(double));
  cur[0]=1.0; P[0]=1.0;
  for(int i=1;i<=Lmax;i++){ for(int m=0;m<=i;m++) nx[m]=0;
    for(int m=0;m<i;m++){ if(cur[m]==0) continue; nx[m]+=cur[m]*0.5; nx[m+1]+=cur[m]*0.5; }
    double s=0; for(int m=0;m<=i;m++){ if(m*lq < i) nx[m]=0; s+=nx[m]; cur[m]=nx[m]; }
    P[i]=s; }
  long long *cnt=calloc(Lmax+1,sizeof(long long)); long long tot=0;
  for(long long a=X;a<2*X;a++){
    if(d>1 && a%d==0) continue;
    tot++;
    i128 v=a; int j;
    for(j=1;j<=Lmax;j++){ if(v&1) v=(q*v+d)/2; else v=v/2; if(v<a) break; }
    // stayed for steps 1..j-1
    for(int i=0;i<j && i<=Lmax;i++) cnt[i]++;
  }
  printf("# map %dx+%d  X=2^%d  starts=%lld  eta-walk check\n",q,d,lx,tot);
  printf("# c   L   count   X*P(L)   ratio   log_X(count)\n");
  for(int k=0;k<nc;k++){ int L=(int)(cs[k]*lx+0.5); if(L>Lmax) L=Lmax;
    double pred=tot*P[L]; printf("%.1f %4d %10lld %12.3f %8.3f %7.3f\n",cs[k],L,cnt[L],pred,cnt[L]/(pred>0?pred:1e-300),cnt[L]>0?log((double)cnt[L])/log((double)X):-1.0); }
  return 0; }
