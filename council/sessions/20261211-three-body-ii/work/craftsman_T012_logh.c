// CRAFTSMAN T012: planar three-body integrator.
// Logarithmic-Hamiltonian leapfrog (Mikkola-Tanikawa / Preto-Tremaine: exact two-body orbits, regular at binary
// close approaches) + Yoshida 8th-order composition (solution D), scale-invariant step h = h0*sqrt(local scale).
// Syzygy detection = sign changes of the signed area, with a sub-step scan whenever an eccentric close pair passes
// its pericentre inside a step (the "whip": two syzygies within a fictitious-time interval ~ sqrt(1-e)).
// Build: gcc -O3 -shared -fPIC -o craftsman_T012_logh.so craftsman_T012_logh.c -lm
#include <math.h>
#include <string.h>
typedef struct { double q[6], v[6], t; } St;
static double M3[3], Bc, MF;
static inline double kin(const St*s){double K=0;for(int i=0;i<3;i++)K+=0.5*M3[i]*(s->v[2*i]*s->v[2*i]+s->v[2*i+1]*s->v[2*i+1]);return K;}
static inline double pot_acc(const St*s,double*a,double*rmin){
  double U=0; for(int i=0;i<6;i++)a[i]=0; double rm=1e300;
  for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){
    double dx=s->q[2*j]-s->q[2*i],dy=s->q[2*j+1]-s->q[2*i+1];
    double r2=dx*dx+dy*dy,r=sqrt(r2),r3=r2*r; if(r<rm)rm=r;
    U+=M3[i]*M3[j]/r;
    a[2*i]+=M3[j]*dx/r3;a[2*i+1]+=M3[j]*dy/r3;a[2*j]-=M3[i]*dx/r3;a[2*j+1]-=M3[i]*dy/r3;}
  if(rmin)*rmin=rm; return U;}
static inline void drift(St*s,double h){double dt=h/(kin(s)+Bc);for(int i=0;i<6;i++)s->q[i]+=dt*s->v[i];s->t+=dt;}
static inline void kick(St*s,double h,double*rmin){double a[6];double U=pot_acc(s,a,rmin);double f=h/U;for(int i=0;i<6;i++)s->v[i]+=f*a[i];}
static const double W[7]={0.102799849391985,-1.96061023297549,1.93813913762276,-0.158240635368243,-1.44485223686048,0.253693336566229,0.914844246229740};
static double Wall[15]; static int winit=0;
static void initw(void){double s=0;for(int i=0;i<7;i++)s+=W[i];double w0=1-2*s;for(int i=0;i<7;i++){Wall[i]=W[6-i];Wall[14-i]=W[6-i];}Wall[7]=w0;winit=1;}
static void step(St*s,double h,double*rmin){
  if(!winit)initw(); double rm=1e300,r;
  drift(s,0.5*h*Wall[0]);
  for(int k=0;k<15;k++){kick(s,h*Wall[k],&r);if(r<rm)rm=r;
    if(k<14)drift(s,0.5*h*(Wall[k]+Wall[k+1])); else drift(s,0.5*h*Wall[14]);}
  if(rmin&&rm<*rmin)*rmin=rm;}
static inline double area(const St*s){return (s->q[2]-s->q[0])*(s->q[5]-s->q[1])-(s->q[3]-s->q[1])*(s->q[4]-s->q[0]);}
static void setup(const St*s,const double*m){for(int i=0;i<3;i++)M3[i]=m[i];double a[6];double U=pot_acc(s,a,0);Bc=U-kin(s);MF=pow((m[0]+m[1]+m[2])/3.0,1.5);}
static const int PI_[3]={0,0,1}, PJ_[3]={1,2,2};
// closest pair data: index, d1, d2, r.v, osculating a (signed), e, ds/du
static void pairinfo(const St*s,int*pc,double*d1,double*d2,double*rv,double*aosc,double*ecc,double*dsdu){
  double d[3]; for(int p=0;p<3;p++){int i=PI_[p],j=PJ_[p];d[p]=hypot(s->q[2*j]-s->q[2*i],s->q[2*j+1]-s->q[2*i+1]);}
  int c=0; if(d[1]<d[c])c=1; if(d[2]<d[c])c=2; double dd2=1e300; for(int p=0;p<3;p++) if(p!=c&&d[p]<dd2)dd2=d[p];
  int i=PI_[c],j=PJ_[c]; double rx=s->q[2*j]-s->q[2*i],ry=s->q[2*j+1]-s->q[2*i+1],vx=s->v[2*j]-s->v[2*i],vy=s->v[2*j+1]-s->v[2*i+1];
  double mu=M3[i]+M3[j]; double eb=0.5*(vx*vx+vy*vy)-mu/d[c]; double l=rx*vy-ry*vx;
  double a=(eb!=0)?-mu/(2*eb):1e300; double e2=1+2*eb*l*l/(mu*mu); if(e2<0)e2=0;
  *pc=c;*d1=d[c];*d2=dd2;*rv=rx*vx+ry*vy;*aosc=a;*ecc=sqrt(e2);*dsdu=M3[i]*M3[j]*sqrt(fabs(a)/mu);}
static double choose_h(const St*s,double h0){int c;double d1,d2,rv,a,e,dsdu;pairinfo(s,&c,&d1,&d2,&rv,&a,&e,&dsdu);
  double sc=d2; if(a>0&&25*a<sc)sc=25*a; return h0*MF*sqrt(sc);}
static double refine(const St*p,double h,double lo,double hi,double flo,double fhi,St*zout){
  St z=*p; for(int it=0;it<80;it++){double lam=lo-flo*(hi-lo)/(fhi-flo); if(it%3==2||!(lam>lo&&lam<hi))lam=0.5*(lo+hi);
    z=*p; double rr=1e300; step(&z,lam*h,&rr); double f=area(&z);
    if(f==0){break;} if((f>0)==(flo>0)){lo=lam;flo=f;}else{hi=lam;fhi=f;}
    if(hi-lo<1e-14)break;}
  if(zout)*zout=z; return z.t;}
// one step of fictitious length h with syzygy detection. sgn: last nonzero sign of the area (0 if unknown). returns #zeros.
static long NSUBTOT=0, COLL=0;
static int step_detect(St*s,double h,double*tz,int maxz,double*rm,int*sgn){
  St p=*s; int c;double d1,d2,rv0,a,e,dsdu; pairinfo(&p,&c,&d1,&d2,&rv0,&a,&e,&dsdu);
  double rstep=1e300; step(s,h,&rstep);
  double dA=area(s); int s1=(dA>0)-(dA<0); int nz=0;
  // whip test for the pair that was closest at the start
  int i=PI_[c],j=PJ_[c]; double rx=s->q[2*j]-s->q[2*i],ry=s->q[2*j+1]-s->q[2*i+1],vx=s->v[2*j]-s->v[2*i],vy=s->v[2*j+1]-s->v[2*i+1];
  double rv1=rx*vx+ry*vy; int whip=0; long N=1;
  // physical minimum distance: step end points, and the osculating pericentre when the closest pair passes it
  { int c1;double e1,e2_,e3,e4,e5,e6; pairinfo(s,&c1,&e1,&e2_,&e3,&e4,&e5,&e6); double pm=d1<e1?d1:e1;
    if(rv0<0&&rv1>=0){ double pr=fabs(a)*fabs(1-e); if(pr<pm)pm=pr; }
    if(rm&&pm<*rm)*rm=pm; }
  if(rv0<0&&rv1>=0&&d1<d2&&e>0.5){ double du=fabs(h)/dsdu; double w=sqrt(fabs(1-e));
    if(w<3e-7){ // numerically a collision of the pair: counted as one syzygy (limit of the double syzygy of the whip)
      *s=*s; tz[0]=0.5*(p.t+s->t); *sgn=s1!=0?s1:*sgn; COLL++; return 1; }
    double n=du/(0.2*w); if(n>1.5){whip=1; N=(long)ceil(n); if(N>2000000)N=2000000;} }
  if(whip){ St z=p; double hs=h/N; int sg=*sgn; NSUBTOT+=N;
    for(long k=0;k<N;k++){ St zp=z; double rr=1e300; step(&z,hs,&rr); double f=area(&z); int sf=(f>0)-(f<0);
      if(sg==0){sg=sf;continue;}
      if(sf!=0&&sf!=sg){ double fp=area(&zp); if(fp==0)fp=sg*1e-300; double t0=refine(&zp,hs,0,1,fp,f,0); if(nz<maxz)tz[nz]=t0; nz++; sg=sf; } }
    *s=z; *sgn=sg; return nz; }
  if(*sgn==0){*sgn=s1;return 0;}
  if(s1!=0&&s1!=*sgn){ double fp=area(&p); if(fp==0)fp=(*sgn)*1e-300; double t0=refine(&p,h,0,1,fp,dA,0); tz[0]=t0; nz=1; *sgn=s1; }
  return nz; }
// first syzygy strictly after the start. returns its time; -1: tmax reached; -3: E>=0; -4: too many steps.
double first_zero(const double*x0,const double*m,double h0,double tmax,double rcrit,double*rminout,double*xzero){
  St s; memcpy(s.q,x0,6*sizeof(double)); memcpy(s.v,x0+6,6*sizeof(double)); s.t=0; setup(&s,m);
  if(!(Bc>0)) return -3; double rm=1e300; double d0=area(&s); int sgn=(d0>0)-(d0<0); long n=0; double tz[8];
  while(s.t<tmax){ double h=choose_h(&s,h0); int nz=step_detect(&s,h,tz,8,&rm,&sgn); n++; if(n>50000000) return -4;
    if(nz>0){ if(rminout)*rminout=rm; return tz[0]; }
    }
  if(rminout)*rminout=rm; return -1;}
// integrate to time T exactly, recording syzygy times.  returns number of syzygies in (0,T].
long scan(const double*x0,const double*m,double h0,double T,double*tzo,long nmax,double*xend,double*rminout){
  St s; memcpy(s.q,x0,6*sizeof(double)); memcpy(s.v,x0+6,6*sizeof(double)); s.t=0; setup(&s,m);
  double rm=1e300; double d0=area(&s); int sgn=(d0>0)-(d0<0); long nz=0; double tz[64];
  while(1){ St p=s; int sg0=sgn; double h=choose_h(&s,h0); int k=step_detect(&s,h,tz,64,&rm,&sgn);
    if(s.t>=T){ double lo=0,hi=1; St z;
      for(int it=0;it<70;it++){double lam=0.5*(lo+hi); z=p; double rr=1e300; step(&z,lam*h,&rr); if(z.t<T)lo=lam;else hi=lam; if(hi-lo<1e-15)break;}
      s=p; sgn=sg0; k=step_detect(&s,0.5*(lo+hi)*h,tz,64,&rm,&sgn);
      for(int i=0;i<k;i++){ if(nz<nmax)tzo[nz]=tz[i]; nz++; }
      memcpy(xend,s.q,6*sizeof(double));memcpy(xend+6,s.v,6*sizeof(double)); if(rminout)*rminout=rm; return nz; }
    for(int i=0;i<k&&i<64;i++){ if(nz<nmax)tzo[nz]=tz[i]; nz++; } } }
// plain flow map to time T (no detection), for monodromy by finite differences
void flow(const double*x0,const double*m,double h0,double T,double*xend){
  St s; memcpy(s.q,x0,6*sizeof(double)); memcpy(s.v,x0+6,6*sizeof(double)); s.t=0; setup(&s,m); double rm=1e300;
  while(1){ St p=s; double h=choose_h(&s,h0); step(&s,h,&rm);
    if(s.t>=T){ double lo=0,hi=1; St z=s;
      for(int it=0;it<70;it++){double lam=0.5*(lo+hi); z=p; double rr=1e300; step(&z,lam*h,&rr); if(z.t<T)lo=lam;else hi=lam; if(hi-lo<1e-15)break;}
      // linear correction to hit T exactly
      double a[6]; pot_acc(&z,a,0); double dt=T-z.t; for(int i=0;i<6;i++){z.q[i]+=dt*z.v[i];z.v[i]+=dt*a[i];}
      memcpy(xend,z.q,6*sizeof(double));memcpy(xend+6,z.v,6*sizeof(double)); return; } } }
void gap_batch(const double*X,long n,const double*m,double h0,double tmax,double rcrit,double*out,double*rmins){
  for(long i=0;i<n;i++){ double x[12]; memcpy(x,X+12*i,12*sizeof(double)); double r1=1e300,r2=1e300;
    double tp=first_zero(x,m,h0,tmax,rcrit,&r1,0);
    if(tp<0){out[i]=tp;rmins[i]=r1;continue;}
    for(int k=6;k<12;k++)x[k]=-x[k];
    double tm=first_zero(x,m,h0,tmax,rcrit,&r2,0);
    if(tm<0){out[i]=tm;rmins[i]=r2;continue;}
    out[i]=tp+tm; rmins[i]=r1<r2?r1:r2; } }
void brake_batch(const double*X,long n,const double*m,double h0,double tmax,double rcrit,double*out,double*rmins){
  for(long i=0;i<n;i++){ double r1=1e300; double tp=first_zero(X+12*i,m,h0,tmax,rcrit,&r1,0); out[i]=tp<0?tp:2*tp; rmins[i]=r1; } }
long nsubtot(void){return NSUBTOT;}
long ncoll(void){return COLL;}
// record (t, Omega^2) along a solution (equal or unequal masses, formula valid at L=0):
// Omega^2 = Q - U/I + 6 (K - I'^2/(8I))/I,   I, I' in the centre-of-mass frame.
long track(const double*x0,const double*m,double h0,double T,double*tb,double*ob,long nmax){
  St s; memcpy(s.q,x0,6*sizeof(double)); memcpy(s.v,x0+6,6*sizeof(double)); s.t=0; setup(&s,m); double rm=1e300; long n=0;
  while(n<nmax){
    double Mt=M3[0]+M3[1]+M3[2],cx=0,cy=0,px=0,py=0;
    for(int i=0;i<3;i++){cx+=M3[i]*s.q[2*i];cy+=M3[i]*s.q[2*i+1];px+=M3[i]*s.v[2*i];py+=M3[i]*s.v[2*i+1];}
    cx/=Mt;cy/=Mt;px/=Mt;py/=Mt; double I=0,dI=0,K=0,U=0,Q=0;
    for(int i=0;i<3;i++){double x=s.q[2*i]-cx,y=s.q[2*i+1]-cy,vx=s.v[2*i]-px,vy=s.v[2*i+1]-py;I+=M3[i]*(x*x+y*y);dI+=2*M3[i]*(x*vx+y*vy);K+=0.5*M3[i]*(vx*vx+vy*vy);}
    for(int i=0;i<3;i++)for(int j=i+1;j<3;j++){double r=hypot(s.q[2*j]-s.q[2*i],s.q[2*j+1]-s.q[2*i+1]);U+=M3[i]*M3[j]/r;Q+=(M3[i]+M3[j])/(r*r*r);}
    tb[n]=s.t; ob[n]=Q-U/I+6*(K-dI*dI/(8*I))/I; n++;
    if(s.t>=T)break;
    double h=choose_h(&s,h0); step(&s,h,&rm); }
  return n; }

/* local minima of K/U along the orbit (candidates for a second brake instant): records (t, K/U) at step resolution */
long kmins(const double*x0,const double*m,double h0,double T,double*tb,double*kb,long nmax){
  St s; memcpy(s.q,x0,6*sizeof(double)); memcpy(s.v,x0+6,6*sizeof(double)); s.t=0; setup(&s,m); double rm=1e300; long n=0;
  double r0=1e300,r1=1e300,t1=0; double a[6];
  while(s.t<T && n<nmax){
    double h=choose_h(&s,h0); step(&s,h,&rm);
    double r2=kin(&s)/pot_acc(&s,a,0);
    if(r1<r0 && r1<=r2){tb[n]=t1;kb[n]=r1;n++;}
    r0=r1;r1=r2;t1=s.t; }
  return n; }
