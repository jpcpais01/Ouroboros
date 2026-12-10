// VISIONARY T014: how small can Phi(S)=sum_{pairs}(gcd(q-p)-1) be over ALL 2-regular S (no collinearity
// constraint)?  Simulated annealing over 2-regular 0/1 matrices with rectangle switches.
// Prints the best Phi found, the proven floor sum_g phi(g)F_g(2n), and n^2 ln n for scale.
// usage: ./minphi n iters seed [outfile: best configuration, one 'x y' per line]
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int n; int BX[400],BY[400]; int X[400],Y[400]; int occ[200][200];
static int gcd(int a,int b){ if(a<0)a=-a; if(b<0)b=-b; while(b){int t=a%b;a=b;b=t;} return a; }
static long contrib(int i){ long s=0; for(int j=0;j<2*n;j++) if(j!=i) s+=gcd(X[j]-X[i],Y[j]-Y[i])-1; return s; }
static long total(){ long s=0; for(int i=0;i<2*n;i++) for(int j=i+1;j<2*n;j++) s+=gcd(X[j]-X[i],Y[j]-Y[i])-1; return s; }
static int phi_(int g){ int r=g; for(int p=2;p*p<=g;p++) if(g%p==0){ while(g%p==0) g/=p; r-=r/p; } if(g>1) r-=r/g; return r; }
int main(int argc,char**argv){ n=atoi(argv[1]); long iters=atol(argv[2]); srand(atoi(argv[3]));
  // start: two shifted diagonals x=y, x=y+1 mod n (2-regular)
  int m=0; for(int y=0;y<n;y++){ X[m]=y; Y[m]=y; m++; X[m]=(y+1+n/2)%n; Y[m]=y; m++; }
  for(int i=0;i<2*n;i++) occ[X[i]][Y[i]]=1;
  long cur=total(), best=cur; double T0=n*1.0;
  for(long it=0;it<iters;it++){
    double T=T0*(1.0-(double)it/iters)+0.01;
    int i=rand()%(2*n), j=rand()%(2*n); if(Y[i]==Y[j]||X[i]==X[j]) continue;
    // switch: (Xi,Yi),(Xj,Yj) -> (Xj,Yi),(Xi,Yj)
    if(occ[X[j]][Y[i]]||occ[X[i]][Y[j]]) continue;
    long before=contrib(i)+contrib(j)-(gcd(X[j]-X[i],Y[j]-Y[i])-1);
    int xi=X[i],xj=X[j]; occ[xi][Y[i]]=0; occ[xj][Y[j]]=0; X[i]=xj; X[j]=xi; occ[X[i]][Y[i]]=1; occ[X[j]][Y[j]]=1;
    long after=contrib(i)+contrib(j)-(gcd(X[j]-X[i],Y[j]-Y[i])-1);
    long d=after-before;
    if(d<=0 || exp(-d/T)>(double)rand()/RAND_MAX){ cur+=d; if(cur<best){ best=cur; for(int k=0;k<2*n;k++){BX[k]=X[k];BY[k]=Y[k];} } }
    else { occ[X[i]][Y[i]]=0; occ[X[j]][Y[j]]=0; X[i]=xi; X[j]=xj; occ[xi][Y[i]]=1; occ[xj][Y[j]]=1; }
  }
  long floor=0; for(int g=2;g<n;g++){ long M=2*n, a=M/((long)g*g), b=M%((long)g*g); floor+=(long)phi_(g)*(b*(a+1)*a/2+((long)g*g-b)*a*(a-1)/2); }
  printf("n=%d best_Phi=%ld floor=%ld best/floor=%.3f best/(n^2 ln n)=%.3f floor/(n^2 ln n)=%.3f\n",n,best,floor,(double)best/floor,best/(n*n*log(n)),floor/(n*n*log(n)));
  if(argc>4){ FILE*f=fopen(argv[4],"w"); for(int k=0;k<2*n;k++) fprintf(f,"%d %d\n",BX[k],BY[k]); fclose(f);} 
  return 0; }
