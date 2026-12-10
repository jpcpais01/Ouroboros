/* CRAFTSMAN T027: exhaustive audit of the hyperbola-pair class (Theorem H, C-062; D-044).
   Grid {1..p-1}^2, n=p-1, H_k = {(x, <k/x>_p)}, S = H_k1 u H_k2 (k1<k2), exactly 2-regular, |S|=2n.
   For every pair: L = #lines (any slope) with >=3 points of S, T = #collinear triples,
   La/Ld = #anti-diagonals (x+y=s) / diagonals (x-y=d) with >=3 points,
   Qa = sum_s A_k1(s)A_k2(s) (anti-diagonal coincidences), Qd = same for diagonals,
   mmax = largest line. Checks Steps 1-2 of Theorem H: La >= (Qa-2)/4, Ld >= (Qd-2)/4.
   Counting: points in fixed order; for point i group later points by reduced direction.
   A line with m points yields groups of sizes m-1,...,1, so #groups of size exactly 2 = #lines with m>=3,
   and sum C(g,2) = #collinear triples.
   Symmetry: x -> p-x maps H_k to H_{-k} and preserves integer collinearity, so only pairs
   {k1,k2} <= {-k1,-k2} (lexicographically, as sorted pairs) are computed, weighted 1 or 2 (all=1 disables).
   Usage: hyplines p [all=0] [dump=0]   (OpenMP over k1) */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int gcd(int a,int b){if(a<0)a=-a;if(b<0)b=-b;while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  int p=atoi(argv[1]); int all=argc>2?atoi(argv[2]):0; int dump=argc>3?atoi(argv[3]):0;
  int n=p-1, N=2*n, W=2*p, P=p;
  int *inv=malloc(sizeof(int)*p); inv[1]=1; for(int x=2;x<p;x++) inv[x]=(int)((long)(p-p/x)*inv[p%x]%p);
  int *dir=malloc(sizeof(int)*W*W);
  for(int dx=-n;dx<=n;dx++)for(int dy=-n;dy<=n;dy++){int id=0; if(dx||dy){int g=gcd(dx,dy),a=dx/g,b=dy/g; if(a<0||(a==0&&b<0)){a=-a;b=-b;} id=a*W+(b+P);} dir[(dx+P)*W+(dy+P)]=id;}
  int idA=1*W+(-1+P), idD=1*W+(1+P);
  long Lmin=1L<<60,Lmax=0,Tmin=1L<<60,LadMin=1L<<60; double Lsum=0,Tsum=0,wsum=0; long zeroL=0,zeroT=0,viol=0;
  int bL1=0,bL2=0,bT1=0,bT2=0,bM1=0,bM2=0; long bLa=0,bLd=0,bQa=0,bQd=0;
  long minOther=1L<<60; double otherSum=0; long Qmin=1L<<60; /* min over pairs of floor((Qa-2)/4)+floor((Qd-2)/4) style bound */
  double ratioMin=1e9; /* min L / ((Qa-2)/4+(Qd-2)/4) */ double mratioMin=1e9; long QsumMin=1L<<60; double Qmeanacc=0;
  #pragma omp parallel
  {
    int *cnt=calloc(W*W,sizeof(int)), *touched=malloc(sizeof(int)*N);
    int *X=malloc(sizeof(int)*N),*Y=malloc(sizeof(int)*N);
    int *A1=calloc(2*p+1,sizeof(int)),*A2=calloc(2*p+1,sizeof(int)),*D1=calloc(2*p+1,sizeof(int)),*D2=calloc(2*p+1,sizeof(int));
    #pragma omp for schedule(dynamic,1)
    for(int k1=1;k1<p;k1++) for(int k2=k1+1;k2<p;k2++){
      int m1=p-k2,m2=p-k1; int w=1;
      if(!all){ if(k1>m1||(k1==m1&&k2>m2)) continue; w=(k1==m1&&k2==m2)?1:2; }
      memset(A1,0,sizeof(int)*(2*p+1)); memset(A2,0,sizeof(int)*(2*p+1)); memset(D1,0,sizeof(int)*(2*p+1)); memset(D2,0,sizeof(int)*(2*p+1));
      int k=0;
      for(int x=1;x<p;x++){ int y1=(int)((long)k1*inv[x]%p), y2=(int)((long)k2*inv[x]%p);
        X[k]=x;Y[k]=y1;k++; X[k]=x;Y[k]=y2;k++; A1[x+y1]++; A2[x+y2]++; D1[x-y1+p]++; D2[x-y2+p]++; }
      long Qa=0,Qd=0; for(int s=0;s<=2*p;s++){Qa+=(long)A1[s]*A2[s]; Qd+=(long)D1[s]*D2[s];}
      long L=0,T=0,La=0,Ld=0; int mmax=2;
      for(int i=0;i<N;i++){ int nt=0;
        for(int j=i+1;j<N;j++){ int id=dir[(X[j]-X[i]+P)*W+(Y[j]-Y[i]+P)]; if(cnt[id]==0) touched[nt++]=id; cnt[id]++; }
        for(int t=0;t<nt;t++){ int id=touched[t], g=cnt[id]; cnt[id]=0;
          if(g>=2){ T+=(long)g*(g-1)/2; if(g+1>mmax) mmax=g+1; }
          if(g==2){ L++; if(id==idA) La++; else if(id==idD) Ld++; } }
      }
      int bad = (4*La < Qa-2) || (4*Ld < Qd-2);
      double bnd=(Qa-2)/4.0+(Qd-2)/4.0; double r= bnd>0? L/bnd : 1e9;
      if(dump){
        #pragma omp critical
        printf("PAIR %d %d L=%ld T=%ld La=%ld Ld=%ld Qa=%ld Qd=%ld mmax=%d\n",k1,k2,L,T,La,Ld,Qa,Qd,mmax);
      }
      #pragma omp critical
      {
        Lsum+=w*(double)L; Tsum+=w*(double)T; wsum+=w; otherSum+=w*(double)(L-La-Ld);
        if(L<Lmin||(L==Lmin&&(k1<bL1||(k1==bL1&&k2<bL2)))){Lmin=L;bL1=k1;bL2=k2;bLa=La;bLd=Ld;bQa=Qa;bQd=Qd;}
        if(L>Lmax)Lmax=L;
        if(T<Tmin){Tmin=T;bT1=k1;bT2=k2;}
        if(La+Ld<LadMin){LadMin=La+Ld;bM1=k1;bM2=k2;}
        if(L-La-Ld<minOther)minOther=L-La-Ld;
        if(L==0)zeroL+=w; if(T==0)zeroT+=w; if(bad)viol+=w;
        if(r<ratioMin)ratioMin=r; if(bnd>0&&(La+Ld)/bnd<mratioMin)mratioMin=(La+Ld)/bnd; if(Qa+Qd<QsumMin)QsumMin=Qa+Qd; Qmeanacc+=w*(double)(Qa+Qd);
      }
    }
  }
  printf("p=%d n=%d pairs=%.0f  Lmin=%ld (k=%d,%d: La=%ld Ld=%ld Qa=%ld Qd=%ld) Lmin/p=%.4f Lmean/p=%.4f Lmax=%ld  "
         "Tmin=%ld (k=%d,%d) Tmean=%.1f  min(La+Ld)=%ld (k=%d,%d) minOther=%ld otherMean/p=%.4f  "
         "#L=0:%ld #T=0:%ld #viol(Steps1-2):%ld  min L/[(Qa-2)/4+(Qd-2)/4]=%.3f  min (La+Ld)/[same]=%.3f  min(Qa+Qd)/p=%.4f mean(Qa+Qd)/p=%.4f\n",
         p,n,wsum,Lmin,bL1,bL2,bLa,bLd,bQa,bQd,(double)Lmin/p,Lsum/wsum/p,Lmax,Tmin,bT1,bT2,Tsum/wsum,LadMin,bM1,bM2,minOther,otherSum/wsum/p,zeroL,zeroT,viol,ratioMin,mratioMin,(double)QsumMin/p,Qmeanacc/wsum/p);
  return 0;
}
