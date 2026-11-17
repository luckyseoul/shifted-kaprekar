/* Print every attractor (cycle in the paired-difference quotient) with member histograms and basin sizes. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
static uint64_t B[80][80];
static int n, m, c;
static uint32_t *nxt, *cyc; static uint8_t *col;
static int zz[10];
static uint32_t rank_hist(const int *z){uint64_t r=0;int i=0;for(int v=0;v<10;v++)for(int k=0;k<z[v];k++){r+=B[v+i][i+1];i++;}return (uint32_t)r;}
static void image(const int *z,int *X){int Ds[128],Kl[128],p=0;for(int v=9;v>=0;v--)for(int k=0;k<z[v];k++)Ds[p++]=v;while(p<n)Ds[p++]=0;
 int b=0;for(int j=0;j<n;j++){int t=Ds[n-1-j]-Ds[j]-b;if(t<0){t+=10;b=1;}else b=0;Kl[j]=t;}
 int car=0;for(int j=0;j<n;j++){int t=Kl[j]+c+car;X[n-1-j]=t%10;car=t/10;}}
static uint32_t nexts(const int *z){int X[128],cnt[10]={0};image(z,X);for(int j=0;j<n;j++)cnt[X[j]]++;int s[128],p=0;for(int v=0;v<10;v++)for(int k=0;k<cnt[v];k++)s[p++]=v;int z2[10]={0};for(int i=0;i<m;i++)z2[s[n-1-i]-s[i]]++;return rank_hist(z2);}
static int **tab; static uint64_t NS;
static void gen(int v,int rem){if(v==9){zz[9]=rem;uint32_t r=rank_hist(zz);nxt[r]=nexts(zz);memcpy(tab[r],zz,sizeof zz);return;}for(int k=0;k<=rem;k++){zz[v]=k;gen(v+1,rem-k);}}
int main(int argc,char**argv){
 int nlo=atoi(argv[1]),nhi=atoi(argv[2]);
 for(int i=0;i<80;i++){B[i][0]=1;for(int j=1;j<=i;j++)B[i][j]=B[i-1][j-1]+(j<=i-1?B[i-1][j]:0);}
 for(int ci=3;ci<argc;ci++){c=atoi(argv[ci]);
 for(n=nlo;n<=nhi;n++){m=n/2;NS=B[m+9][9];
  nxt=malloc(4*NS);cyc=malloc(4*NS);col=malloc(NS);tab=malloc(sizeof(int*)*NS);int *store=malloc(sizeof(int)*10*NS);
  for(uint64_t i=0;i<NS;i++)tab[i]=store+10*i;
  gen(0,m);memset(col,0,NS);
  static uint32_t stk[200000];int ncy=0;static uint32_t rep[200000];static int len[200000];static long basin[200000];
  for(uint64_t s0=0;s0<NS;s0++){if(col[s0])continue;int sp=0;uint32_t x=(uint32_t)s0;
   while(!col[x]){col[x]=1;stk[sp++]=x;x=nxt[x];}
   uint32_t id; if(col[x]==1){int L=1;uint32_t y=nxt[x];while(y!=x){L++;y=nxt[y];}rep[ncy]=x;len[ncy]=L;basin[ncy]=0;id=ncy++;} else id=cyc[x];
   for(int i=0;i<sp;i++){col[stk[i]]=2;cyc[stk[i]]=id;}}
  for(uint64_t s0=0;s0<NS;s0++)basin[cyc[s0]]++;
  for(int i=0;i<ncy;i++){ if(rep[i]==0) continue;
   printf("{\"n\":%d,\"c\":%d,\"len\":%d,\"basin\":%ld,\"members\":[",n,c,len[i],basin[i]);
   uint32_t y=rep[i]; int L=len[i]>40?40:len[i];
   for(int k=0;k<L;k++){printf("%s[",k?",":"");for(int v=0;v<10;v++)printf("%s%d",v?",":"",tab[y][v]);printf("]");y=nxt[y];}
   printf("]}\n");}
  fflush(stdout);free(nxt);free(cyc);free(col);free(tab);free(store);}}
 return 0;}
