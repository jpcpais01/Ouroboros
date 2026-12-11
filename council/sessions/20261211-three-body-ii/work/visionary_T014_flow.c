/* VISIONARY T014: planar three-body flow for U = sum m_i m_j / r^alpha, with tangent map
   (12 state columns + 3 mass columns) and the share quadratures W = int (K_k, U_k) dt.
   8th-order symmetric composition (Yoshida triple jump of leapfrog), fixed step.
   The extended system (q, v, W) is split into two exactly solvable parts, so W has the same order. */
#include <math.h>
#include <string.h>
#define NC 15
static void drift(double *q, double *v, double *W, const double *m, double *dq, double *dv, double h, int tg){
    for(int i=0;i<6;i++) q[i]+=h*v[i];
    for(int k=0;k<3;k++) W[k]+=h*0.5*m[k]*(v[2*k]*v[2*k]+v[2*k+1]*v[2*k+1]);
    if(tg) for(int i=0;i<6*NC;i++) dq[i]+=h*dv[i];
}
static void kick(double *q, double *v, double *W, const double *m, double al, double *dq, double *dv, double h, int tg){
    for(int i=0;i<3;i++) for(int j=i+1;j<3;j++){
        double dx=q[2*j]-q[2*i], dy=q[2*j+1]-q[2*i+1];
        double r2=dx*dx+dy*dy, ra=pow(r2,-0.5*al);          /* r^-alpha */
        double f=al*ra/r2;                                    /* alpha r^-(alpha+2) */
        double u=m[i]*m[j]*ra;
        W[3+i]+=h*u; W[3+j]+=h*u;
        v[2*i]+=h*m[j]*f*dx; v[2*i+1]+=h*m[j]*f*dy;
        v[2*j]-=h*m[i]*f*dx; v[2*j+1]-=h*m[i]*f*dy;
        if(tg){
            for(int c=0;c<NC;c++){
                double ex=dq[(2*j)*NC+c]-dq[(2*i)*NC+c], ey=dq[(2*j+1)*NC+c]-dq[(2*i+1)*NC+c];
                double dot=(dx*ex+dy*ey)*(al+2.0)/r2;
                double gx=f*(ex-dot*dx), gy=f*(ey-dot*dy);
                dv[(2*i)*NC+c]+=h*m[j]*gx; dv[(2*i+1)*NC+c]+=h*m[j]*gy;
                dv[(2*j)*NC+c]-=h*m[i]*gx; dv[(2*j+1)*NC+c]-=h*m[i]*gy;
            }
            /* mass columns: d a_i / d m_j = f d ,  d a_j / d m_i = -f d */
            dv[(2*i)*NC+12+j]+=h*f*dx; dv[(2*i+1)*NC+12+j]+=h*f*dy;
            dv[(2*j)*NC+12+i]-=h*f*dx; dv[(2*j+1)*NC+12+i]-=h*f*dy;
        }
    }
}
/* y = (q[6], v[6]); tang = 12 x 15 row-major (d y_T / d (y_0, m)); W[6] */
void flow(const double *y0, const double *m, double al, double T, int N, int tg, double *yT, double *W, double *tang){
    double q[6], v[6], dq[6*NC], dv[6*NC];
    memcpy(q,y0,48); memcpy(v,y0+6,48); memset(W,0,48);
    memset(dq,0,sizeof dq); memset(dv,0,sizeof dv);
    if(tg){ for(int i=0;i<6;i++){ dq[i*NC+i]=1.0; dv[i*NC+6+i]=1.0; } }
    double c[27]; int n=1; c[0]=1.0;
    for(int k=1;k<=3;k++){
        double g=1.0/(2.0-pow(2.0,1.0/(2*k+1))), g0=1.0-2.0*g, t[27];
        for(int a=0;a<n;a++){ t[a]=g*c[a]; t[n+a]=g0*c[a]; t[2*n+a]=g*c[a]; }
        n*=3; memcpy(c,t,n*sizeof(double));
    }
    double h=T/N;
    for(int s=0;s<N;s++) for(int a=0;a<27;a++){
        double hh=h*c[a];
        drift(q,v,W,m,dq,dv,0.5*hh,tg);
        kick(q,v,W,m,al,dq,dv,hh,tg);
        drift(q,v,W,m,dq,dv,0.5*hh,tg);
    }
    memcpy(yT,q,48); memcpy(yT+6,v,48);
    if(tg){ memcpy(tang,dq,sizeof dq); memcpy(tang+6*NC,dv,sizeof dv); }
}
