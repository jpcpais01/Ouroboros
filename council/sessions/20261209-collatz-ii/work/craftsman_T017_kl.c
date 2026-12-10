// LINE 1: Krasikov–Lagarias-type induction built on the exact tree recursion (H)
//   V_a(X) = [a<=X] + V_{2a}(X) + [a=2 mod 3] V_{(2a-1)/3}(X)
// with the ansatz V_a(X) >= phi(a mod 3^k) (X/a)^gamma.  Knowing a mod 3^k fixes (2a-1)/3 only mod 3^{k-1},
// so the rigorous step takes the MIN over the 3 lifts ("min") ; the exact 3-adic weights correspond to the
// AVERAGE over lifts ("avg", fixed point g_k at gamma=1).  Unrolling the halving chain (2 is a primitive root mod 3^k):
//   (A phi)(r) = sum_{j>=0} 2^{-gamma j} [2^j r = 2 mod 3] (3/2)^gamma  OP_{lifts s of (2^{j+1} r-1)/3 mod 3^{k-1}} phi(s)
// rho(gamma) = nonlinear Perron root (Collatz-Wielandt bounds printed); gamma_k solves rho=1.
// usage: kl k mode(0=min,1=avg,2=softmin q) [q] [gamma_lo gamma_hi bisection_steps]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static long P3[40];
int k, mode; double q;
long N, P, *cyc, *idx;
double *phi, *nw, *B;
// one application; returns min and max of (A phi)/phi
void apply(double gam, double *lo, double *hi){
  long Nm=P3[k-1];
  double c=pow(2.0,-gam), w=pow(1.5,gam);
  for(long i=0;i<P;i++){
    long r=cyc[i];
    if(r%3!=2){B[i]=0;continue;}
    long s=((2*r-1)/3)%Nm;            // (2r-1)/3 mod 3^{k-1}; 2r-1 divisible by 3 as integers since r=2 mod 3
    double M;
    if(k==1 || s%3==0){ M=0; }
    else {
      double v[3]; for(int t=0;t<3;t++) v[t]=phi[idx[s+t*Nm]];
      if(mode==0){ M=v[0]; if(v[1]<M)M=v[1]; if(v[2]<M)M=v[2]; }
      else if(mode==1) M=(v[0]+v[1]+v[2])/3;
      else { M=pow((pow(v[0],-q)+pow(v[1],-q)+pow(v[2],-q))/3,-1/q); }
    }
    B[i]=w*M;
  }
  // nw(r_i) = sum_j c^j B(r_{i+j}) cyclic
  double cP=pow(c,(double)P), acc=0;
  for(long j=P-1;j>=0;j--) acc=B[j]+c*acc;          // acc = sum_{j<P} c^j B_j  = value at i=0 without wrap
  nw[0]=acc/(1-cP);
  for(long i=P-1;i>=1;i--) nw[i]=B[i]+c*nw[(i+1)%P];
  double mn=1e300,mx=0;
  for(long i=0;i<P;i++){ double rr=nw[i]/phi[i]; if(rr<mn)mn=rr; if(rr>mx)mx=rr; }
  *lo=mn; *hi=mx;
  double nm=0; for(long i=0;i<P;i++) if(nw[i]>nm) nm=nw[i];
  for(long i=0;i<P;i++) phi[i]=nw[i]/nm;
}
double rho(double gam, int iters, double *lo, double *hi){
  double l=0,h=0;
  for(int it=0;it<iters;it++){ apply(gam,&l,&h); if(h-l<1e-12*h) break; }
  *lo=l;*hi=h; return 0.5*(l+h);
}
int main(int argc,char**argv){
  k=atoi(argv[1]); mode=atoi(argv[2]); q=argc>3?atof(argv[3]):1;
  P3[0]=1; for(int i=1;i<40;i++) P3[i]=3*P3[i-1];
  N=P3[k]; P=2*P3[k-1];
  cyc=malloc(P*sizeof(long)); idx=malloc(N*sizeof(long)); phi=malloc(P*sizeof(double)); nw=malloc(P*sizeof(double)); B=malloc(P*sizeof(double));
  for(long i=0;i<N;i++) idx[i]=-1;
  long r=1; for(long i=0;i<P;i++){ cyc[i]=r; idx[r]=i; r=(2*r)%N; }
  for(long i=0;i<P;i++) phi[i]=1;
  double lo,hi;
  double r1=rho(1.0,4000,&lo,&hi);
  printf("k=%d mode=%d  rho(1)=%.10f [%.10f,%.10f]\n",k,mode,r1,lo,hi);
  // bisection gamma in [0.3,1]
  double a= argc>4? atof(argv[4]) : 0.3, b= argc>5? atof(argv[5]) : 1.0; int steps= argc>6? atoi(argv[6]) : 40;
  for(int it=0;it<steps;it++){ double g=0.5*(a+b); double rr=rho(g,4000,&lo,&hi); if(lo>=1) a=g; else if(hi<1) b=g; else { if(rr>=1)a=g; else b=g; } }
  printf("k=%d mode=%d  gamma_k=%.8f\n",k,mode,0.5*(a+b));
  // dump optimal phi at gamma_k (for valley analysis)
  rho(0.5*(a+b),4000,&lo,&hi);
  char fn[64]; sprintf(fn,"/tmp/cw/klphi_k%d_m%d.bin",k,mode); FILE*f=fopen(fn,"wb");
  // write phi indexed by residue (0 for non-units)
  double *full=calloc(N,sizeof(double)); for(long i=0;i<P;i++) full[cyc[i]]=phi[i];
  fwrite(full,sizeof(double),N,f); fclose(f);
  return 0;
}
