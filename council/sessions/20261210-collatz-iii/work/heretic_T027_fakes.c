/* HERETIC T027: PFI (C-033) on four sparse fakes of the Collatz map T(n)=n/2 or (3n+1)/2.
   All fakes = T except on a root (4, or none) and a trunk of multiples of 3 (T-preimages of a multiple
   of 3 are only its doubles, so the exceptional set is {2^i t}).
     map 0 T
     map 1 SLOW    : 4->6, trunk 6,9,12,18,24,36,48,... (3*2^a, 9*2^a), ratios 3/2, 4/3   [growth bound holds]
     map 2 COMB    : same trunk, no root (6->9->12->...), divergent orbit stays in 3N       [growth bound holds]
     map 3 ZIGZAG m: 4->6, climb by <=3/2, then at each scale X=2^L (L>=L0): m*L pairs
                     d_i in [0.9X,X) -> u_i in [X,X+3mL] -> d_{i+1} ..., then c~1.4X (the gate), next scale  [growth bound holds]
     map 4 HURDLER : 4->30, trunk 3*(7*2^s/12+1), s>=4, in (1.5*2^s, 2^(s+1)): jumps over every window [growth bound FAILS]
   W_X=[X,3X/2], A_X(u)=#{1<=n<X: u in fake-orbit(n)} (exact; orbits stopped at 1/2 or at a trunk point >=2X, after which
   the trunk never returns to W_X -- asserted below), U^K_X={u in W: f^k u>=X, k<=K}, g_K=|U^K|/|W|,
   r_K=E[A|U^K]/E[A], flux=sum_W A/X, gm_K = sum_{U^K} A / X (absolute gate mass).  usage: ./a.out L map [m] */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static u64 tv[200000], tn[200000]; static int nt=0; static u64 root=0;
static int cmp(const void*a,const void*b){u64 x=*(u64*)a,y=*(u64*)b;return x<y?-1:x>y;}
static void add(u64 v){ tv[nt++]=v; }
static long find(u64 v){ long lo=0,hi=nt-1; while(lo<=hi){long mid=(lo+hi)/2; if(tv[mid]==v) return mid; if(tv[mid]<v) lo=mid+1; else hi=mid-1;} return -1; }
static u64 seqv[200000]; static int ns=0;
static void push(u64 v){ seqv[ns++]=v; }
static int map;
static void build(int m,int L0){
  ns=0; root=0;
  if(map==1||map==2){ for(int a=0;a<46;a++){ if(a>=1) push(3ULL<<a); push(9ULL<<a);} qsort(seqv,ns,8,cmp); if(map==1) root=4; }
  if(map==4){ for(int s=4;s<=46;s++) push(3*((7ULL<<s)/12+1)); root=4; }
  if(map==3){ root=4; u64 v=6; push(v);
    for(int L=L0;L<=44;L++){ u64 X=1ULL<<L, M=(u64)m*L; u64 d0=3*((X*95/100)/3);
      while(3*v/2 < d0){ u64 w=3*((3*v/2)/3); if(w<=v){fprintf(stderr,"climb stuck\n");exit(1);} v=w; push(v);}
      for(u64 i=0;i<M;i++){ u64 d=3*((X*95/100)/3 - i), u=3*((X+2)/3 + i); if(d<X*9/10){fprintf(stderr,"M too big\n");exit(1);} push(d); push(u);}
      v=3*((X*14/10)/3); push(v); } }
  /* trunk map: seq[i] -> seq[i+1] */
  for(int i=0;i+1<ns;i++){ tv[i]=seqv[i]; }
  nt=ns-1; u64 *nx=malloc(8*ns); for(int i=0;i<nt;i++) nx[i]=seqv[i+1];
  /* sort with partner */
  for(int i=0;i<nt;i++) tn[i]=nx[i];
  /* simple index sort */
  int *idx=malloc(sizeof(int)*nt); for(int i=0;i<nt;i++) idx[i]=i;
  for(int i=1;i<nt;i++){int k=idx[i]; int j=i-1; while(j>=0 && seqv[idx[j]]>seqv[k]){idx[j+1]=idx[j]; j--;} idx[j+1]=k;}
  u64 *a=malloc(8*nt),*b=malloc(8*nt); for(int i=0;i<nt;i++){a[i]=seqv[idx[i]]; b[i]=nx[idx[i]];}
  for(int i=0;i<nt;i++){tv[i]=a[i]; tn[i]=b[i];}
  /* sanity: distinct, multiples of 3, not 4, growth bound */
  int bad=0, gb=0; for(int i=0;i<nt;i++){ if(i&&tv[i]==tv[i-1]) bad++; if(tv[i]%3) bad++; if(2*tn[i]>3*tv[i]+1) gb++; }
  if(root && 2*seqv[0]>3*root+1) gb++;
  /* note: the top trunk point (~2^46) is a truncation artifact; it is never reached from n<2^30 before the stop rule */
  fprintf(stderr,"map %d: trunk %d pts, bad=%d, growth-bound violations=%d\n",map,nt,bad,gb);
  if(bad) exit(1);
}
static u128 step(u128 n){
  if(map){ if(root && n==root) return seqv[0];
    if(n%3==0 && n< ((u128)1<<62)){ long i=find((u64)n); if(i>=0) return tn[i]; } }
  return (n&1)? (3*n+1)/2 : n/2; }
static int istrunk(u128 n){ return map && n%3==0 && n<((u128)1<<62) && find((u64)n)>=0; }
int main(int argc,char**argv){ int L=atoi(argv[1]); map=atoi(argv[2]); int m=argc>3?atoi(argv[3]):1;
  if(map) build(m,12);
  u64 X=1ULL<<L, W=X/2+1; uint32_t *A=calloc(W,4); u64 trunkW=0;
  for(u64 i=0;i<W;i++) if(istrunk(X+i)) trunkW++;
  for(u64 n=1;n<X;n++){ u128 v=n; long it=0;
    while(1){ if(v>=X && v<=X+X/2) A[(u64)(v-X)]++;
      if(v<=2 && !(map==2 && 0)) { if(v<=2) break; }
      if(istrunk(v) && v>=2*X) break;
      v=step(v); if(++it>2000000){fprintf(stderr,"cap n=%lu\n",(unsigned long)n);exit(1);} } }
  /* assert: from the first trunk point >=2X the trunk never re-enters W_X */
  if(map){ for(int i=0;i<nt;i++) if(tv[i]>=2*X){ for(int j=0;j<nt;j++) if(tv[j]>=X && tv[j]<=X+X/2){ /* must precede */
        u128 v=tv[i]; for(int s=0;s<200000 && v<((u128)1<<40);s++){ if(v==tv[j]){fprintf(stderr,"re-entry!\n");exit(1);} v=step(v);} } break; } }
  double tot=0; u64 maxA=0; for(u64 i=0;i<W;i++){ tot+=A[i]; if(A[i]>maxA) maxA=A[i]; }
  const char*nm[]={"T","SLOW","COMB","ZIGZAG","HURDLER"};
  printf("L=%d map=%s m=%d trunk-pts-in-W=%lu flux=%.3f maxA/X=%.4f\n",L,nm[map],m,(unsigned long)trunkW,tot/X,(double)maxA/X);
  int Ks[3]={4,8,L/2};
  for(int q=0;q<3;q++){ int K=Ks[q]; double cnt=0,sA=0;
    for(u64 i=0;i<W;i++){ u128 v=X+i; int ok=1; for(int k=1;k<=K;k++){ v=step(v); if(v<X){ok=0;break;} }
      if(ok){cnt++; sA+=A[i];} }
    printf("   K=%2d g_K=%.5f r_K=%8.3f gatemass=sum_U A/X=%.4f  [X^(eta/2)=%.3f]\n",K,cnt/W,(sA/cnt)/(tot/W),sA/X,pow(2.0,0.025*L)); }
  return 0; }
