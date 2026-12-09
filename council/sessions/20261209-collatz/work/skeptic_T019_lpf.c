/* SKEPTIC T019: r(n) (Bugeaud-Kim repetition function) for long binary words via suffix array + LPF.
   input: binary file of '0'/'1' bytes; output: for each n with r(n)<=N, line "n r(n)" (only if --all) or block summaries.
   r(n) = n + min{p : LPF[p] >= n}, LPF[p] = longest prefix of u[p..] occurring at an earlier start q<p (overlap allowed). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static int N; static unsigned char *u; static int *sa,*rk,*tmp,*cnt,*lcp;
static void build_sa(void){
  int i,k,m=N>256?N:256; sa=malloc(N*sizeof(int)); rk=malloc(N*sizeof(int)); tmp=malloc(N*sizeof(int)); cnt=calloc(m+1,sizeof(int));
  int *sa2=malloc(N*sizeof(int));
  for(i=0;i<N;i++) rk[i]=u[i];
  /* initial sort by char */
  memset(cnt,0,(m+1)*sizeof(int)); for(i=0;i<N;i++)cnt[rk[i]]++; for(i=1;i<=m;i++)cnt[i]+=cnt[i-1]; for(i=N-1;i>=0;i--)sa[--cnt[rk[i]]]=i;
  for(k=1;;k<<=1){
    int p=0; for(i=N-k;i<N;i++) sa2[p++]=i; for(i=0;i<N;i++) if(sa[i]>=k) sa2[p++]=sa[i]-k;
    memset(cnt,0,(m+1)*sizeof(int)); for(i=0;i<N;i++)cnt[rk[i]]++; for(i=1;i<=m;i++)cnt[i]+=cnt[i-1];
    for(i=N-1;i>=0;i--) sa[--cnt[rk[sa2[i]]]]=sa2[i];
    tmp[sa[0]]=0; int cls=0;
    for(i=1;i<N;i++){ int a=sa[i-1],b=sa[i];
      int ra2=a+k<N?rk[a+k]:-1, rb2=b+k<N?rk[b+k]:-1;
      if(rk[a]!=rk[b]||ra2!=rb2) cls++; tmp[b]=cls; }
    memcpy(rk,tmp,N*sizeof(int)); if(cls==N-1) break; m=cls+1>256?cls+1:256; }
  free(sa2);
}
static void kasai(void){ int i,h=0; lcp=calloc(N+1,sizeof(int));
  for(i=0;i<N;i++) rk[sa[i]]=i;
  for(i=0;i<N;i++){ if(rk[i]>0){ int j=sa[rk[i]-1]; while(i+h<N&&j+h<N&&u[i+h]==u[j+h])h++; lcp[rk[i]]=h; if(h>0)h--; } else h=0; } }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); fseek(f,0,SEEK_END); N=ftell(f); fseek(f,0,SEEK_SET); u=malloc(N); if(fread(u,1,N,f)!=(size_t)N) return 1; fclose(f);
  build_sa(); kasai();
  int *lpf=calloc(N,sizeof(int)); int *st=malloc(N*sizeof(int)),*sm=malloc(N*sizeof(int)); int top=0,i; const int INF=1<<30;
  int cur=INF;
  for(i=0;i<N;i++){ if(i>0&&lcp[i]<cur)cur=lcp[i];
    while(top>0&&sa[st[top-1]]>sa[i]){ if(sm[top-1]<cur)cur=sm[top-1]; top--; }
    int v=top>0?cur:0; if(v>lpf[sa[i]])lpf[sa[i]]=v; st[top]=i; sm[top]=cur; top++; cur=INF; }
  top=0; cur=INF;
  for(i=N-1;i>=0;i--){ if(i<N-1&&lcp[i+1]<cur)cur=lcp[i+1];
    while(top>0&&sa[st[top-1]]>sa[i]){ if(sm[top-1]<cur)cur=sm[top-1]; top--; }
    int v=top>0?cur:0; if(v>lpf[sa[i]])lpf[sa[i]]=v; st[top]=i; sm[top]=cur; top++; cur=INF; }
  /* firstpos */
  int filled=0; for(int p=0;p<N;p++){ while(filled<lpf[p]){ filled++; if(p+filled<=N) printf("%d %d\n",filled,p+filled); else {filled=N;break;} } if(filled>=N)break; }
  return 0; }
