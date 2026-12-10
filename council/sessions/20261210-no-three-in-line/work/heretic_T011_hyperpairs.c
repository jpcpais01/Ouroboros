// HERETIC T010 counter-track: S = {xy = c1} ∪ {xy = c2} mod p on the (p-1)x(p-1) grid {1..p-1}^2.
// Each hyperbola is an arc mod p (no 3 collinear even mod p), and S is 2-regular (2 per row and column),
// so S is a candidate 2n-configuration with n = p-1. Count integer collinear triples (all mixed).
// Usage: ./hyperpairs p   -> prints min, mean, max triples over c1<c2, and the best pair.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int gcd(int a,int b){if(a<0)a=-a;if(b<0)b=-b;while(b){int t=a%b;a=b;b=t;}return a;}
int main(int argc,char**argv){
  int p=atoi(argv[1]); int n=p-1; int N=2*n;
  int *inv=malloc(sizeof(int)*p); for(int x=1;x<p;x++) for(int y=1;y<p;y++) if((long)x*y%p==1){inv[x]=y;break;}
  int W=2*p+1; int *cnt=calloc(W*W,sizeof(int)); int *touched=malloc(sizeof(int)*N);
  int X[2*p],Y[2*p];
  long best=-1, worst=-1; double sum=0; long npairs=0; int bc1=0,bc2=0;
  for(int c1=1;c1<p;c1++) for(int c2=c1+1;c2<p;c2++){
    int k=0;
    for(int x=1;x<p;x++){ X[k]=x; Y[k]=(int)((long)c1*inv[x]%p); k++; X[k]=x; Y[k]=(int)((long)c2*inv[x]%p); k++; }
    long T=0;
    for(int i=0;i<N;i++){
      int nt=0;
      for(int j=i+1;j<N;j++){
        int dx=X[j]-X[i], dy=Y[j]-Y[i]; int g=gcd(dx,dy); dx/=g; dy/=g;
        if(dx<0||(dx==0&&dy<0)){dx=-dx;dy=-dy;}
        int idx=(dx+p)*W+(dy+p); T+=cnt[idx]; if(cnt[idx]==0) touched[nt++]=idx; cnt[idx]++;
      }
      for(int t=0;t<nt;t++) cnt[touched[t]]=0;
    }
    // T counts pairs (j<k) collinear with i, i smallest: = number of collinear triples
    sum+=T; npairs++;
    if(best<0||T<best){best=T;bc1=c1;bc2=c2;}
    if(T>worst) worst=T;
  }
  printf("p=%d n=%d pairs=%ld min=%ld mean=%.1f max=%ld best=(%d,%d)\n",p,n,npairs,best,sum/npairs,worst,bc1,bc2);
  return 0;
}
