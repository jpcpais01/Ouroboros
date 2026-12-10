// Skeptic T009: numerical test of Intuitionist's (2): d(B(z)) ~ nu_x(F_x(z)), F_x(z)={e<=x odd: z in orbit(e)}
// nu_x from skeptic_T009_nu*.bin (x=2^10, alpha=1.2). d(B(z)) natural density at X=2^27 via memo (T-map).
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned long long u64;
#define X (1ULL<<27)
static u64 T(u64 n){return (n&1)?(3*n+1)/2:n/2;}
static int inorbit(u64 e,u64 z){ while(1){ if(e==z) return 1; if(e==1) return z==2||z==1; e=T(e);} }
static u64 passodd(u64 n,u64 x){ // first odd value <= x along T-orbit (n odd or even)
  while(!( (n&1) && n<=x)){ n=T(n);} return n; }
int main(){
  u64 x=1024; double nu[6][1025]; 
  for(int b=1;b<=5;b++){ char fn[64]; if(b==5) sprintf(fn,"skeptic_T009_nu.bin"); else sprintf(fn,"skeptic_T009_nu%d.bin",b);
    FILE*f=fopen(fn,"rb"); fread(nu[b],sizeof(double),x+1,f); fclose(f);} 
  u64 zs[]={1100,1532,4616,9232,2051,3077,19682,75248,125252,2017817,1366,6151};
  int nz=sizeof(zs)/sizeof(zs[0]);
  unsigned char *h=malloc(X);
  printf("# x=2^10 alpha=1.2; nuF_b = nu^{(b)}(F_x(z)), b=block; +atom = nu(p_x(z)); d = #B(z)∩[1,2^27)/2^27\n");
  printf("# z  |F|  nuF_1  nuF_3  nuF_5  nu5(p_x(z))  d_nat(2^27)  d_nat(2^24)\n");
  for(int i=0;i<nz;i++){ u64 z=zs[i]; int cnt=0; double s[6]={0};
    for(u64 e=1;e<=x;e+=2) if(inorbit(e,z)){cnt++; for(int b=1;b<=5;b++) s[b]+=nu[b][e];}
    u64 p=passodd(z,x);
    // memo density: h[n]=1 if orbit of n hits z
    u64 c24=0,c=0; h[0]=0;
    for(u64 n=1;n<X;n++){ u64 m=n; int r=-1;
      while(1){ if(m==z){r=1;break;} if(m<n){r=h[m];break;} if(m==1){r=0;break;} m=T(m);} 
      h[n]=r; c+=r; if(n==(1ULL<<24)-1) c24=c; }
    printf("%8llu %4d  %.4f  %.4f  %.4f  %.5f  %.4f  %.4f\n",z,cnt,s[1],s[3],s[5],nu[5][p],(double)c/X,(double)c24/(1<<24));
    fflush(stdout);}
  return 0;}
