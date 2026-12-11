// CRAFTSMAN T013: planar three-body flow WITH its tangent map (monodromy), any masses.
// Integrator: logarithmic-Hamiltonian leapfrog (regular at binary close approaches) + Yoshida 8th-order composition,
// as in craftsman_T012_logh.c.  The tangent map is the exact derivative of every drift and kick:
//   drift(h): tau = h/(K+B), q += tau v, t += tau      =>  dq += tau dv + v dtau,  dt += dtau,  dtau = -h (dK + dB)/(K+B)^2
//   kick(h):  f = h/U, v += f a                         =>  dv += f (Hess dq) + a df,           df = -h dU/U^2
// with B = -E (so dB = -dE, constant along each tangent vector), dK = sum m v.dv, dU = sum m_i a_i.dq_i.
// The flow is stopped at physical time T; the fixed-time tangent is  dx(T) = dx(s_end) - xdot * dt(s_end).
// Also carried: the 6 vertical (out-of-plane) variations  zeta_i'' = sum_j m_j (zeta_j - zeta_i)/r_ij^3
// (they do not change K, U, t to first order), and quadratures int K_k dt, int U_k dt (k=1..3) for the mass shares.
// Build: gcc -O3 -shared -fPIC -o craftsman_T013_var.so craftsman_T013_var.c -lm
#include <math.h>
#include <string.h>
#define NV 12
typedef struct { double q[6], v[6], t; double dq[NV][6], dv[NV][6], dt[NV]; double z[6][3], w[6][3]; double IK[3], IU[3]; } St;
static double M3[3], Bc, dB[NV], MF; static int TAN=1;
static inline double kin(const St*s){double K=0;for(int i=0;i<3;i++)K+=0.5*M3[i]*(s->v[2*i]*s->v[2*i]+s->v[2*i+1]*s->v[2*i+1]);return K;}
static double acc(const St*s,double*a,double*rmin){
  double U=0; for(int i=0;i<6;i++)a[i]=0; double rm=1e300;
  for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){
    double dx=s->q[2*j]-s->q[2*i],dy=s->q[2*j+1]-s->q[2*i+1];
    double r2=dx*dx+dy*dy,r=sqrt(r2),r3=r2*r; if(r<rm)rm=r;
    U+=M3[i]*M3[j]/r;
    a[2*i]+=M3[j]*dx/r3;a[2*i+1]+=M3[j]*dy/r3;a[2*j]-=M3[i]*dx/r3;a[2*j+1]-=M3[i]*dy/r3;}
  if(rmin)*rmin=rm; return U;}
static void drift(St*s,double h){
  double K=kin(s),D=K+Bc,tau=h/D;
  if(TAN){
    for(int k=0;k<NV;k++){ double dK=0; for(int i=0;i<3;i++)dK+=M3[i]*(s->v[2*i]*s->dv[k][2*i]+s->v[2*i+1]*s->dv[k][2*i+1]);
      double dtau=-h*(dK+dB[k])/(D*D);
      for(int i=0;i<6;i++)s->dq[k][i]+=tau*s->dv[k][i]+s->v[i]*dtau; s->dt[k]+=dtau; }
    for(int k=0;k<6;k++)for(int i=0;i<3;i++)s->z[k][i]+=tau*s->w[k][i];
    for(int i=0;i<3;i++)s->IK[i]+=tau*0.5*M3[i]*(s->v[2*i]*s->v[2*i]+s->v[2*i+1]*s->v[2*i+1]);
  }
  for(int i=0;i<6;i++)s->q[i]+=tau*s->v[i]; s->t+=tau; }
static void kick(St*s,double h,double*rmin){
  double a[6]; double U=acc(s,a,rmin); double f=h/U;
  if(TAN){
    // pair data
    double rx[3],ry[3],r3[3],r5[3]; static const int PI[3]={0,0,1},PJ[3]={1,2,2};
    for(int p=0;p<3;p++){int i=PI[p],j=PJ[p]; rx[p]=s->q[2*j]-s->q[2*i]; ry[p]=s->q[2*j+1]-s->q[2*i+1]; double r2=rx[p]*rx[p]+ry[p]*ry[p],r=sqrt(r2); r3[p]=r2*r; r5[p]=r3[p]*r2;
      double u=M3[i]*M3[j]/r; s->IU[i]+=f*u; s->IU[j]+=f*u; }   // dt = f*U... see note below
    for(int k=0;k<NV;k++){ double da[6]={0,0,0,0,0,0}; double dU=0;
      for(int i=0;i<3;i++)dU+=M3[i]*(a[2*i]*s->dq[k][2*i]+a[2*i+1]*s->dq[k][2*i+1]);
      for(int p=0;p<3;p++){int i=PI[p],j=PJ[p]; double ex=s->dq[k][2*j]-s->dq[k][2*i],ey=s->dq[k][2*j+1]-s->dq[k][2*i+1];
        double dot=rx[p]*ex+ry[p]*ey; double gx=ex/r3[p]-3*rx[p]*dot/r5[p], gy=ey/r3[p]-3*ry[p]*dot/r5[p];
        da[2*i]+=M3[j]*gx;da[2*i+1]+=M3[j]*gy;da[2*j]-=M3[i]*gx;da[2*j+1]-=M3[i]*gy;}
      double df=-h*dU/(U*U);
      for(int i=0;i<6;i++)s->dv[k][i]+=f*da[i]+a[i]*df; }
    for(int k=0;k<6;k++){ double dw[3]={0,0,0};
      for(int p=0;p<3;p++){int i=PI[p],j=PJ[p]; double e=(s->z[k][j]-s->z[k][i])/r3[p]; dw[i]+=M3[j]*e; dw[j]-=M3[i]*e;}
      for(int i=0;i<3;i++)s->w[k][i]+=f*dw[i]; }
  }
  for(int i=0;i<6;i++)s->v[i]+=f*a[i]; }
// note on the quadratures: in the kick of fictitious length h the physical time weight of the potential is h/U (the
// same splitting weight the drift uses for K, h/(K+B)); the two agree to the order of the scheme on the energy surface.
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
  static const int PI[3]={0,0,1},PJ[3]={1,2,2};
  double d[3]; for(int p=0;p<3;p++){int i=PI[p],j=PJ[p];d[p]=hypot(s->q[2*j]-s->q[2*i],s->q[2*j+1]-s->q[2*i+1]);}
  int c=0; if(d[1]<d[c])c=1; if(d[2]<d[c])c=2; double d2=1e300; for(int p=0;p<3;p++) if(p!=c&&d[p]<d2)d2=d[p];
  int i=PI[c],j=PJ[c]; double vx=s->v[2*j]-s->v[2*i],vy=s->v[2*j+1]-s->v[2*i+1];
  double mu=M3[i]+M3[j]; double eb=0.5*(vx*vx+vy*vy)-mu/d[c]; double a=(eb!=0)?-mu/(2*eb):1e300;
  double sc=d2; if(a>0&&25*a<sc)sc=25*a; return h0*MF*sqrt(sc);}
static inline double area(const St*s){return (s->q[2]-s->q[0])*(s->q[5]-s->q[1])-(s->q[3]-s->q[1])*(s->q[4]-s->q[0]);}
// x0[12] = (q,v); m[3]; returns xend[12], Mono[144] (row-major d xend_i / d x0_k), Vert[36] (state order zeta1..3, w1..3),
// quad[6] = int K_k dt, int U_k dt; info[0] = rmin, info[1] = number of sign changes of the signed area (n_raw), info[2] = #steps
void flowvar(const double*x0,const double*m,double h0,double T,double*xend,double*Mono,double*Vert,double*quad,double*info){
  St s; memset(&s,0,sizeof(St)); memcpy(s.q,x0,6*sizeof(double)); memcpy(s.v,x0+6,6*sizeof(double));
  for(int i=0;i<3;i++)M3[i]=m[i]; double a[6]; double U=acc(&s,a,0); Bc=U-kin(&s); MF=pow((m[0]+m[1]+m[2])/3.0,1.5);
  for(int k=0;k<NV;k++){ if(k<6)s.dq[k][k]=1; else s.dv[k][k-6]=1;
    double dE=0; for(int i=0;i<3;i++)dE+=M3[i]*(s.v[2*i]*s.dv[k][2*i]+s.v[2*i+1]*s.dv[k][2*i+1])-M3[i]*(a[2*i]*s.dq[k][2*i]+a[2*i+1]*s.dq[k][2*i+1]);
    dB[k]=-dE; }
  for(int k=0;k<6;k++){ if(k<3)s.z[k][k]=1; else s.w[k][k-3]=1; }
  double rm=1e300; long ns=0, nz=0; double A0=area(&s); int sg=(A0>0)-(A0<0);
  TAN=1;
  long nsmax=(long)(3e5+45.0*T/h0);
  while(1){ St p=s; double h=choose_h(&s,h0); step(&s,h,&rm); ns++;
    if(ns>nsmax||!(h>0)||!(s.t==s.t)){ info[0]=rm; info[1]=-1; info[2]=-1; return; }
    if(s.t>=T){ double lo=0,hi=1; St z;
      TAN=0; for(int it=0;it<70;it++){double lam=0.5*(lo+hi); z=p; double rr=1e300; step(&z,lam*h,&rr); if(z.t<T)lo=lam;else hi=lam; if(hi-lo<1e-15)break;}
      TAN=1; z=p; double rr=1e300; step(&z,0.5*(lo+hi)*h,&rr); if(rr<rm)rm=rr;
      double A1=area(&z); int s1=(A1>0)-(A1<0); if(s1!=0&&sg!=0&&s1!=sg)nz++;
      double ac[6]; acc(&z,ac,0); double dt=T-z.t;
      for(int i=0;i<6;i++){xend[i]=z.q[i]+dt*z.v[i]; xend[6+i]=z.v[i]+dt*ac[i];}
      for(int k=0;k<NV;k++){ for(int i=0;i<6;i++){ Mono[12*i+k]=z.dq[k][i]-z.v[i]*z.dt[k]; Mono[12*(6+i)+k]=z.dv[k][i]-ac[i]*z.dt[k]; } }
      for(int k=0;k<6;k++)for(int i=0;i<3;i++){ Vert[6*i+k]=z.z[k][i]; Vert[6*(3+i)+k]=z.w[k][i]; }
      for(int i=0;i<3;i++){quad[i]=z.IK[i];quad[3+i]=z.IU[i];}
      info[0]=rm; info[1]=(double)nz; info[2]=(double)ns; return; }
    double A1=area(&s); int s1=(A1>0)-(A1<0); if(s1!=0){ if(sg!=0&&s1!=sg)nz++; sg=s1; }
  } }
