/* Direct check of the worked example in the paper: enumerate all 10^7 starts at n = 7, c = 4.
   Build: cc -O2 brute_n7_c4.c -o brute && ./brute   (needs about 50 MB of memory) */
#include <stdio.h>
#include <stdlib.h>
static int F(int x){int c[10]={0};int t=x;for(int i=0;i<7;i++){c[t%10]++;t/=10;}
 long D=0,A=0;for(int d=9;d>=0;d--)for(int k=0;k<c[d];k++)D=D*10+d;for(int d=0;d<10;d++)for(int k=0;k<c[d];k++)A=A*10+d;
 return (int)((D-A+4L*1111111L)%10000000L);}
int main(){int N=10000000;int*f=malloc(N*sizeof(int));for(int x=0;x<N;x++)f[x]=F(x);
 int att=3974085; if(f[att]!=att){puts("not fixed");return 1;}
 signed char*dep=malloc(N);for(int x=0;x<N;x++)dep[x]=-1;dep[att]=0;
 int maxd=0,argmax=-1,bad=0;
 for(int x=0;x<N;x++){ if(x%1111111==0)continue; int y=x,k=0; while(dep[y]<0&&k<200){y=f[y];k++;} if(dep[y]<0){bad++;continue;}
   int base=dep[y]; y=x; int kk=k; while(dep[y]<0){dep[y]=base+kk; kk--; y=f[y];}
   if(dep[x]>maxd){maxd=dep[x];argmax=x;} }
 int cnt=0; for(int x=0;x<N;x++) if(x%1111111!=0 && dep[x]==maxd) cnt++;
 printf("bad=%d maxsteps=%d first_attaining=%07d count_attaining=%d\n",bad,maxd,argmax,cnt);
 printf("repdigit 0000000 -> %07d, 1111111 -> %07d\n", f[0], f[1111111]);
 return 0;}
