// CRAFTSMAN T027: independent HIGH-PRECISION (IEEE binary128, 34 digits; NOT interval arithmetic) computation of Moore's eight
// and its full 18x18 monodromy, for the audit of VISIONARY's Theorem E (T023).  Nothing is shared with the VISIONARY's code:
//   integrator  = Gragg-Bulirsch-Stoer (modified midpoint, Aitken-Neville extrapolation in h^2, n = 2,4,...,2K), fixed step T/N;
//   unknowns    = (p1,p2,T) of the Euler-configuration initial condition q=(-1,0),(1,0),(0,0), v=(p1,p2),(p1,p2),(-2p1,-2p2);
//   Newton      = Gauss-Newton on the 12 planar closure equations with the variational Jacobian.
// usage: ./craftsman_T027_quad N K niter [p1 p2 T]   -> prints p1,p2,T, closure, state z (18) and M (18x18), 36 digits.
// Build: gcc -O2 -o craftsman_T027_quad craftsman_T027_quad.c -lquadmath -lm
#include <quadmath.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef __float128 Q;
#define NS 342            /* 18 state + 18*18 tangent (column k = d/dx0_k, stored P[i][k] at 18+18*i+k) */
static const int PI_[3]={0,0,1},PJ_[3]={1,2,2};
static void rhs(const Q*y,Q*f){
  Q a[9]={0},H[9][9]; memset(H,0,sizeof(H));
  for(int p=0;p<3;p++){int i=PI_[p],j=PJ_[p]; Q d[3],r2=0; for(int c=0;c<3;c++){d[c]=y[3*j+c]-y[3*i+c];r2+=d[c]*d[c];}
    Q r=sqrtq(r2),r3=r2*r,r5=r3*r2;
    for(int c=0;c<3;c++){a[3*i+c]+=d[c]/r3;a[3*j+c]-=d[c]/r3;}
    for(int c=0;c<3;c++)for(int e=0;e<3;e++){ Q g=((c==e)?1/r3:0)-3*d[c]*d[e]/r5;
      H[3*i+c][3*j+e]+=g; H[3*i+c][3*i+e]-=g; H[3*j+c][3*i+e]+=g; H[3*j+c][3*j+e]-=g; } }
  for(int i=0;i<9;i++){f[i]=y[9+i];f[9+i]=a[i];}
  for(int k=0;k<18;k++){ for(int i=0;i<9;i++){ f[18+18*i+k]=y[18+18*(9+i)+k]; Q s=0; for(int l=0;l<9;l++)s+=H[i][l]*y[18+18*l+k]; f[18+18*(9+i)+k]=s; } }
}
static void midpoint(const Q*y0,Q Hs,int n,Q*out){
  static Q z0[NS],z1[NS],f[NS]; Q h=Hs/n; memcpy(z0,y0,sizeof(Q)*NS); rhs(z0,f); for(int i=0;i<NS;i++)z1[i]=z0[i]+h*f[i];
  for(int m=1;m<n;m++){ rhs(z1,f); for(int i=0;i<NS;i++){Q t=z0[i]+2*h*f[i]; z0[i]=z1[i]; z1[i]=t;} }
  rhs(z1,f); for(int i=0;i<NS;i++)out[i]=0.5Q*(z1[i]+z0[i]+h*f[i]);
}
static int KK=14;
static void gbs(Q*y,Q Hs){
  static Q Tab[24][NS]; 
  for(int k=0;k<KK;k++){ int n=2*(k+1); midpoint(y,Hs,n,Tab[k]);
    for(int j=k-1;j>=0;j--){ Q nk=(Q)(2*(k+1)), nj=(Q)(2*(j+1)); Q fac=(nk*nk)/(nj*nj)-1;   // T_{j..k} = T_{j+1..k} + (T_{j+1..k}-T_{j..k-1})/((n_k/n_j)^2-1)
      for(int i=0;i<NS;i++)Tab[j][i]=Tab[j+1][i]+(Tab[j+1][i]-Tab[j][i])/fac; } }
  memcpy(y,Tab[0],sizeof(Q)*NS);
}
static void flow(const Q*z,Q T,int N,Q*zend,Q M[18][18]){
  static Q y[NS]; memset(y,0,sizeof(y)); for(int i=0;i<18;i++){y[i]=z[i];y[18+18*i+i]=1;}
  for(int s=0;s<N;s++)gbs(y,T/N);
  for(int i=0;i<18;i++){zend[i]=y[i];for(int k=0;k<18;k++)M[i][k]=y[18+18*i+k];}
}
static void pr(const char*name,Q x){char b[64];quadmath_snprintf(b,64,"%.36Qe",x);printf("%s %s\n",name,b);}
int main(int argc,char**argv){
  int N=atoi(argv[1]); KK=atoi(argv[2]); int nit=atoi(argv[3]);
  Q p1=strtoflt128(argc>4?argv[4]:"0.3471168881189269",0),p2=strtoflt128(argc>5?argv[5]:"0.5327249453880302",0),T=strtoflt128(argc>6?argv[6]:"6.3259139829262117",0);
  Q z[18],ze[18],M[18][18];
  for(int it=0;;it++){
    memset(z,0,sizeof(z)); z[0]=-1;z[3]=1; z[9]=p1;z[10]=p2;z[12]=p1;z[13]=p2;z[15]=-2*p1;z[16]=-2*p2;
    flow(z,T,N,ze,M);
    Q F[18],nF=0; for(int i=0;i<18;i++){F[i]=ze[i]-z[i];nF+=F[i]*F[i];} nF=sqrtq(nF);
    {char b[64];quadmath_snprintf(b,64,"%.3Qe",nF);fprintf(stderr,"iter %d closure %s\n",it,b);}
    if(it>=nit){ pr("p1",p1);pr("p2",p2);pr("T",T);pr("closure",nF);
      for(int i=0;i<18;i++){char nm[16];sprintf(nm,"z%d",i);pr(nm,z[i]);}
      for(int i=0;i<18;i++)for(int k=0;k<18;k++){char nm[16];sprintf(nm,"M%d_%d",i,k);pr(nm,M[i][k]);}
      break; }
    // Jacobian columns: dz/dp1 = e9+e12-2e15, dz/dp2 = e10+e13-2e16 ; dF/dp = (M-1) dz/dp ; dF/dT = field(ze)
    Q Jc[18][3]; Q y[NS],f[NS]; memset(y,0,sizeof(y)); for(int i=0;i<18;i++)y[i]=ze[i]; rhs(y,f);
    for(int i=0;i<18;i++){ Jc[i][0]=M[i][9]+M[i][12]-2*M[i][15]-((i==9)+(i==12)-2*(i==15)); Jc[i][1]=M[i][10]+M[i][13]-2*M[i][16]-((i==10)+(i==13)-2*(i==16)); Jc[i][2]=f[i]; }
    Q A[3][4]; for(int a=0;a<3;a++){ for(int b=0;b<3;b++){A[a][b]=0;for(int i=0;i<18;i++)A[a][b]+=Jc[i][a]*Jc[i][b];} A[a][3]=0; for(int i=0;i<18;i++)A[a][3]-=Jc[i][a]*F[i]; }
    for(int c=0;c<3;c++){ int pv=c; for(int r=c+1;r<3;r++) if(fabsq(A[r][c])>fabsq(A[pv][c]))pv=r; for(int k=0;k<4;k++){Q t=A[c][k];A[c][k]=A[pv][k];A[pv][k]=t;}
      for(int r=0;r<3;r++) if(r!=c){ Q g=A[r][c]/A[c][c]; for(int k=c;k<4;k++)A[r][k]-=g*A[c][k]; } }
    p1+=A[0][3]/A[0][0]; p2+=A[1][3]/A[1][1]; T+=A[2][3]/A[2][2];
  }
  return 0; }
