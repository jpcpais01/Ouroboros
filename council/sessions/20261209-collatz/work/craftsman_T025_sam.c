/* CRAFTSMAN T025: online suffix automaton over {0,1}.
   Input: file of bytes '0'/'1'. Output (binary int32 to stdout-file argv[2]):
   ell[j] = length of the longest suffix of x[0..j] that also occurs ending at some position < j
          = len(link(last)) after appending x[j]  (standard SAM fact: endpos-class of the suffix has >=2 elements).
   Then the window with overhang ell[j] ending at j has s+P = j+1-ell[j] (independent of which earlier occurrence). */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"rb"); fseek(f,0,SEEK_END); long N=ftell(f); fseek(f,0,SEEK_SET);
  unsigned char*x=malloc(N); if(fread(x,1,N,f)!=(size_t)N) return 1; fclose(f);
  long M=2*N+2; int*nx=malloc(sizeof(int)*2*M); int*lk=malloc(sizeof(int)*M); int*ln=malloc(sizeof(int)*M);
  int*ell=malloc(sizeof(int)*N);
  memset(nx,-1,sizeof(int)*2*M);
  int sz=1,last=0; lk[0]=-1; ln[0]=0;
  for(long j=0;j<N;j++){
    int c=x[j]-'0'; int cur=sz++; ln[cur]=ln[last]+1; int p=last;
    while(p!=-1 && nx[2*p+c]==-1){ nx[2*p+c]=cur; p=lk[p]; }
    if(p==-1) lk[cur]=0;
    else { int q=nx[2*p+c];
      if(ln[p]+1==ln[q]) lk[cur]=q;
      else { int cl=sz++; ln[cl]=ln[p]+1; nx[2*cl]=nx[2*q]; nx[2*cl+1]=nx[2*q+1]; lk[cl]=lk[q];
        while(p!=-1 && nx[2*p+c]==q){ nx[2*p+c]=cl; p=lk[p]; }
        lk[q]=cl; lk[cur]=cl; } }
    last=cur; ell[j]=ln[lk[cur]];
  }
  FILE*g=fopen(argv[2],"wb"); fwrite(ell,sizeof(int),N,g); fclose(g); return 0;
}
