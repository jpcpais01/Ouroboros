/* CRAFTSMAN T017: exhaustive min T over the "+" class (both orthogonal mirrors), n=2m even.
   Enumerates all permutations sigma of [m] (sigma(0) and reversal symmetries NOT reduced) and counts full-board
   collinear triples sum_lines C(k,3) by brute force over point triples. Prints min T and #sigma attaining it. */
#include <stdio.h>
#include <stdlib.h>
int n,m,sig[16],px[64],py[64],used[16]; long minT=1<<30,nmin=0,dist[400];
static long T(){ int np=0; for(int x=0;x<m;x++){int y=sig[x]; int X[2]={x,n-1-x},Y[2]={y,n-1-y}; for(int a=0;a<2;a++)for(int b=0;b<2;b++){px[np]=X[a];py[np]=Y[b];np++;}}
  long t=0; for(int i=0;i<np;i++)for(int j=i+1;j<np;j++){int dx=px[j]-px[i],dy=py[j]-py[i]; for(int k=j+1;k<np;k++) if((long)dx*(py[k]-py[i])==(long)dy*(px[k]-px[i])) t++;} return t; }
static void rec(int x){ if(x==m){ long t=T(); if(t<400) dist[t]++; if(t<minT){minT=t;nmin=0;} if(t==minT) nmin++; return; }
  for(int v=0;v<m;v++) if(!used[v]){used[v]=1;sig[x]=v;rec(x+1);used[v]=0;} }
int main(int c,char**v){ n=atoi(v[1]); m=n/2; rec(0); printf("plus-class exhaustive n=%d: min T=%ld attained by %ld sigmas; T-distribution:",n,minT,nmin);
  for(int t=0;t<400;t++) if(dist[t]) printf(" %d:%ld",t,dist[t]); printf("\n"); }
