/* Bidirectional breadth-first search over sequences of operations on 16-bit words.
   Cost is counted in PRIMITIVE operations executed: a library entry of length k costs k. */
#include <stdint.h>
#include <string.h>
#include <stdlib.h>
#define N 8
#define MAXSEQ 64
#define TBITS 21
#define TSIZE (1u<<TBITS)
#define MAXNODES 700000
typedef struct { uint16_t v[N]; } St;
static St st[2][MAXNODES]; static int par[2][MAXNODES]; static int opof[2][MAXNODES];
static int32_t tab[TSIZE]; static uint32_t stamp[TSIZE]; static uint32_t now=0,mask=TSIZE-1; /* table as large as the budget needs: same results, fewer cache misses */

static inline void prim(int p,uint16_t*v,int n){int i;switch(p){
 case 0:for(i=0;i<n;i++)v[i]=(uint16_t)((v[i]<<1)|(v[i]>>15));break;
 case 1:for(i=0;i<n;i++)v[i]=(uint16_t)((v[i]<<5)|(v[i]>>11));break;
 case 2:for(i=0;i<n;i++)v[i]=(uint16_t)(v[i]+1);break;
 case 3:for(i=0;i<n;i++)v[i]=v[i]^0x5A3C;break;
 case 4:for(i=0;i<n;i++)v[i]=(uint16_t)(v[i]*3u);break;
 case 5:for(i=0;i<n;i++)v[i]=v[i]^(v[i]>>3);break;
 case 6:for(i=0;i<n;i++)v[i]=(uint16_t)(v[i]^(v[i]<<7));break;
 case 7:for(i=0;i<n;i++)v[i]=(uint16_t)(v[i]+0x0F0F);break;}}
static inline void inv(int p,uint16_t*v,int n){int i;uint16_t x;switch(p){
 case 0:for(i=0;i<n;i++)v[i]=(uint16_t)((v[i]>>1)|(v[i]<<15));break;
 case 1:for(i=0;i<n;i++)v[i]=(uint16_t)((v[i]>>5)|(v[i]<<11));break;
 case 2:for(i=0;i<n;i++)v[i]=(uint16_t)(v[i]-1);break;
 case 3:for(i=0;i<n;i++)v[i]=v[i]^0x5A3C;break;
 case 4:for(i=0;i<n;i++)v[i]=(uint16_t)(v[i]*43691u);break;
 case 5:for(i=0;i<n;i++){x=v[i];x^=x>>3;x^=x>>6;x^=x>>12;v[i]=x;}break;
 case 6:for(i=0;i<n;i++){x=v[i];x^=(uint16_t)(x<<7);x^=(uint16_t)(x<<14);v[i]=x;}break;
 case 7:for(i=0;i<n;i++)v[i]=(uint16_t)(v[i]-0x0F0F);break;}}
void run_seq(const int*seq,int len,uint16_t*v,int n){for(int i=0;i<len;i++)prim(seq[i],v,n);}
void run_inv(const int*seq,int len,uint16_t*v,int n){for(int i=len-1;i>=0;i--)inv(seq[i],v,n);}
static inline uint32_t hs(const St*s){uint64_t a,b;memcpy(&a,s->v,8);memcpy(&b,s->v+4,8);
 a^=b*0x9E3779B97F4A7C15ull;a^=a>>32;a*=0xD6E8FEB86659FD93ull;a^=a>>29;return (uint32_t)a&mask;}
/* tab value: node*2+side. returns -1 if inserted, else the value that is there */
static int put(const St*s,int val){uint32_t h=hs(s);while(stamp[h]==now){int w=tab[h];
  if(!memcmp(&st[w&1][w>>1],s,sizeof(St)))return w;h=(h+1)&mask;}stamp[h]=now;tab[h]=val;return -1;}
/* returns number of tokens in path, 0 for the identity, -1 not solved within the budget, -3 node limit */
int search(const uint16_t*in,const uint16_t*out,int nops,const int*oplen,const int*ops,long budget,int*path,long*cost){
 mask=1023;while(mask<(uint64_t)budget*3&&mask<TSIZE-1)mask=mask*2+1;
 now++;if(!now){memset(stamp,0,sizeof stamp);now=1;}
 int cnt[2]={1,1},lo[2]={0,0};*cost=0;
 memcpy(st[0][0].v,in,sizeof(St));memcpy(st[1][0].v,out,sizeof(St));par[0][0]=par[1][0]=-1;
 if(!memcmp(in,out,sizeof(St)))return 0;
 put(&st[0][0],0);put(&st[1][0],1);
 for(;;){int s=(cnt[0]-lo[0]<=cnt[1]-lo[1])?0:1;int hi=cnt[s];if(lo[s]==hi){s=1-s;hi=cnt[s];if(lo[s]==hi)return -1;}
  for(int i=lo[s];i<hi;i++)for(int o=0;o<nops;o++){
    if(*cost+oplen[o]>budget)return -1;if(cnt[s]>=MAXNODES)return -3;*cost+=oplen[o];
    int k=cnt[s];st[s][k]=st[s][i];
    if(s)run_inv(ops+o*MAXSEQ,oplen[o],st[s][k].v,N);else run_seq(ops+o*MAXSEQ,oplen[o],st[s][k].v,N);
    par[s][k]=i;opof[s][k]=o;int w=put(&st[s][k],k*2+s);
    if(w<0){cnt[s]++;continue;}
    if((w&1)==s)continue;
    int f=s?(w>>1):k,b=s?k:(w>>1),n=0,t[256];
    while(par[0][f]>=0){t[n++]=opof[0][f];f=par[0][f];}
    for(int j=0;j<n;j++)path[j]=t[n-1-j];
    while(par[1][b]>=0){path[n++]=opof[1][b];b=par[1][b];}
    return n;}
  lo[s]=hi;}
}
