// CRAFTSMAN T018: same integrator as craftsman_T013_var.c, plus a per-step record of the Dirichlet block
// B(t) = d q(t) / d v(0) (6x6, fixed physical time) for counting conjugate instants (Morse index theorem).
// Build: gcc -O3 -shared -fPIC -o craftsman_T018_traj.so craftsman_T018_traj.c -lm
#include "craftsman_T013_var.c"
// tarr[nmax], Barr[36*nmax] (row-major, B[i][j] = d q_i(t) / d v_j(0)); *nrec = number of records
void flowtraj(const double*x0,const double*m,double h0,double T,long nmax,double*tarr,double*Barr,double*nrec,double*xend,double*Mono){
  St s; memset(&s,0,sizeof(St)); memcpy(s.q,x0,6*sizeof(double)); memcpy(s.v,x0+6,6*sizeof(double));
  for(int i=0;i<3;i++)M3[i]=m[i]; double a[6]; double U=acc(&s,a,0); Bc=U-kin(&s); MF=pow((m[0]+m[1]+m[2])/3.0,1.5);
  for(int k=0;k<NV;k++){ if(k<6)s.dq[k][k]=1; else s.dv[k][k-6]=1;
    double dE=0; for(int i=0;i<3;i++)dE+=M3[i]*(s.v[2*i]*s.dv[k][2*i]+s.v[2*i+1]*s.dv[k][2*i+1])-M3[i]*(a[2*i]*s.dq[k][2*i]+a[2*i+1]*s.dq[k][2*i+1]);
    dB[k]=-dE; }
  double rm=1e300; long ns=0; TAN=1; *nrec=0;
  while(1){ St p=s; double h=choose_h(&s,h0); step(&s,h,&rm); ns++;
    if(ns>=nmax||!(h>0)||!(s.t==s.t)){ *nrec=-1; return; }
    if(s.t>=T){ double lo=0,hi=1; St z;
      TAN=0; for(int it=0;it<70;it++){double lam=0.5*(lo+hi); z=p; double rr=1e300; step(&z,lam*h,&rr); if(z.t<T)lo=lam;else hi=lam; if(hi-lo<1e-15)break;}
      TAN=1; z=p; double rr=1e300; step(&z,0.5*(lo+hi)*h,&rr);
      double ac[6]; acc(&z,ac,0); double dt=T-z.t;
      for(int i=0;i<6;i++){xend[i]=z.q[i]+dt*z.v[i]; xend[6+i]=z.v[i]+dt*ac[i];}
      for(int k=0;k<NV;k++){ for(int i=0;i<6;i++){ Mono[12*i+k]=z.dq[k][i]-z.v[i]*z.dt[k]; Mono[12*(6+i)+k]=z.dv[k][i]-ac[i]*z.dt[k]; } }
      tarr[ns-1]=T; for(int i=0;i<6;i++)for(int j=0;j<6;j++)Barr[36*(ns-1)+6*i+j]=Mono[12*i+6+j];
      *nrec=(double)ns; return; }
    tarr[ns-1]=s.t; for(int i=0;i<6;i++)for(int j=0;j<6;j++)Barr[36*(ns-1)+6*i+j]=s.dq[6+j][i]-s.v[i]*s.dt[6+j];
  } }
