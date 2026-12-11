// CRAFTSMAN T027: SPATIAL three-body flow WITH its 18x18 tangent map, any masses.
// Same integrator as craftsman_T013_var.c (logarithmic-Hamiltonian leapfrog, Yoshida-8 composition, exact derivative of
// every drift and kick, stop at physical time T), in dimension 3.  State x = (q1,q2,q3,v1,v2,v3) in R^18.
// Build: gcc -O3 -shared -fPIC -o craftsman_T027_var3.so craftsman_T027_var3.c -lm
#include <math.h>
#include <string.h>
#define NV 18
typedef struct { double q[9], v[9], t; double dq[NV][9], dv[NV][9], dt[NV]; } St;
static double M3[3], Bc, dB[NV], MF; static int TAN=1;
static const int PI[3]={0,0,1},PJ[3]={1,2,2};
static inline double kin(const St*s){double K=0;for(int i=0;i<3;i++)for(int c=0;c<3;c++)K+=0.5*M3[i]*s->v[3*i+c]*s->v[3*i+c];return K;}
static double acc(const St*s,double*a,double*rmin){
  double U=0; for(int i=0;i<9;i++)a[i]=0; double rm=1e300;
  for(int p=0;p<3;p++){int i=PI[p],j=PJ[p]; double d[3],r2=0; for(int c=0;c<3;c++){d[c]=s->q[3*j+c]-s->q[3*i+c];r2+=d[c]*d[c];}
    double r=sqrt(r2),r3=r2*r; if(r<rm)rm=r; U+=M3[i]*M3[j]/r;
    for(int c=0;c<3;c++){a[3*i+c]+=M3[j]*d[c]/r3;a[3*j+c]-=M3[i]*d[c]/r3;}}
  if(rmin)*rmin=rm; return U;}
static void drift(St*s,double h){
  double K=kin(s),D=K+Bc,tau=h/D;
  if(TAN){
    for(int k=0;k<NV;k++){ double dK=0; for(int i=0;i<3;i++)for(int c=0;c<3;c++)dK+=M3[i]*s->v[3*i+c]*s->dv[k][3*i+c];
      double dtau=-h*(dK+dB[k])/(D*D);
      for(int i=0;i<9;i++)s->dq[k][i]+=tau*s->dv[k][i]+s->v[i]*dtau; s->dt[k]+=dtau; }
  }
  for(int i=0;i<9;i++)s->q[i]+=tau*s->v[i]; s->t+=tau; }
static void kick(St*s,double h,double*rmin){
  double a[9]; double U=acc(s,a,rmin); double f=h/U;
  if(TAN){
    double rr[3][3],r3[3],r5[3];
    for(int p=0;p<3;p++){int i=PI[p],j=PJ[p]; double r2=0; for(int c=0;c<3;c++){rr[p][c]=s->q[3*j+c]-s->q[3*i+c];r2+=rr[p][c]*rr[p][c];}
      double r=sqrt(r2); r3[p]=r2*r; r5[p]=r3[p]*r2; }
    for(int k=0;k<NV;k++){ double da[9]={0,0,0,0,0,0,0,0,0}; double dU=0;
      for(int i=0;i<3;i++)for(int c=0;c<3;c++)dU+=M3[i]*a[3*i+c]*s->dq[k][3*i+c];
      for(int p=0;p<3;p++){int i=PI[p],j=PJ[p]; double e[3],dot=0; for(int c=0;c<3;c++){e[c]=s->dq[k][3*j+c]-s->dq[k][3*i+c];dot+=rr[p][c]*e[c];}
        for(int c=0;c<3;c++){double g=e[c]/r3[p]-3*rr[p][c]*dot/r5[p]; da[3*i+c]+=M3[j]*g; da[3*j+c]-=M3[i]*g;}}
      double df=-h*dU/(U*U);
      for(int i=0;i<9;i++)s->dv[k][i]+=f*da[i]+a[i]*df; }
  }
  for(int i=0;i<9;i++)s->v[i]+=f*a[i]; }
static const double W[7]={0.102799849391985,-1.96061023297549,1.93813913762276,-0.158240635368243,-1.44485223686048,0.253693336566229,0.914844246229740};
static double Wall[15]; static int winit=0;
static void initw(void){double s=0;for(int i=0;i<7;i++)s+=W[i];double w0=1-2*s;for(int i=0;i<7;i++){Wall[i]=W[6-i];Wall[14-i]=W[6-i];}Wall[7]=w0;winit=1;}
static void step(St*s,double h,double*rmin){
  if(!winit)initw(); double rm=1e300,r;
  drift(s,0.5*h*Wall[0]);
  for(int k=0;k<15;k++){kick(s,h*Wall[k],&r);if(r<rm)rm=r;
    if(k<14)drift(s,0.5*h*(Wall[k]+Wall[k+1])); else drift(s,0.5*h*Wall[14]);}
  if(rmin&&rm<*rmin)*rmin=rm;}
static double choose_h(const St*s,double h0){
  double d[3]; for(int p=0;p<3;p++){int i=PI[p],j=PJ[p];double r2=0;for(int c=0;c<3;c++){double e=s->q[3*j+c]-s->q[3*i+c];r2+=e*e;}d[p]=sqrt(r2);}
  int c0=0; if(d[1]<d[c0])c0=1; if(d[2]<d[c0])c0=2; double d2=1e300; for(int p=0;p<3;p++) if(p!=c0&&d[p]<d2)d2=d[p];
  int i=PI[c0],j=PJ[c0]; double v2=0; for(int c=0;c<3;c++){double e=s->v[3*j+c]-s->v[3*i+c];v2+=e*e;}
  double mu=M3[i]+M3[j]; double eb=0.5*v2-mu/d[c0]; double a=(eb!=0)?-mu/(2*eb):1e300;
  double sc=d2; if(a>0&&25*a<sc)sc=25*a; return h0*MF*sqrt(sc);}
// x0[18]; m[3]; returns xend[18], Mono[324] (row-major d xend_i / d x0_k); info[0]=rmin, info[2]=#steps (-1: failure)
void flow3(const double*x0,const double*m,double h0,double T,int tan,double*xend,double*Mono,double*info){
  St s; memset(&s,0,sizeof(St)); memcpy(s.q,x0,9*sizeof(double)); memcpy(s.v,x0+9,9*sizeof(double));
  for(int i=0;i<3;i++)M3[i]=m[i]; double a[9]; double U=acc(&s,a,0); Bc=U-kin(&s); MF=pow((m[0]+m[1]+m[2])/3.0,1.5);
  for(int k=0;k<NV;k++){ if(k<9)s.dq[k][k]=1; else s.dv[k][k-9]=1;
    double dE=0; for(int i=0;i<3;i++)for(int c=0;c<3;c++)dE+=M3[i]*s.v[3*i+c]*s.dv[k][3*i+c]-M3[i]*a[3*i+c]*s.dq[k][3*i+c];
    dB[k]=-dE; }
  double rm=1e300; long ns=0; int tan0=tan;
  TAN=tan0;
  long nsmax=(long)(3e5+45.0*T/h0);
  while(1){ St p=s; double h=choose_h(&s,h0); step(&s,h,&rm); ns++;
    if(ns>nsmax||!(h>0)||!(s.t==s.t)){ info[0]=rm; info[1]=-1; info[2]=-1; TAN=1; return; }
    if(s.t>=T){ double lo=0,hi=1; St z;
      TAN=0; for(int it=0;it<70;it++){double lam=0.5*(lo+hi); z=p; double rr=1e300; step(&z,lam*h,&rr); if(z.t<T)lo=lam;else hi=lam; if(hi-lo<1e-15)break;}
      TAN=tan0; z=p; double rr=1e300; step(&z,0.5*(lo+hi)*h,&rr); if(rr<rm)rm=rr;
      double ac[9]; acc(&z,ac,0); double dt=T-z.t;
      for(int i=0;i<9;i++){xend[i]=z.q[i]+dt*z.v[i]; xend[9+i]=z.v[i]+dt*ac[i];}
      if(tan0) for(int k=0;k<NV;k++){ for(int i=0;i<9;i++){ Mono[18*i+k]=z.dq[k][i]-z.v[i]*z.dt[k]; Mono[18*(9+i)+k]=z.dv[k][i]-ac[i]*z.dt[k]; } }
      info[0]=rm; info[1]=0; info[2]=(double)ns; TAN=1; return; }
  } }
