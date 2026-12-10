// EXACT cross-pair maximum gcd X(a,c) for the doubled lattice S(a,c) = {(x,ax mod p)} U {(x,ax+c mod p)},
// computed ray by ray: a cross difference with gcd g along primitive w is v = g w with r(v) = +-1,
// r(v) = (v2 - a v1)/c mod p, i.e. g = +-1/r(w) mod p; then realizability is checked exactly (O(p)).
// Prints Xmin(p) = min over a in [2,p-2], c in [1,p-1] of X(a,c), and argmin.  (validated vs brute force.)
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int p,*inv,*pi1;
int gcd(int a,int b){while(b){int t=a%b;a=b;b=t;}return a;}
int real(int s1,int s2){ // exists x: 0<=x,x+s1<p, 0<=pi1(x)+s2<p
  int lo=s1<0?-s1:0, hi=s1>0?p-1-s1:p-1;
  for(int x=lo;x<=hi;x++){int y=pi1[x]+s2; if(y>=0&&y<p) return 1;}
  return 0;}
int X(int a,int c,int stop){
  int ic=inv[c],best=0;
  for(int k=1;k<p;k++){ if((p-1)/k<=best) break;
    for(int w1=1;w1<=k;w1++) for(int w2=-k;w2<=k;w2++){
      if(w2==0) continue; if(w1!=k && w2!=k && w2!=-k) continue; if(gcd(w1,abs(w2))!=1) continue;
      long r=((long)w2-(long)a*w1)%p; if(r<0)r+=p; r=r*ic%p; if(r==0) continue;
      int g0=inv[r];
      for(int t=0;t<2;t++){ int g = t? p-g0 : g0; int sgn = t? -1: 1; // g*r(w) = sgn
        if(g<=best || (long)g*k>p-1) continue;
        int s1=sgn*g*w1, s2=sgn*g*w2;   // Q-P = s, Q in half 2, P in half 1
        if(real(s1,s2)){best=g; if(best>=stop) return best;}
      }}
  }
  return best;}
int main(int argc,char**argv){
  p=atoi(argv[1]); inv=malloc(4*p); pi1=malloc(4*p); inv[1]=1; for(int i=2;i<p;i++) inv[i]=(int)((long)(p-p/i)*inv[p%i]%p);
  if(argc>3){int a=atoi(argv[2]),c=atoi(argv[3]); for(int x=0;x<p;x++)pi1[x]=(int)((long)a*x%p); printf("X=%d\n",X(a,c,1<<30)); return 0;}
  int best=1<<30,ba=0,bc=0;
  for(int a=2;a<=p-2;a++){ for(int x=0;x<p;x++)pi1[x]=(int)((long)a*x%p);
    for(int c=1;c<p;c++){int v=X(a,c,best); if(v<best){best=v;ba=a;bc=c;}}}
  printf("p=%d Xmin=%d (%.3f p, %.3f p/ln p) at a=%d c=%d  sqrt(p)=%.1f\n",p,best,(double)best/p,best*log(p)/p,ba,bc,sqrt(p));
  return 0;}
