// INTUITIONIST T017: path records (heights) for g(x)=x/3,(4x+2)/3,(5x+2)/3 vs 3x+1.
// Prediction (one-equation picture): log max / log y -> h* = 1+1/kappa: 3.342 (map145), 2 (3x+1).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;
static double l2(u128 x){return log2((double)x);}
static u128 step(int which,u128 x){
  if(which==0){ return (x&1)? (3*x+1)/2 : x/2; }
  int r=(int)(x%3); return r==0? x/3 : (r==1? (4*x+2)/3 : (5*x+2)/3);
}
int main(int argc,char**argv){
  int which=atoi(argv[1]); long Y=atol(argv[2]);
  u128 *M=malloc(sizeof(u128)*(Y+1)); u128 best=0; int over=0;
  for(long y=1;y<=Y;y++){
    u128 x=y,mx=y; long st=0;
    while(x>=(u128)y && st<100000){ x=step(which,x); if(x>mx)mx=x; st++; if(x>((u128)1<<125)){over=1;break;} if(x==(u128)y)break; }
    if(x<(u128)y && M[x]>mx) mx=M[x];
    M[y]=mx;
    if(mx>best){best=mx; if(y>=10) printf("y=%ld  log2max=%.2f  ratio=%.4f\n",y,l2(mx),l2(mx)/log2((double)y));}
  }
  if(over)printf("overflow guard hit\n");
}
