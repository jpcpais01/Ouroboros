// SKEPTIC T045: Lemma D audit. Doubled affine lattice {(x,(a x+b)%p)} U {(x,(a x+b+c)%p)}, x in [0,p-1].
// X(a,b,c) = max gcd over non-axis CROSS pairs. Compare b=0 (Lemma D's normalization) with general b.
#include <stdio.h>
#include <stdlib.h>
static int g(int u,int v){u=abs(u);v=abs(v);while(v){int t=u%v;u=v;v=t;}return u;}
int main(int argc,char**argv){
  int ps[]={13,17,23,31,41,53,61,71};
  for(int ip=0;ip<8;ip++){int p=ps[ip];
    int y1[128],y2[128];
    int min0=1<<30,minb=1<<30,ma=0,mb=0,mc=0; long viol=0,tot=0; int lemmaFail=0;
    for(int a=2;a<=p-2;a++)for(int b=0;b<p;b++)for(int c=1;c<p;c++){
      for(int x=0;x<p;x++){y1[x]=((long)a*x+b)%p;y2[x]=((long)a*x+b+c)%p;}
      int X=0;
      for(int x=0;x<p;x++)for(int z=0;z<p;z++){int dx=z-x,dy=y2[z]-y1[x]; if(dx==0||dy==0)continue; int gg=g(dx,dy); if(gg>X)X=gg;}
      if(b==0){ if(X<min0)min0=X;
        // Lemma D check: x0=c/(1-a) mod p
        int inv=1; int t=(1-a+p)%p; // inverse by brute
        for(int i=1;i<p;i++) if((long)t*i%p==1){inv=i;break;}
        int x0=(int)((long)c*inv%p); int need=x0; if(x0>c && p-x0>need) need=p-x0;
        if(X<need) lemmaFail++;
      }
      tot++; if(X<minb){minb=X;ma=a;mb=b;mc=c;}
    }
    printf("p=%d  Xmin(b=0)=%d  Xmin(all b)=%d at a=%d b=%d c=%d  LemmaD violations(b=0)=%d\n",p,min0,minb,ma,mb,mc,lemmaFail);
    fflush(stdout);
  }
}
