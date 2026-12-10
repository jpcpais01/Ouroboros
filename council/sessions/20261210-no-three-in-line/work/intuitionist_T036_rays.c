// Ray formulation of the doubled lattice S(a,c) = {(x,ax mod p)} U {(x,ax+c mod p)}, p prime, c != 0.
// r(w) = (w2 - a w1)/c mod p.  Lambda = ker r (within-half differences), C = r^{-1}(1), -C = r^{-1}(-1).
// Realizability lemma: v in Lambda (resp. +-C) with |v|_1 < p is a within-half (resp. cross) difference.
// L(a,c) = max gcd(v) over non-axis v in Lambda U C U -C with |v|_1 < p   (a guaranteed lower bound).
// Also Lx(a,c): same but only v in +-C (cross pairs).  Prints min over (a,c) of L and of Lx restricted
// to Minkowski-good a (lambda1_inf(a)^2 >= p/2), with argmins.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int p; int *inv;
int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int lam1(int a){int best=p;for(int u=1;u<p&&u<best;u++){int v=(int)((long)a*u%p);if(p-v<v)v=p-v;int m=u>v?u:v;if(m<best)best=m;}return best;}
// enumerate primitive non-axis w with w1>=1, w2!=0, ordered by |w|_1 = s
int L(int a,int ic,int crossonly,int stopat){
  int best=0;
  for(int s=2;s<p;s++){
    if((p-1)/s<=best) break;                 // no ray with |w|_1>=s can beat best
    for(int w1=1;w1<s;w1++){int aw2=s-w1; if(gcd(w1,aw2)!=1)continue;
      for(int sg=-1;sg<=1;sg+=2){int w2=sg*aw2;
        long r=((long)w2-(long)a*w1)%p; if(r<0)r+=p; r=r*ic%p;
        int g;
        if(r==0){ if(crossonly) continue; g=(p-1)/s; }
        else { int g0=inv[r]; int g1=p-g0; g=0; if((long)g0*s<p&&g0>g)g=g0; if((long)g1*s<p&&g1>g)g=g1; }
        if(g>best){best=g; if(best>=stopat) return best;}
      }}
  }
  return best;
}
int main(int argc,char**argv){
  p=atoi(argv[1]); inv=malloc(sizeof(int)*p); inv[1]=1; for(int i=2;i<p;i++) inv[i]=(int)((long)(p-p/i)*inv[p%i]%p);
  int bA=1<<30,aA=0,cA=0,bX=1<<30,aX=0,cX=0;
  for(int a=2;a<=(p-1)/2;a++){ int good = (long)lam1(a)*lam1(a)*2>=p;
    for(int c=1;c<=(p-1)/2;c++){ int ic=inv[c];
      int v=L(a,ic,0,bA); if(v<bA){bA=v;aA=a;cA=c;}
      if(good){int x=L(a,ic,1,bX); if(x<bX){bX=x;aX=a;cX=c;}}
    }}
  printf("p=%d  min L=%d (%.3f p) at a=%d c=%d [lam1=%d] | min cross-only over good a=%d (%.3f p) at a=%d c=%d [lam1=%d]  sqrt(p)=%.1f\n",
     p,bA,(double)bA/p,aA,cA,lam1(aA),bX,(double)bX/p,aX,cX,lam1(aX),sqrt(p));
  return 0;
}
