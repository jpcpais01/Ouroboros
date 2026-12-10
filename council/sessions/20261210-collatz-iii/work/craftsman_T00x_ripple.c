/* CRAFTSMAN (session 3, idea round): counting functions N_a(X)=#(B(a) ∩ [1,X]) of several
   backward trees B(a) of T(n)=n/2, (3n+1)/2, recorded on a fine grid in u=log2 X.
   Method: flags[n] bit r = [n in B(a_r)], filled for n increasing: for n > a_r the orbit stays >= n
   until its first drop below n, so n in B(a_r) iff that first value < n is in B(a_r).
   Usage: ./ripple U steps_per_octave a1 a2 ... (<=8 roots).  Output: u X N_1 .. N_r          */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
int main(int argc,char**argv){
  int U=atoi(argv[1]); int S=atoi(argv[2]); int R=argc-3; uint64_t a[8];
  for(int r=0;r<R;r++) a[r]=strtoull(argv[3+r],0,10);
  uint64_t X=1ULL<<U; uint8_t *f=calloc(X+1,1); if(!f){fprintf(stderr,"mem\n");return 1;}
  uint64_t cnt[8]={0};
  int gi=8*S; double ug=(double)gi/S; uint64_t next=(uint64_t)floor(pow(2.0,ug));
  for(uint64_t n=1;n<=X;n++){
    uint8_t fl=0;
    /* forward until drop below n; check roots >= n along the way */
    uint64_t v=n; int first=1;
    while(1){
      for(int r=0;r<R;r++) if(v==a[r]) fl|=(1<<r);
      if(!first && v<n){ fl|=f[v]; break; }
      if(v==1 && n==1) break;
      if(n<=2 && !first && v<=2) break;
      v = (v&1)? (3*v+1)/2 : v/2; first=0;
      if(v>=(1ULL<<62)){fprintf(stderr,"overflow %llu\n",(unsigned long long)n);return 1;}
    }
    /* n=1,2: cycle; flags: 1 in B(a) iff a in {1,2}; handled by loop above */
    f[n]=fl;
    for(int r=0;r<R;r++) if(fl>>r&1) cnt[r]++;
    while(n==next){
      printf("%.6f %llu",ug,(unsigned long long)n);
      for(int r=0;r<R;r++) printf(" %llu",(unsigned long long)cnt[r]);
      printf("\n");
      gi++; ug=(double)gi/S; uint64_t nx=(uint64_t)floor(pow(2.0,ug)); if(nx>X) nx=0; next=nx;
      if(next==0) break;
    }
  }
  return 0;
}
