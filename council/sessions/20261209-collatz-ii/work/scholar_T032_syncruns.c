/* SCHOLAR T032: synchronous-coalescence runs.
   Pair (n,n+1) is "synchronous" if T^K(n)=T^K(n+1) for some K (accelerated T, stepping both together)
   with equal numbers of odd steps before the meeting.  A window [s,s+H) all of whose adjacent pairs are
   synchronous coalesces affinely: T^K(s+r)=z with common odd count m, so T^K(s+2^K t+r)=z+3^m t for all r<H.
   (Window is lifted into any basin B(y), 3 not| y, by choosing t with z+3^m t=2^j y.)
   Prints the longest synchronous run ending below X for X = 10^4..10^8 and the record runs. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static int sync_pair(uint64_t a){
  unsigned __int128 x=a,y=a+1; int ox=0,oy=0;
  for(int k=0;k<5000;k++){
    if(x==y) return ox==oy;
    if(x<=2&&y<=2) return 0;
    if(x&1){x=(3*x+1)/2;ox++;} else x/=2;
    if(y&1){y=(3*y+1)/2;oy++;} else y/=2;
  }
  return 0;
}
int main(int argc,char**argv){
  uint64_t X=atoll(argv[1]); long run=0,best=0; uint64_t next=10000;
  for(uint64_t n=3;n<X;n++){
    if(sync_pair(n)){run++; if(run>best){best=run; if(best>=20) printf("record: window [%llu,%llu) length %ld\n",(unsigned long long)(n-run+1),(unsigned long long)(n+2),best+1);} }
    else run=0;
    if(n+1==next){printf("X=%llu longest synchronous window length %ld\n",(unsigned long long)next,best+1); fflush(stdout); next*=10;}
  }
  return 0;
}
