// Intuitionist T011: Lemma A, LD step. For x=2^k, N log-uniform odd in [x^a, x^{a^2}]:
// (i) exhaustive check that {odd N : Syracuse valuation vector (a_1..a_n) = v} is ONE class mod 2^{|v|+1}
// (ii) exact P(T_x(N) > n) vs P(A_n(N) <= A0(n)) vs P_geom(A_n <= A0) vs Chernoff exp(-n I(beta)).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned long long u64;
#define NMAX 200
static double I(double b){ return b*log(2)+(b-1)*log(b-1)-b*log(b); } // Geom(1/2) on {1,2,..}, 1<b<2
// P(sum of n iid Geom(1/2) <= A): negative binomial, via DP on log scale
static double pgeom_le(int n,int A){ if(A<n) return 0; static double p[4096]; for(int s=0;s<=A;s++) p[s]=0; p[0]=1;
  for(int i=0;i<n;i++){ for(int s=A;s>=0;s--){ double t=0; for(int a=1;a<=s;a++) t+=p[s-a]*ldexp(1,-a); p[s]=t; } }
  double t=0; for(int s=0;s<=A;s++) t+=p[s]; return t; }
int main(){
  // (i) residue-class check: for all odd N < 2^20, vector of first n=4 valuations; check N mod 2^{A+1} determines v and v determines class
  { int n=4; int bad=0; long checked=0; // map class -> vector consistency: check N and N+2^{A+1} have same vector, and count classes
    for(u64 N=1;N<(1u<<18);N+=2){ u64 m=N; int A=0, v[8]; for(int i=0;i<n;i++){ m=3*m+1; int a=0; while(!(m&1)){m>>=1;a++;} v[i]=a; A+=a; }
      if(A>16) continue; u64 M=N+(1ULL<<(A+1)); u64 mm=M; int ok=1; for(int i=0;i<n;i++){ mm=3*mm+1; int a=0; while(!(mm&1)){mm>>=1;a++;} if(a!=v[i]) ok=0; }
      if(!ok) bad++; checked++;
      // and the density: fraction of odd N<2^18 with vector v should be 2^{-A}: checked implicitly by periodicity + one class
    }
    printf("(i) periodicity mod 2^{A+1} of Syracuse vector (n=4, A<=16): checked %ld, failures %d\n",checked,bad);
    // count classes: number of residues r mod 2^{A+1} (odd) with given vector should be exactly 1
    int A=7; int cnt[4096]={0}; int ncomp=0; // vectors with |v|=A=7, n=4: compositions C(6,3)=20
    for(u64 r=1;r<(1u<<(A+1));r+=2){ u64 m=r; int s=0,code=0,ok=1; for(int i=0;i<n;i++){ m=3*m+1; int a=0; while(!(m&1)){m>>=1;a++;} s+=a; if(s>A) ok=0; code=code*16+(a<16?a:15);} if(ok&&s==A) cnt[code%4096]++,ncomp++; }
    printf("    residues mod 2^8 with |v|=7 (n=4): %d (compositions C(6,3)=20)\n",ncomp);
  }
  double al=1.2;
  printf("(ii) alpha=%.2f, block [x^a,x^{a^2}], weights 1/N, exhaustive\n",al);
  printf("# k  C  n  A0  P(T_x>n)  P(A_n<=A0)  2*Pgeom(A_n<=A0)  2*exp(-nI)  countErr=2^(A0+1)/(yZ)\n");
  for(int k=10;k<=16;k+=2){ double x=ldexp(1,k); u64 L=(u64)ceil(pow(x,al)), H=(u64)floor(pow(x,al*al)); if(!(L&1))L++;
    double Cs[3]={4.0,6.0,9.0};
    int ns[3], A0s[3]; for(int c=0;c<3;c++){ ns[c]=(int)ceil(Cs[c]*(al*al-1)*log(x)); A0s[c]=(int)floor(ns[c]*log2(3)+(al*al-1)*k+1); }
    double Z=0, pT[3]={0}, pA[3]={0};
    for(u64 N=L;N<=H;N+=2){ double w=1.0/N; Z+=w; u64 m=N; int A=0; int steps=0; int Tx=-1; int Acum[NMAX+1]; Acum[0]=0;
      for(int s=1;s<=NMAX;s++){ m=3*m+1; int a=0; while(!(m&1)){m>>=1;a++;} A+=a; Acum[s]=A; if(Tx<0 && m<=(u64)x) Tx=s; if(Tx>=0 && s>=ns[2]) break; }
      for(int c=0;c<3;c++){ if(Tx<0||Tx>ns[c]) pT[c]+=w; if(Acum[ns[c]]<=A0s[c]) pA[c]+=w; } }
    for(int c=0;c<3;c++){ int n=ns[c],A0=A0s[c]; double b=(double)A0/n;
      printf("%2d %.0f %3d %3d  %.3e  %.3e  %.3e  %.3e  %.3e\n",k,Cs[c],n,A0,pT[c]/Z,pA[c]/Z,2*pgeom_le(n,A0),b<2?2*exp(-n*I(b)):2.0,ldexp(1,A0+1)/(L*Z)); }
  }
  
  // (iii) Monte Carlo, alpha=1.05, x=2^40: regime where the counting error is small.
  { double a2=1.05; int k=40; double x=ldexp(1,k); srand48(12345); int S=2000000;
    double ths[3]={0.5,0.7,0.9};
    printf("(iii) Monte Carlo alpha=%.2f x=2^%d, %d log-uniform odd N in [x^a,x^{a^2}]; n=ceil(theta*log_3 x)\n",a2,k,S);
    printf("# theta n A0 P(T_x>n) P(A_n<=A0) 2*Pgeom(A_n<=A0) 2exp(-nI) countErr\n");
    int ns2[3],A02[3]; for(int c=0;c<3;c++){ ns2[c]=(int)ceil(ths[c]*k*log(2)/log(3)); A02[c]=(int)floor(ns2[c]*log2(3)+(a2*a2-1)*k+1); }
    double pT[3]={0},pA[3]={0};
    for(int s=0;s<S;s++){ double u=k*a2+drand48()*(k*a2*a2-k*a2); unsigned __int128 N=(unsigned __int128)ldexp(1,(int)floor(u))*0; double v=pow(2,u); N=(unsigned __int128)v; N|=1;
      unsigned __int128 m=N; int A=0,Tx=-1,Ac[128]; Ac[0]=0;
      for(int t=1;t<=ns2[2];t++){ m=3*m+1; int aa=0; while(!(m&1)){m>>=1;aa++;} A+=aa; Ac[t]=A; if(Tx<0 && m<=(unsigned __int128)x) Tx=t; }
      for(int c=0;c<3;c++){ if(Tx<0||Tx>ns2[c]) pT[c]++; if(Ac[ns2[c]]<=A02[c]) pA[c]++; } }
    double Z=(a2*a2-a2)*k*log(2)/2.0;
    for(int c=0;c<3;c++){ int n=ns2[c],A0=A02[c]; double b=(double)A0/n;
      printf("%.1f %3d %3d  %.3e  %.3e  %.3e  %.3e  %.3e\n",ths[c],n,A0,pT[c]/S,pA[c]/S,2*pgeom_le(n,A0),b<2?2*exp(-n*I(b)):2.0,ldexp(1,A0+1)/(pow(x,a2)*Z)); }
  }
  return 0; }
